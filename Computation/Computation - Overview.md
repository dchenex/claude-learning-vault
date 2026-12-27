---
tags: [reference-card, explained, index, computing, logic]
updated: 2026-12-27
summary: Overview of the notes that explain my Computation card, with practice questions.
written_by: ai
---
# Computation - Overview

These notes explain my [[Computation]] card (card 4, back), one note per section.

**The big idea:** simple switches, stacked in layers, can compute anything computable. The rest of the card is about the limits: how fast, how secret, how compressed, and what can never be computed at all.

| Note | What it covers |
|---|---|
| [[Computation - Logic Gates]] | What each gate does and why NAND alone can build a computer. |
| [[Computation - Encryption]] | How RSA, ECC, LWE and AES work, and which survive quantum computers. |
| [[Computation - Equations]] | Entropy, De Morgan, Moore, Nyquist, Bayes and attention, each with an example. |
| [[Computation - Big O]] | How work grows with size, plus the halting problem and P vs NP. |
| [[Computation - QR Codes]] | What each part of a QR code does, and what the code on the card says. |
| [[Computation - Timeline]] | Why each of the 36 milestones mattered. |

## Test yourself

Try these before reading the answers.

1. Work out A NAND A when A is 0, then when A is 1. Which gate is it?
2. Rewrite "not (raining or cold)" without brackets.
3. An algorithm takes 1 second for 1,000 items. How long for 10,000 if it is $n$? If it is $n^2$?
4. What is the lowest sample rate that can capture a 5 kHz tone?
5. Why does your browser use both public key encryption and AES?

## Answers

1. 1, then 0. It is NOT.
2. Not raining *and* not cold.
3. 10 seconds, and 100 seconds.
4. Just above 10 kHz.
5. Public key methods agree on a secret with a stranger, but are slow. AES is fast but needs a shared secret first.

**A harder next step:** build a half adder from NAND gates only, on paper or in a free simulator such as [NandGame](https://nandgame.com/), then keep going until you have a working computer.

## Sources

- [Attention Is All You Need](https://arxiv.org/pdf/1706.03762), including the reason for $\sqrt{d_k}$
- [NIST post-quantum standard, FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)
- [Kathleen Booth](https://mathshistory.st-andrews.ac.uk/Biographies/Booth_Kathleen/), MacTutor
- [ISO/IEC 18004, the QR code standard](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.18004.2006.pdf)
- The code on the card was decoded from the card's picture, and the Big O times and RSA example were calculated for this note
- [Apple M1 Max, 57 billion transistors](https://www.eenewseurope.com/en/apple-m1-max-boasts-57-billion-transistors-on-a-5nm-process/)

Anything not listed here is standard textbook material that was not looked up again.
