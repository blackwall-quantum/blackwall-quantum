# Post-quantum crypto lab — research / prototyping ONLY

`pqc_roundtrip.py` uses **liboqs** (Open Quantum Safe project) through the
`liboqs-python` package. It implements the NIST-standardised algorithms:

- **ML-KEM-768** — key encapsulation (FIPS 203, the standard formerly
  known as Kyber-768)
- **ML-DSA-65** — digital signatures (FIPS 204, formerly Dilithium-3)

## Do NOT use this in production

liboqs is a research and prototyping library. Its maintainers state plainly
that it **must not be relied on in production or to protect sensitive
data**, and it carries **no FIPS 140-3 validation**. A regulated or
production system needs a FIPS-validated module (for example a certified
build such as AWS-LC), not liboqs.

Use this lab to learn the algorithms, measure them, and prototype the
Blackwall migration — then move to a validated implementation before
anything real depends on it.

## First run is slow — that is normal

`liboqs-python` compiles the whole liboqs C library from source the first
time it is imported (it builds every algorithm it ships). On this VM that
one-time build takes several minutes. After it finishes, the compiled
library is cached and every later run starts in seconds.

## What is actually installed here

To avoid that slow full build on this throttled VM, liboqs **0.16.0** was
built by hand with ONLY the two algorithms this lab uses, and installed to
`~/_oqs` (the standard place liboqs-python looks first):

- ML-KEM (all three sizes) and ML-DSA (all three sizes) — ON
- Everything else (Classic McEliece, Kyber, HQC, Falcon, SLH-DSA, SPHINCS+,
  MAYO, CROSS, UOV, LMS/XMSS, ...) — OFF

Build took ~1 minute instead of ~40+. `import oqs` now finds the prebuilt
library in `~/_oqs/lib` and does not rebuild. Source tree kept at
`/tmp/liboqs-build` (ephemeral); the installed library in `~/_oqs`
persists with the home directory.

To add another algorithm later (e.g. SLH-DSA), re-run the configure step
in `/tmp/liboqs-build` with that family's `-DOQS_ENABLE_*=ON` flag and
rebuild + reinstall — or delete `~/_oqs` and let `import oqs` do its
default full build (slow, but complete).
