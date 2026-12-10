# Red Wire Witch LLC

## Quantum Privacy Engineering Group

*Building private systems today that stays safe tomorrow.*

**TESTNET SAMPLE — not a real customer wallet. Partial score: 4 of 5 categories graded.**

Date: December 10, 2026 · Chain: XRP Ledger Testnet only · Read from public addresses only — no private keys, no seed phrases, no real funds.

## What we do

- Cryptocurrency wallet auditing
- Blockchain security assessment
- Smart contract security reviews
- Cryptographic vulnerability analysis

## How to read your score

Higher is better. **80–100 Ready** — little legacy exposure, keep watching. **55–79 Exposed** — real legacy math in use, plan the move. **30–54 At risk** — exposed keys or heavy reuse, migrate first, transact second. **0–29 Critical** — long-lived exposed keys hold value, treat migration as urgent.

A quantum computer in the future could break the older signature math still used today. This scorecard shows where that older math is, and what to do first. It is not a promise that any coin is "quantum-proof."

---

## Account 1 — Lab account (fresh test account)

Address: `rD4UjMEVqsBVUadrRMCBREV2HyFp4Bi8tz` · 100 test XRP · 1 transaction in sample

### **76 / 100 — Exposed**

| Area | Grade | What it means | Do this first |
|---|---|---|---|
| Signatures | 70 | No signatures of its own seen yet, but no quantum-safe signature shown either. | Don't send from the master key until a quantum-safe option is available; when it is, move to ML-DSA first. |
| Public keys | 90 | Its own key has not appeared on-chain yet. | Keep the master key off-chain — avoid a first payment on the old math if you can. |
| Address use | 85 | One payment in, no reuse seen. | Use a fresh address for each new purpose once you start sending; don't reuse this one. |
| Key age | Ungraded | Can't be graded — no account creation date came back in this read. | A full-history read is needed before this can be scored. Don't guess it. |
| Ready to move | 55 | Simple account, nothing complicated to unwind, but no quantum-safe path shown yet. | Plan the move now, while it's simple — and watch for the ML-DSA update. |

**Bottom line:** mostly unexposed because it hasn't sent anything yet. The score falls the moment it makes its first payment on the old math.

---

## Account 2 — Faucet reference account (public Testnet faucet)

Address: `rJjHYTCPpNA3qAM8ZpCDtip3a8xg7B8PFo` · Latest 50 transactions sampled

### **14 / 100 — Critical**

| Area | Grade | What it means | Do this first |
|---|---|---|---|
| Signatures | 10 | All 50 sampled payments signed with the same old math (Ed25519), none quantum-safe. | Stop signing everything with the same old key — this is the first thing to move when ML-DSA lands. |
| Public keys | 5 | One key is visible in every single sampled payment. | Treat that key as fully exposed and plan to replace it. |
| Address use | 15 | Same address used for all 50 payments, linked to 20 other accounts. | Don't keep using one address for everything; split purposes across fresh addresses. |
| Key age | Ungraded | Can't be graded — no account creation date came back in this read. | A full-history read is needed before this can be scored. |
| Ready to move | 35 | The structure itself is simple, but 100 Tickets and a large owner count make it a bigger job. | Test the move on a small test account first, before touching this one. |

**Bottom line:** everything is out in the open on the old math. Treat migration as urgent — and note this is a public faucet, not a typical person's wallet; its reuse is by design.

---

## What to do first — in order

1. **Stop exposing new keys.** Don't make a first payment from a key you want to keep.
2. **Replace the most exposed key first.** The key seen in the most payments goes first.
3. **Use fresh addresses.** One address, one purpose — stop linking payments together.
4. **Plan the move to quantum-safe signatures (ML-DSA).** When the chain supports it, move — and keep the new keys offline in the vault until then.

**Next step:** the vault. The scanner shows the risk; the vault holds the answer — keys kept offline, wrapped in quantum-safe protection, opening only on a signed order. Ask about the vault handoff when you're ready to move.

---

## What you get — test pricing

*Test pricing only — not locked pricing. Pricing was not on the landing-page bio or on the Step 4 scorecard; it is in this ad draft for Terry's review, and can be removed.*

- **$249 — Cryptocurrency wallet auditing only.** One wallet / one chain scan: the score, the per-category grades, and what to fix first.
- **$999 — Full package.** Wallet auditing **plus** blockchain security assessment, smart contract security reviews, and cryptographic vulnerability analysis.

## Contact

**Email: redwirewitch@gmail.com**

*We build the map and the vault. You hold the keys and the gate.*

---

*Limits — read this before acting on the score: this is a testnet sample, not a real customer wallet. Scores are partial (4 of 5 categories); key age is ungraded for both accounts. Lab sample: 1 transaction. Faucet sample: latest 50 transactions only, not full history. ML-DSA-44 and ML-DSA-65 were not detected on either account. Test funds only. No weights, no formula, no detection/scoring method, no code. Contact: redwirewitch@gmail.com · Red Wire Witch LLC — Quantum Privacy Engineering Group*
