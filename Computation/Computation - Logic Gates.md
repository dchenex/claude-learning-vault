---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: What each gate does and why NAND alone can build a computer.
written_by: ai
---
# Computation - Logic Gates

Explains this section of my card: [[Computation#Logic gates|Logic gates]]. Part of [[Computation - Overview]].

A gate takes 0s and 1s and gives back a 0 or 1. In hardware these are low and high voltages, and each gate is a few transistors.

- **AND:** 1 only if both are 1. A car that starts only with key *and* brake.
- **OR:** 1 if at least one is 1. Any open door turns on the light.
- **NOT:** flips its input.
- **NAND:** AND, then NOT. The small circle on a symbol means "flip".

**Why NAND earns its place on the card.** Every other gate can be built from it, so a whole computer could be made from this one part:

| To get | Build |
|---|---|
| NOT A | A NAND A |
| A AND B | (A NAND B), then NAND the result with itself |
| A OR B | (A NAND A) NAND (B NAND B) |

**How gates do arithmetic.** Add two bits: 1 + 1 = 10 in binary. The right digit is 1 when exactly one input is 1 (called XOR). The left digit, the carry, is A AND B. Chain these and you can add any numbers.

**Memory** comes from feeding a gate's output back into itself, so it holds its value.
