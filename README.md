# BLACKWALL QUANTUM — two free, open-source labs

Built 2026-11-27 on this VM. Free only, above board only. No accounts were
created, nothing was paid for, nothing was bought.

Two labs, each with its own Python venv so they never interfere:

| Lab | Folder | What it is |
|-----|--------|-----------|
| 1 — Qiskit (quantum computing) | `qiskit-lab/` | Build and run quantum circuits locally; ready to run on real IBM hardware once Terry creates his own free IBM ID |
| 2 — Post-quantum cryptography | `pqc-lab/` | NIST-standard post-quantum algorithms (ML-KEM-768, ML-DSA-65) via the Open Quantum Safe library |
## Labs

1. Qiskit Bell-state lab
2. PQC lab (ML-KEM / ML-DSA)
3. PCM Raven lab (simulated PCM inference)
4. Raven agent lab (autonomy + agent security)

---

## Lab 1 — Qiskit: Bell state on the Aer simulator

**Installed (verified 2026-11-27):**
- qiskit **2.6.2**, qiskit-aer **0.18.4**, qiskit-ibm-runtime **0.52.1**
- numpy 2.5.5, scipy 1.18.1, rustworkx 0.18.1

**Script:** `qiskit-lab/bell_state.py` — builds a 2-qubit Bell state
(|00> + |11>) / sqrt(2) and runs it on the local Aer simulator.

**Re-run:**
```
cd qiskit-lab
./venv/bin/python bell_state.py
```

**Verified output** (saved in `qiskit-lab/bell_state_output.txt`):
```
Circuit:
     ┌───┐     ┌─┐
q_0: ┤ H ├──■──┤M├───
     └───┘┌─┴─┐└╥┘┌─┐
q_1: ─────┤ X ├─╫─┤M├
          └───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1

Measurement counts (1024 shots):
  00: 490
  11: 534

P(00) = 0.479   P(11) = 0.521   P(other) = 0.000
BELL STATE VERIFIED: qubits are entangled (|00> + |11>) / sqrt(2).
```

That is exactly what a Bell state should give: ~50% `00`, ~50% `11`,
~0% anything else.

**Real hardware — the one step Terry does himself:** see
`qiskit-lab/IBM_HARDWARE_NOTE.md`. He creates a free IBM ID at
quantum.ibm.com, copies his API token, and the same circuit runs on a real
IBM processor (Open Plan: 10 free QPU minutes per 28 days, no credit card).
No token is stored anywhere in this lab.

---

## Lab 2 — Post-quantum cryptography (OQS / liboqs)

**Installed (verified 2026-11-27):**
- liboqs-python **0.16.0.2** (Open Quantum Safe)

**Script:** `pqc-lab/pqc_roundtrip.py` — two round trips:
1. **ML-KEM-768** key encapsulation: Alice encapsulates a shared secret with
   Bob's public key; Bob decapsulates it. Both sides must get the same secret.
2. **ML-DSA-65** digital signature: sign a message, verify with the public
   key; a tampered message must NOT verify.

**Re-run:**
```
cd pqc-lab
./venv/bin/python pqc_roundtrip.py
```

**Verified output** (saved in `pqc-lab/pqc_roundtrip_output.txt`, re-run 2026-11-27):
```
liboqs version: 0.16.0

=== ML-KEM-768 key encapsulation ===
Algorithm details: NIST level 3 | length of shared secret: 32 bytes
Ciphertext length: 1088 bytes
Alice's shared secret: f78231ef17f43b4362ef89ff9a313369f3ff07b9e0117719cb399dd782f48d08
Bob's   shared secret: f78231ef17f43b4362ef89ff9a313369f3ff07b9e0117719cb399dd782f48d08
Shared secrets match: True
ML-KEM-768 ROUND TRIP VERIFIED.

=== ML-DSA-65 digital signature ===
Algorithm details: NIST level 3
Message: Blackwall quantum research test - ML-DSA-65
Signature length: 3309 bytes
Signature verifies: True
Tampered message verifies (must be False): False
ML-DSA-65 SIGN / VERIFY ROUND TRIP VERIFIED.

ALL PQC ROUND TRIPS PASSED.
```

Both round trips pass: the ML-KEM-768 shared secret is identical on both
sides, and the ML-DSA-65 signature verifies for the real message and fails
for a tampered one.

**Research / prototyping only:** liboqs has no FIPS 140-3 validation and its
maintainers state it must not be relied on in production or to protect
sensitive data. See `pqc-lab/PQC_NOTE.md`. First run is slow — liboqs
compiles its whole C library from source on first import (several minutes
on this VM); after that it is cached and runs start in seconds.

---

## Next steps

1. **Terry's IBM ID** — he creates it himself at quantum.ibm.com (see
   `qiskit-lab/IBM_HARDWARE_NOTE.md`). Then the Bell circuit — and any
   circuit we write next — can run on real IBM hardware.
2. **Raven as the prototyping platform** — per Terry's direction, Raven is
   the platform these labs prototype on. These two labs are the first
   research pieces feeding into that.
3. **Pixel 8 phone as field sensor** — a future hardware step. The Pixel 8
   is **NOT bought yet**; nothing is to be bought without Terry's go.
4. **Quantum research directions from here:** Grover's algorithm and what
   it means for symmetric crypto key sizes; Shor's algorithm and the
   "harvest now, decrypt later" threat model (why ML-KEM/ML-DSA migration
   matters now); benchmarking ML-KEM vs ML-DSA key/signature sizes and
   timings for Blackwall's use; post-quantum TLS via OQS-OpenSSL.
