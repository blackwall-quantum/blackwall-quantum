# Running on REAL IBM quantum hardware — the one step Terry does himself

The Bell state in `bell_state.py` runs on Qiskit's **local Aer simulator** — a
normal computer pretending to be a quantum computer. No account needed.

To run the same circuit on a **real IBM quantum processor**, Terry must do
this himself (Muse does not create accounts or handle his credentials):

1. Go to **https://quantum.ibm.com** and create a free IBM ID.
   (Free "Open Plan" — no credit card. It gives 10 minutes of real quantum
   processor time per 28 days, which is plenty: most test circuits use a
   fraction of a second of processor time. Queue time is the wait, not
   processor time.)
2. On the IBM Quantum dashboard, copy his **API token** (Account page).
   Keep it private — never paste it into a shared notebook or a public repo;
   anyone with it can spend his free minutes.
3. In this lab's venv, save it once:
   ```
   ./venv/bin/python -c "from qiskit_ibm_runtime import QiskitRuntimeService; QiskitRuntimeService.save_account(channel='ibm_quantum', token='PASTE_TOKEN_HERE')"
   ```
4. Then the same Bell circuit runs on real hardware by swapping the backend:
   ```python
   from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
   service = QiskitRuntimeService()
   backend = service.least_busy(operational=True, simulator=False)
   sampler = SamplerV2(backend)
   job = sampler.run([qc])   # qc = the same Bell circuit, without measurements removed
   ```
   (SamplerV2 expects the circuit without explicit classical measurement
   mapping in the same way — the `bell_state.py` circuit works as-is with
   SamplerV2; see the Qiskit Runtime docs if the API changes.)

No token is stored anywhere in this lab. Nothing here is signed in to IBM.
