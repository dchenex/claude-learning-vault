---
tags: [reference-card, computing, logic, frozen]
card: 4
side: back
updated: 2026-12-29
---

# Computation

Card 4, back. Front: [[Music]]. All cards: [[Reference Cards]].

![[Card 4 back - Computation.png]]

## Logic gates

NOT uses input A only.

| A | B | AND ∧ | OR ∨ | NAND | NOT ¬ |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 |

## Encryption

| Method | Equation | Cue |
|---|---|---|
| RSA | $c = m^e \bmod n$ | secret primes |
| ECC | $y^2 = x^3 + ax + b$ | short keys |
| LWE | $b = As + e \bmod q$ | quantum-safe |
| AES | $x' = M \cdot S(x) \oplus k$ | one shared key |

## Computing equations

[[Statistics - Entropy|Entropy]]:

$$H = -\sum p\log_2 p$$

De Morgan's law:

$$\neg(A \land B) = \neg A \lor \neg B$$

Moore's law:

$$N = N_0\,2^{t/2\,\text{yr}}$$

Nyquist sampling:

$$f_s > 2f_{max}$$

[[Statistics - Bayes' Theorem|Bayes' theorem]]:

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

Attention (uses [[Statistics - Softmax|softmax]]):

$$\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

## Big O

Typical work as input n grows, slowest first.

| Growth | Example |
|---|---|
| $2^n$ | every subset |
| $n^2$ | bubble, insertion, selection sort |
| $n \log n$ | merge, quick, heap sort |
| $n$ | counting, radix sort |
| $\log n$ | binary search |
| $1$ | hash lookup |

- **Halting problem:** will it ever stop?
- **P vs NP:** easy check, easy solve?

## QR code anatomy

Can survive up to 30% damage.

| Part | Job |
|---|---|
| Finder | big squares mark corners |
| Timing | dashed lines set the grid |
| Format | strips say how to decode |
| Data | the dots, with repair bits |
| Alignment | small square fixes skew |

## Computing timeline

**Bold** = programming language.

| Year | What | Language known for |
|---|---|---|
| 1936 | Turing machine |  |
| 1945 | ENIAC |  |
| 1947 | Transistor |  |
| 1947 | **Assembly** | hardware |
| 1952 | Compiler |  |
| 1956 | Hard drive |  |
| 1957 | **Fortran** | science |
| 1958 | Microchip |  |
| 1960 | **COBOL** | business |
| 1964 | Mouse |  |
| 1969 | ARPANET |  |
| 1971 | Email |  |
| 1971 | Microprocessor |  |
| 1972 | **C** | systems |
| 1974 | **SQL** | data |
| 1981 | IBM PC |  |
| 1983 | TCP/IP |  |
| 1985 | **C++** | objects |
| 1991 | The Web |  |
| 1991 | Linux |  |
| 1991 | **Python** | clarity |
| 1993 | **R** | statistics |
| 1994 | QR code |  |
| 1995 | **PHP** | web pages |
| 1995 | **Java** | portability |
| 1995 | **JavaScript** | the web |
| 1997 | Wi-Fi |  |
| 1999 | GPU |  |
| 2000 | **C#** | .NET |
| 2007 | iPhone |  |
| 2009 | **Go** | servers |
| 2012 | **TypeScript** | types |
| 2014 | **Swift** | Apple apps |
| 2015 | **Rust** | safety |
| 2017 | Transformer |  |
| 2022 | ChatGPT |  |
