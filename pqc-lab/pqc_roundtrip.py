"""
BLACKWALL QUANTUM — Lab 2: Post-quantum cryptography with liboqs
------------------------------------------------------------------
Two round trips using the NIST-standardised algorithms:

  1. ML-KEM-768  (key encapsulation) — Alice encapsulates a shared secret
     with Bob's public key; Bob decapsulates it with his private key.
     Both sides must end up with the SAME shared secret.
  2. ML-DSA-65   (digital signature) — sign a message with the private
     key, verify it with the public key.

RESEARCH / PROTOTYPING ONLY: liboqs has no FIPS 140-3 validation and its
maintainers state it must not be relied on in production or to protect
sensitive data. See PQC_NOTE.md in this folder.

Run:  ./venv/bin/python pqc_roundtrip.py
"""
import oqs

print("liboqs version:", oqs.oqs_version())
print()

# --- 1. ML-KEM-768 key encapsulation round trip ----------------------------
print("=== ML-KEM-768 key encapsulation ===")
kem = oqs.KeyEncapsulation("ML-KEM-768")
print("Algorithm details: NIST level", kem.details["claimed_nist_level"],
      "| length of shared secret:", kem.details["length_shared_secret"], "bytes")

# Bob generates a key pair and publishes the public key.
bob_public_key = kem.generate_keypair()

# Alice encapsulates a shared secret using Bob's public key.
ciphertext, alice_shared_secret = kem.encap_secret(bob_public_key)

# Bob decapsulates the shared secret from the ciphertext.
bob_shared_secret = kem.decap_secret(ciphertext)

print("Ciphertext length:", len(ciphertext), "bytes")
print("Alice's shared secret:", alice_shared_secret.hex())
print("Bob's   shared secret:", bob_shared_secret.hex())
kem_match = alice_shared_secret == bob_shared_secret
print("Shared secrets match:", kem_match)
assert kem_match, "KEM round trip FAILED: secrets do not match"
print("ML-KEM-768 ROUND TRIP VERIFIED.")
print()

# --- 2. ML-DSA-65 signature sign / verify round trip ------------------------
print("=== ML-DSA-65 digital signature ===")
sig = oqs.Signature("ML-DSA-65")
print("Algorithm details: NIST level", sig.details["claimed_nist_level"])

# Signer generates a key pair.
signer_public_key = sig.generate_keypair()

message = b"Blackwall quantum research test - ML-DSA-65"
signature = sig.sign(message)
print("Message:", message.decode())
print("Signature length:", len(signature), "bytes")

# Anyone with the public key can verify.
valid = sig.verify(message, signature, signer_public_key)
print("Signature verifies:", valid)
assert valid, "Signature verification FAILED"

# Tamper check: a changed message must NOT verify.
tampered = sig.verify(b"Blackwall quantum research test - TAMPERED",
                      signature, signer_public_key)
print("Tampered message verifies (must be False):", tampered)
assert not tampered, "Tampered message verified — something is wrong"
print("ML-DSA-65 SIGN / VERIFY ROUND TRIP VERIFIED.")
print()
print("ALL PQC ROUND TRIPS PASSED.")
