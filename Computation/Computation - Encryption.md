---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: How RSA, ECC, LWE and AES lock data, with a small worked example of each public key method
written_by: ai
---
# Computation - Encryption

Explains part of my [[Computation]] card (card 4, back).

## Encryption

- **Shared key** (AES): both sides hold the same secret. Fast, but strangers can't share it safely.
- **Public key** (RSA, ECC, LWE): one key is public, its partner secret. Slow, so browsers use it to agree on an AES key, which then encrypts the data.

Public key methods use steps that are easy one way and very hard backwards. **Mod** means the remainder after dividing: $29 \bmod 6 = 5$. For a negative number, add first: $-8 \bmod 17 = -8 + 17 = 9$.

### RSA

Anyone can lock message $m$ into $c$ with the public $e$ and $n$. Only the secret $d$ unlocks it.

$$c = m^e \bmod n \qquad m = c^d \bmod n$$

*Toy example:*

1. Pick two secret primes, 3 and 11. Their product is $n = 33$.
2. Subtract 1 from each and multiply: $2 \times 10 = 20$.
3. Pick $e = 3$, which shares no factor with 20.
4. Find $d$ so that $e \times d$ leaves remainder 1 when divided by 20: $d = 7$, since $3 \times 7 = 21$.
5. Lock message 4: $4^3 \bmod 33 = 31$. Unlock: $31^7 \bmod 33 = 4$. (Take the remainder after each multiplication to keep numbers small.)

**Why it works:** locking then unlocking gives $m^{3 \times 7} = m^{21}$. Here the remainders of powers of $m$ repeat every 20 powers, so $m^{21}$ gives the same as $m^1$, the message.

**Why it is safe:** finding $d$ needs the 20, which needs the primes. A real $n$ has over 600 digits, too many to split into its primes.

### ECC

Elliptic curve cryptography. The curve is all points $(x, y)$ that fit this, with $a$ and $b$ setting its shape:

$$y^2 = x^3 + ax + b$$

To "add" two points, draw a line through them, find where it hits the curve again, and flip that point top to bottom. To add a point to itself, use the line that just touches the curve there.

- **Private key:** a whole number $k$, nearly 80 digits long in real use.
- **Public key:** $kG$, an agreed public point $G$ added up $k$ times.

*Example:* Ann picks 2 and publishes $2G$. Bob picks 3 and publishes $3G$. Each multiplies the other's point by their own number, so both get $6G$, which they turn into an AES key.

**Why it is safe:** getting $kG$ from $k$ is quick, because you can keep doubling: $G$, $2G$, $4G$, $8G$, then add the ones you need. Finding $k$ from $kG$ has no such shortcut, and there are far too many values to try. (Real systems also take remainders by a huge prime.)

**Why keys are short:** RSA has known shortcuts for splitting $n$; ECC has none as good. A 256-bit ECC key matches a 3,072-bit RSA key.

### LWE

Learning with errors. The remainder is taken of the whole right side.

$$b = As + e \bmod q$$

- **Public:** $A$ (a grid of numbers), $b$ and $q$.
- **Secret:** $s$ (a list of numbers) and $e$ (small random errors, not RSA's $e$).
- **$As$:** multiply each row of $A$ by $s$, number by number, and add up.

*Toy example, sending one bit with one secret number:* $q = 17$, $s = 3$.

1. The receiver publishes many rows of $A$ and $b$. One has $A = 5$ and error 1, so $b = (5 \times 3 + 1) \bmod 17 = 16$.
2. The sender adds up a few random rows. Here, just this one: 5 and 16.
3. To send a 1, the sender adds about $q/2$ to $b$: $(16 + 8) \bmod 17 = 7$. To send a 0, nothing. Here 5 and 7 go out.
4. The receiver takes away $A \times s$: $(7 - 5 \times 3) \bmod 17 = 9$. Only the bit and small errors are left. Near $q/2$ means 1; near 0 or just below $q$ means 0. So 9 means 1.

**Why it is safe:** without the errors, finding $s$ is school algebra. With them, and hundreds of secret numbers, it is thought hard even for a quantum computer big enough to break RSA and ECC. So it is called quantum-safe, and the 2024 US standard ML-KEM uses a version of it.

### AES

Advanced Encryption Standard. It scrambles blocks of 16 bytes over 10 to 14 rounds. One round turns block $x$ into $x'$:

$$x' = M \cdot S(x) \oplus k$$

- $S$ swaps each byte for another, using a fixed table.
- $M$ moves and mixes the bytes, so one changed byte spreads. (The last round only moves them.)
- $\oplus\, k$ mixes in key bits, different ones each round. $\oplus$ is XOR: 1 when two bits differ, 0 when they match. Doing it twice undoes it. $S$ and $M$ can be undone too, so unlocking runs the rounds backwards with the same key.

**Why it is safe:** no practical shortcut beats guessing the key. Keys have 128, 192 or 256 bits, and each extra bit doubles the guesses.

## Test yourself

1. With the toy RSA keys, lock message 2, then unlock it.
2. In the LWE example, the sender sends a 0 instead. What does the receiver find?

*Answers:*

1. $2^3 \bmod 33 = 8$, then $8^7 \bmod 33 = 2$.
2. The sender sends 5 and 16. $(16 - 5 \times 3) \bmod 17 = 1$, near 0, so the bit is 0.

## Sources

- [ML-KEM standard](https://csrc.nist.gov/pubs/fips/203/final), NIST
- [Matching key sizes for RSA and ECC](https://www.keylength.com/en/4/), from NIST's recommendations
