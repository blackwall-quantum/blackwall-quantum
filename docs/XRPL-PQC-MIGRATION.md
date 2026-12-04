# Post-Quantum Cryptography for the XRP Ledger: A Migration Bridge

**Author:** Terry Gonyou — Blackwall Quantum (github.com/blackwall-quantum)
**Contact:** greyhatcyberpunk@gmail.com
**Date:** December 4, 2026
**Source labs:** https://github.com/blackwall-quantum/blackwall-quantum

## What this document is — and is not

This is a bridge document. It maps verified, general-purpose post-quantum
cryptography (PQC) lab results onto the XRP Ledger's published quantum
migration plan. The labs below are **general PQC research** — they are not
XRPL code, no XRPL transaction was signed with them, and nothing in this
document claims an XRPL integration exists. What it does show is that the
exact cryptographic mechanics XRPL's migration depends on have been built,
run, and verified in the open by this project.

## 1. The verified lab results

Built and verified **November 27, 2026**, in the public repo above
(`pqc-lab/pqc_roundtrip.py`, using liboqs-python 0.16.0 / Open Quantum Safe).
Full output is saved in `pqc-lab/pqc_roundtrip_output.txt`.

### ML-KEM-768 — key encapsulation (NIST FIPS 203, level 3)

- Alice encapsulates a shared secret with Bob's public key; Bob
  decapsulates it.
- Shared secret: 32 bytes. Ciphertext: 1,088 bytes.
- Alice's and Bob's shared secrets matched exactly.
- **Result: ML-KEM-768 ROUND TRIP VERIFIED.**

### ML-DSA-65 — digital signatures (NIST FIPS 204, level 3)

- Message signed and verified with the public key: **verifies: True**.
- Tampered message: **verifies: False** (as required).
- Signature length: 3,309 bytes.
- **Result: ML-DSA-65 SIGN / VERIFY ROUND TRIP VERIFIED.**

**ALL PQC ROUND TRIPS PASSED.**

## 2. Where the XRP Ledger is going

The XRP Ledger Foundation's 2027 protocol roadmap (updated November 4,
2026) lays out a quantum-resistant account design, and Ripple's four-phase
plan targets a full network transition **by 2028**:

- **The scheme: ML-DSA-44.** Account owners register a new ML-DSA-44
  signing key, then disable the original master key — keeping the same
  address, with no increase to the base transaction fee. The design also
  extends to validators and validator-list publishers.
- **The timeline:** a dedicated migration study in the first half of 2027,
  then development, review, and audit work into late 2027 / 2028. A formal
  amendment for native post-quantum signatures targets completion no later
  than 2028.
- **Current status:** ML-DSA is already running on AlphaNet (a pre-Devnet
  test network). Hybrid post-quantum + elliptic-curve signatures are planned
  for Devnet. **No post-quantum signature is live on mainnet today** — the
  work is a draft specification and research direction, subject to community
  review and validator consensus.
- **The cost of the size:** an ML-DSA-44 public key is 1,312 bytes and its
  signature 2,420 bytes, against ~105 bytes for today's keys and signatures
  combined — storage and bandwidth are open questions for the migration
  study.

## 3. The bridge: how the lab results map onto XRPL's plan

| XRPL migration need | What the lab verified |
|---|---|
| Quantum-resistant signatures (ML-DSA family, FIPS 204) | ML-DSA sign/verify round trip passes, including tamper rejection |
| Key establishment for secure links (validators, infrastructure) | ML-KEM-768 encapsulation round trip passes, both sides deriving the identical shared secret |
| Confidence the mechanics work before mainnet | Both round trips run end-to-end from public, re-runnable code |

One honest difference: the lab used **ML-DSA-65** (NIST level 3) while XRPL
selected **ML-DSA-44** (level 2). They are the same algorithm family under
the same standard (FIPS 204) — the same sign/verify mechanics, the same
lattice construction — with different parameter sets and signature sizes.
The lab demonstrates the mechanism XRPL will rely on; it is not a
drop-in test of XRPL's exact parameters. A follow-up run at ML-DSA-44
parameters is a natural next step.

Likewise, ML-KEM-768 is not part of XRPL's published account-signature
plan, which is signature-focused. It matters for the other half of the
migration: securing the key exchange on validator links, infrastructure,
and any transport layer around the ledger.

## 4. Why now: the NSA's December 2, 2026 advisory

On December 2, 2026, the U.S. National Security Agency issued the advisory
**"Immediate Actions to Push Toward Post-Quantum" (PP-26-4956)**, telling
owners, operators, and vendors of National Security Systems to
"immediately accelerate" the transition to post-quantum cryptography. The
advisory orders six actions, starting with a cryptographic inventory, and
points to CNSA 2.0 (the NIST-standard algorithms, including ML-KEM and
ML-DSA). New NSS acquisitions must generally support CNSA 2.0 from
January 1, 2027. A joint statement the same day from the NSA, CISA, and the
Office of the National Cyber Director noted AI-lab disclosures affecting
the security of some cryptography in use today, while assessing they do
not pose an immediate, widespread threat. Eight major technology companies
backed the call to move faster the same day.

The urgency is the same urgency XRPL's roadmap answers: migration takes
years, so the work — inventory, experimentation, verified implementations —
has to happen before the threat, not after it.

## 5. What comes next

1. **ML-DSA-44 parameter run** — re-run the signature lab at XRPL's exact
   parameter set, and publish the results alongside the ML-DSA-65 run.
2. **Migration-study input** — the verified round trips, with their exact
   key/signature sizes, are usable reference material for XRPL's H1 2027
   migration study on storage, bandwidth, and fee impact.
3. **Key-exchange layer** — extend the ML-KEM-768 work toward a
   hybrid (classical + PQC) key exchange, the pattern the NSA advisory
   points to for TLS 1.3 (IETF RFC 10024).
4. **XRPL-native demonstration** — once XRPL's post-quantum work reaches
   Devnet, test the lab's signature flow against it and publish what
   passes and what does not.

## Sources

- Blackwall Quantum labs (verified Nov 27, 2026):
  https://github.com/blackwall-quantum/blackwall-quantum
- XRP Ledger Foundation 2027 protocol roadmap (updated Nov 4, 2026) —
  quantum-resistant accounts via ML-DSA-44, full transition targeted by
  2028; see also reporting at
  https://www.crowdfundinsider.com/2026/11/322890-xrp-ledger-focuses-on-plan-for-quantum-resistant-accounts-at-no-added-cost-to-users/
  and https://crypto.news/xrp-ledger-quantum-resistant-accounts-2028/
- NSA advisory "Immediate Actions to Push Toward Post-Quantum" (PP-26-4956),
  Dec 2, 2026; see https://www.eweek.com/news/nsa-post-quantum-cryptography-migration/
- NIST FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA), standardized August 2024.

*Research / prototyping only: liboqs has no FIPS 140-3 validation and its
maintainers state it must not be relied on in production or to protect
sensitive data. See `pqc-lab/PQC_NOTE.md`.*
