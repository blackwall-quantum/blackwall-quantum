# PCM lab — Raven on-device threat detection (SIMULATION)

## What this is, in plain words

A tiny threat-detection brain — a small neural network (8 inputs → 16 hidden
→ 2 outputs, 178 weights) that looks at 8 features of a network flow
(duration, bytes per second, packet count, SYN ratio, port entropy, uncommon
port, payload size, timing) and calls it **benign** or **suspicious**.

The network was trained normally, then its weights were "programmed" onto a
**simulated phase-change memory (PCM) crossbar** using IBM's free
open-source toolkit, AIHWKIT 1.2.0. In a PCM crossbar the weights live in the
memory cells themselves, and the math happens where the data sits — no
shuttling weights back and forth to a processor. That is why it is cheap on
power, which is the whole point for a device in the field.

## The numbers (actually observed, Dec 7, 2026)

Test set: 500 synthetic flows. Floating-point reference: **93.0%**.

| Time since programming | With drift compensation | Without compensation |
|---|---|---|
| Just programmed | 92.8% | 92.6% |
| 1 hour | 92.8% | 91.0% |
| 1 day | 91.6% | 89.2% |
| 1 week | 92.4% | 88.0% |

- **Drift cost at 1 week: 0.4 points with compensation, 4.6 points without.**
- The "mean logit shift" column in the output file proves the drift is real:
  without compensation the model's raw outputs wander further and further
  from their programmed values over time (0.32 → 1.19 → 1.70 → 1.95),
  while compensation holds them roughly steady (~0.4). Accuracy only
  tells part of the story; the shift shows the weights themselves moving.

## What it shows for Raven

1. **It works.** A detection model mapped onto PCM loses almost nothing at
   programming time (93.0% → 92.8%). Inference on PCM is viable.
2. **Drift is real but manageable.** Left alone, a week of PCM drift costs
   ~5 points of accuracy on this small model. With the standard global
   drift compensation — the kind a real deployment would use — the cost
   drops to under half a point.
3. **The operational rule it implies:** program once, read many times, and
   re-program or re-compensate on a schedule (Raven can carry that as a
   job — re-check the weights, re-program if they have wandered).

## What this is NOT — read this first

- **SIMULATION ONLY. No PCM chip is in any phone.** The Pixel 8 Pro has
  no phase-change memory hardware, and nothing here was measured on real
  PCM hardware. The device model comes from IBM's AIHWKIT
  (`PCMLikeNoiseModel`, calibrated on hardware measurements from a
  1-million-PCM-device chip), so the drift behaviour is realistic, but
  it is still a model, not a measurement.
- **The data is SYNTHETIC.** No real network traffic was used. The flows
  were generated from overlapping Gaussian blobs so the task is hard
  enough for drift to show up (a too-easy task hides drift entirely —
  the first run of this lab scored 100% and showed nothing, so the
  classes were deliberately made to overlap more).
- **Small scale.** 178 weights is a toy next to a real detector. The
  direction of the result (drift costs accuracy, compensation fixes
  most of it) is what transfers, not the exact percentages.

## How it fits the Blackwall stack

- **Raven (field actor):** PCM is the low-power brain Raven carries in
  the field — on-device inference, off-grid, without phoning home.
  The phone's Tensor NPU does this job today; PCM is the future
  hardware step for the same role.
- **Dark Intelligence (dashboard):** heavy analysis stays on the
  computer. PCM does not replace it; it pushes the first detection
  pass out to the edge.
- **PQC layer (ML-KEM / ML-DSA):** untouched by this lab. PCM changes
  how Raven *thinks*; PQC still protects what Raven *says* on the way
  back to Neon Gate.
- **Research value:** same pattern as the Qiskit and PQC labs — a
  verified, runnable, open-source result that can be shown (GitHub,
  Glow, NSF) as Blackwall research output. Like the QKD track, PCM is
  a research lane: PQC is the front door now, PCM in-memory inference
  is the next layer out.

## How to run it

```
cd blackwall-quantum/pcm-lab
./venv/bin/python pcm_raven_lab.py        # ~15 seconds, CPU only
```

Environment: Python 3.12 venv in `pcm-lab/venv/` with `aihwkit 1.2.0`
and `torch 2.15.0+cpu` (CPU-only PyTorch, installed from the PyTorch
CPU index after the full 539 MB wheel repeatedly failed to download
on this throttled connection). All free, Apache/MIT licensed.
Nothing was pushed to GitHub from this lab.
