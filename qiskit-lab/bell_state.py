"""
BLACKWALL QUANTUM — Lab 1: Qiskit Bell state on the Aer simulator
------------------------------------------------------------------
Builds a 2-qubit Bell state (|00> + |11>) / sqrt(2) and runs it on
Qiskit's local Aer simulator. No account, no hardware, no cost.

To run on REAL IBM hardware later, Terry must first create his own free
IBM ID at quantum.ibm.com and copy his API token — see IBM_HARDWARE_NOTE.md
in this folder. The same circuit code then runs via qiskit-ibm-runtime.

Run:  ./venv/bin/python bell_state.py
"""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# --- Build the Bell state circuit -------------------------------------------
qc = QuantumCircuit(2, 2)
qc.h(0)          # Hadamard on qubit 0 -> superposition
qc.cx(0, 1)      # CNOT: entangle qubit 1 with qubit 0
qc.measure([0, 1], [0, 1])

print("Circuit:")
print(qc.draw())
print()

# --- Run on the local Aer simulator -----------------------------------------
simulator = AerSimulator()
compiled = transpile(qc, simulator)
job = simulator.run(compiled, shots=1024)
result = job.result()
counts = result.get_counts()

print("Measurement counts (1024 shots):")
for outcome in sorted(counts):
    print(f"  {outcome}: {counts[outcome]}")

# --- Check: a Bell state should give ~50% '00' and ~50% '11', ~0% else ------
total = sum(counts.values())
p00 = counts.get("00", 0) / total
p11 = counts.get("11", 0) / total
p_other = 1.0 - p00 - p11
print()
print(f"P(00) = {p00:.3f}   P(11) = {p11:.3f}   P(other) = {p_other:.3f}")
assert abs(p00 - 0.5) < 0.1, "P(00) should be ~0.5 for a Bell state"
assert abs(p11 - 0.5) < 0.1, "P(11) should be ~0.5 for a Bell state"
assert p_other < 0.05, "Bell state should have almost no 01/10 outcomes"
print("BELL STATE VERIFIED: qubits are entangled (|00> + |11>) / sqrt(2).")
