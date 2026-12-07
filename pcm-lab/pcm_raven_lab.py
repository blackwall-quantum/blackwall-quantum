#!/usr/bin/env python3
"""
Blackwall PCM lab — Raven on-device threat detection on a simulated
phase-change memory (PCM) analog in-memory computing crossbar.

What this is:
  A tiny threat-detection classifier (small MLP, benign vs. suspicious
  network-flow features) trained in floating point, then mapped onto a
  SIMULATED PCM crossbar array using IBM's free open-source AIHWKIT
  (aihwkit 1.2.0, Apache/MIT licensed). The PCM device model is calibrated
  on real hardware measurements from a 1-million-PCM-device chip
  (aihwkit's PCMLikeNoiseModel). Inference accuracy is measured right
  after programming the weights and again after simulated drift over
  1 hour, 1 day and 1 week.

What this is NOT:
  This is a SIMULATION. No PCM chip is in any phone — the Pixel 8 Pro
  has no phase-change memory hardware. The numbers below are what
  IBM's calibrated PCM device model predicts for this small model, not
  measurements from real PCM hardware.

Why it matters for Blackwall:
  Raven is the field actor. A PCM crossbar does inference where the
  weights live, at a fraction of the power of shuttling data to a
  processor or the cloud — so a Raven scout could spot a threat
  pattern on-device, off-grid, without phoning home. PCM is
  non-volatile (weights survive power cycling) and inference-only
  here: program once, read many times. The PQC layer (ML-KEM/ML-DSA)
  still protects the alert on its way back to Neon Gate.

Data: SYNTHETIC. 8 flow features, 2 classes. Plainly synthetic —
no real network traffic was used.
"""

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

from aihwkit.nn import AnalogLinear, AnalogSequential
from aihwkit.nn.conversion import convert_to_analog
from aihwkit.simulator.configs import InferenceRPUConfig
from aihwkit.inference import GlobalDriftCompensation, PCMLikeNoiseModel

SEED = 7
np.random.seed(SEED)
torch.manual_seed(SEED)

# ---------------------------------------------------------------- data
# 8 synthetic flow features:
#   0 log duration (s) | 1 log bytes/sec | 2 packet count | 3 SYN ratio
#   4 destination-port entropy | 5 uncommon-port flag | 6 mean payload bytes
#   7 log inter-arrival time (ms)
N_TRAIN, N_TEST = 2000, 500


def make_flows(n, suspicious):
    # Heavily overlapping classes: a real detector does not get cleanly
    # separable traffic, and thin decision margins are what let PCM
    # drift show up in the accuracy numbers.
    dur = np.random.normal(1.5 if suspicious else 2.0, 0.7, n)
    bps = np.random.normal(11.0 if suspicious else 10.0, 1.5, n)
    pkts = np.random.normal(90.0 if suspicious else 50.0, 50.0 if suspicious else 25.0, n)
    syn = np.random.normal(0.35 if suspicious else 0.12, 0.20 if suspicious else 0.10, n)
    ent = np.random.normal(2.0 if suspicious else 1.6, 0.7, n)
    unc = np.random.binomial(1, 0.4 if suspicious else 0.2, n).astype(float)
    pay = np.random.normal(300.0 if suspicious else 500.0, 180.0 if suspicious else 150.0, n)
    iat = np.random.normal(1.4 if suspicious else 2.0, 0.7, n)
    x = np.stack([dur, bps, pkts, syn, ent, unc, pay, iat], axis=1)
    y = np.full(n, 1 if suspicious else 0)
    return x, y


def build(n):
    xb, yb = make_flows(n // 2, False)
    xs, ys = make_flows(n // 2, True)
    x = np.concatenate([xb, xs])
    y = np.concatenate([yb, ys])
    idx = np.random.permutation(n)
    return torch.tensor(x[idx], dtype=torch.float32), torch.tensor(y[idx], dtype=torch.long)


x_train, y_train = build(N_TRAIN)
x_test, y_test = build(N_TEST)
mean, std = x_train.mean(0), x_train.std(0)
x_train, x_test = (x_train - mean) / std, (x_test - mean) / std
train_loader = DataLoader(TensorDataset(x_train, y_train), batch_size=64, shuffle=True)
test_loader = DataLoader(TensorDataset(x_test, y_test), batch_size=256)

# ------------------------------------------------------- float model
float_model = nn.Sequential(
    nn.Linear(8, 16), nn.ReLU(), nn.Linear(16, 2)
)
opt = torch.optim.Adam(float_model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()
for epoch in range(30):
    float_model.train()
    for xb, yb in train_loader:
        opt.zero_grad()
        loss_fn(float_model(xb), yb).backward()
        opt.step()


@torch.no_grad()
def accuracy(model):
    model.eval()
    correct = total = 0
    for xb, yb in test_loader:
        correct += (model(xb).argmax(1) == yb).sum().item()
        total += len(yb)
    return correct / total


n_params = sum(p.numel() for p in float_model.parameters())
float_acc = accuracy(float_model)
print(f"MODEL: 8 -> 16 -> 2 MLP, {n_params} weights, "
      f"trained 30 epochs on {N_TRAIN} synthetic flows")
print(f"FLOATING-POINT reference accuracy (test, n={N_TEST}): {float_acc:.4f}")

# ------------------------------------------------- analog PCM models
# Two deployments of the same trained weights:
#   A: with GlobalDriftCompensation (what a real deployment would use)
#   B: raw, no drift compensation (shows what drift costs uncorrected)
TIMES = [("t=0 (just programmed)", 0.0),
         ("t=1 hour", 3600.0),
         ("t=1 day", 86400.0),
         ("t=1 week", 604800.0)]


@torch.no_grad()
def probe_logits(model):
    # Logits on a fixed 256-sample probe batch — used to show drift is
    # really moving the weights even when accuracy barely changes.
    model.eval()
    xb, _ = next(iter(DataLoader(TensorDataset(x_test, y_test), batch_size=256)))
    return model(xb)


def run_pcm(compensate: bool, label: str):
    rpu = InferenceRPUConfig(
        noise_model=PCMLikeNoiseModel(g_max=25.0),
        drift_compensation=GlobalDriftCompensation() if compensate else None,
    )
    analog = convert_to_analog(float_model, rpu)
    analog.eval()
    analog.program_analog_weights()  # program once, read many times
    print(f"\nPCM (aihwkit PCMLikeNoiseModel, g_max=25.0) — {label}")
    ref_logits = probe_logits(analog)
    results = {}
    for name, t in TIMES:
        analog.drift_analog_weights(t)  # absolute time since programming
        acc = accuracy(analog)
        shift = (probe_logits(analog) - ref_logits).abs().mean().item()
        results[name] = acc
        print(f"  accuracy {name}: {acc:.4f}  (mean |logit shift| vs t=0: {shift:.4f})")
    return results


with_comp = run_pcm(True, "WITH global drift compensation")
without_comp = run_pcm(False, "WITHOUT drift compensation")

# ------------------------------------------------------------- summary
print("\nSUMMARY — test accuracy (n=500 synthetic flows)")
print(f"  floating-point reference:        {float_acc:.4f}")
for name, _ in TIMES:
    print(f"  PCM {name:<24}: with comp {with_comp[name]:.4f} | "
          f"no comp {without_comp[name]:.4f}")
print(f"\nDrift cost at 1 week: with comp "
      f"{(with_comp['t=0 (just programmed)'] - with_comp['t=1 week']) * 100:.1f} pts, "
      f"without comp "
      f"{(without_comp['t=0 (just programmed)'] - without_comp['t=1 week']) * 100:.1f} pts")
print("DONE — PCM Raven lab complete (simulation only, no PCM hardware).")
