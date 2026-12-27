---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: How RSA, ECC, LWE and AES work, and which survive quantum computers.
written_by: ai
---
# Computation - Encryption

Explains this section of my card: [[Computation#Encryption|Encryption]]. Part of [[Computation - Overview]].

Two families. With a **shared key** (AES), both sides use the same secret. It is fast, but how do you share the secret first? **Public key** methods (RSA, ECC, LWE) solve that: anyone can lock, and only the owner can unlock. Your browser uses public key to agree on a secret, then AES for the actual data.

All public key methods need a problem that is easy one way and very hard backwards.

**RSA, $c = m^e \bmod n$.** Multiplying two primes is easy, and splitting the product is hard. $n$ is the product and is public. The primes are the secret.

*Toy example:* primes 3 and 11 give $n = 33$. Public $e = 3$, private $d = 7$. Send $m = 4$: $4^3 = 64$, and $64 \bmod 33 = 31$. Unlock it: $31^7 \bmod 33 = 4$. Real keys use primes hundreds of digits long.

**ECC, $y^2 = x^3 + ax + b$.** Points on this curve can be "added". Adding a point to itself $k$ times is quick, but working out $k$ from the result is not. It is harder to attack than factoring, so a 256-bit key is about as strong as a 3,072-bit RSA key.

**LWE, $b = As + e \bmod q$.** Learning With Errors. Without $e$ this is ordinary simultaneous equations, which school algebra solves. Add small random errors and it becomes very hard, even for quantum computers as far as anyone knows. A large quantum computer *would* break RSA and ECC, so the US standards body NIST published a replacement based on a form of LWE in August 2024, called ML-KEM.

**AES, $x' = M \cdot S(x) \oplus k$.** One round of scrambling:

- $S(x)$ swaps each byte using a fixed table
- $M$ stands for mixing the bytes together
- $\oplus k$ combines the result with key bits. $\oplus$ is XOR, which undoes itself if applied twice.

Repeat 10 to 14 times and changing one input bit changes about half the output.

**Remember:** these are rarely broken by mathematics. Weak passwords, tricked people and buggy software are the usual way in.

## Sources

- [NIST post-quantum standard, FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)
