---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: How messages are kept secret and survive damage
written_by: ai
---
# Computation - Encryption and QR Codes

Explains my [[Computation]] card (card 4, back). See also [[Computation - Logic and Limits]] and [[Computation - Timeline]].

## Encryption

**Two kinds.** With a shared key (AES), both sides hold the same secret. It is fast, but how do you share it? Public key methods (RSA, ECC, LWE) solve that. Browsers use one to agree on a key, then AES for the data.

Public key methods rest on problems that are easy one way and very hard backwards. Below, $x \bmod n$ is the remainder after dividing $x$ by $n$.

**RSA.** Multiplying two primes is easy, splitting the product $n$ is hard. Anyone can lock message $m$ into $c$ with the public $e$ and $n$. Only $d$, worked out from the secret primes, unlocks it.

$$c = m^e \bmod n \qquad m = c^d \bmod n$$

*Toy example:* primes 3 and 11 give $n = 33$, $e = 3$, $d = 7$. Message 4 locks to $4^3 \bmod 33 = 31$, and $31^7 \bmod 33 = 4$ again.

**ECC.** The curve is all points $(x, y)$ that fit the equation below, with $a$ and $b$ setting its shape. Two points can be added to give a third. Adding a point to itself $k$ times is quick, but finding $k$ from the result is very hard. So $k$ is the private key and the result is the public one. A 256-bit key matches about 3,072 bits of RSA.

$$y^2 = x^3 + ax + b$$

**LWE.** $A$ is a public grid of numbers, $s$ a secret list, and $q$ the number to take remainders by. $b$ is public too. Without the small random errors $e$, finding $s$ is school algebra. With them it is thought hard even for quantum computers, which could break RSA and ECC. The 2024 US standard ML-KEM uses a version of it.

$$b = As + e \bmod q$$

**AES.** One round turns a block of data $x$ into $x'$: $S$ swaps each byte using a table, $M$ mixes the bytes together, and $\oplus k$ combines them with key bits. After 10 to 14 rounds the result looks random.

$$x' = M \cdot S(x) \oplus k$$

## QR code anatomy

| Part | Why it is needed |
|---|---|
| Finder | Three corners tell the scanner where the code is and which way is up |
| Timing | Alternating squares let it count rows and columns |
| Format | Says how much repair data there is and which mask was used |
| Data | The message plus the repair data |
| Alignment | Corrects for tilt and curved surfaces |

**The mask** is one of eight patterns that flip some of the dots, so there are no big blank areas to confuse the scanner.

**How repair works.** Two points define a line. Send five points on it, and if one is wrong you can spot it and fix it. QR codes do the same with more complex curves.

**The 30%** is the highest of four levels (7, 15, 25, 30). It means 30% of the code's 8-dot blocks, message and repair data together. Cover a finder square and the code may not scan at all.

**Your card's code** says "DC CARD 4" and uses the 30% level.

## Test yourself

Why does a browser use both public key encryption and AES?

*Answer:* Public key methods agree on a secret with a stranger but are slow. AES is fast but needs that secret first.

## Sources

- [ML-KEM standard](https://csrc.nist.gov/pubs/fips/203/final), NIST
- [QR code standard](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.18004.2006.pdf)
