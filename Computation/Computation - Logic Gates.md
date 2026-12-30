---
tags: [explained, computing, logic]
updated: 2026-12-30
summary: What the seven logic gates do, how transistors make them, how gates add numbers, and De Morgan's law
written_by: ai
---
# Computation - Logic Gates

## Logic gates

A gate takes in 0s and 1s (low and high voltages in a chip) and gives out a single 0 or 1.

![[logic-gates.png|800]]

| Gate | Output is 1 when | Formula | Shape |
|---|---|---|---|
| AND | Both are 1 | $A \land B$ | Flat back, round front |
| OR | At least one is 1 | $A \lor B$ | Curved back, pointed front |
| XOR (exclusive or) | The inputs differ | $A \oplus B$ | OR with a second curve at the back |
| NOT | The input is 0 | $\neg A$ | Triangle with a small circle |
| NAND | Not both are 1 | $\neg(A \land B)$ | AND with a small circle |
| NOR | Both are 0 | $\neg(A \lor B)$ | OR with a small circle |
| XNOR | The inputs match | $\neg(A \oplus B)$ | XOR with a small circle |

The small circle means "flip the output", so NAND, NOR and XNOR are always the opposite of AND, OR and XOR.

**Why NAND matters:** every other gate can be built from it, so one type is enough for a whole chip. Feed $A$ into both inputs for NOT. Put that NOT after a NAND for AND, or on each input for OR. NOR can also do this.

## How transistors make a gate

A transistor is a switch turned on or off by a voltage, its input. Two in a row act like AND: current gets through only if both are on. Two side by side act like OR: either will do.

Chips pair two opposite kinds, a design called CMOS. One is on when its input is 1, the other when its input is 0 (drawn with a small circle):

![[logic-gate-transistors.png|700]]

- **NOT:** when $A$ is 1, only the bottom switch is on, so the output is connected to ground and reads 0. When $A$ is 0, only the top one is on, so the output is connected to power and reads 1.
- **NAND:** the bottom two are in a row, so the output reaches ground only when both inputs are 1. The top two are side by side, so if either input is 0, the output is connected to power.

**Why use both kinds:** once the inputs settle, power is never connected to ground, so the gate uses almost no power until an input changes.

**Why NAND and not AND:** a 1 at an input turns on the switches to ground, which pull the output to 0, so a single stage always flips. AND is therefore a NAND followed by a NOT: 6 transistors instead of 4.

## How gates add

In binary, $1 + 1 = 10$: one two and no ones. To add $A$ and $B$:

- Left digit (the carry): $A \land B$
- Right digit: $A \oplus B$, which can be built as $(A \lor B) \land \neg(A \land B)$: at least one, but not both

## De Morgan's law

$$\neg(A \land B) = \neg A \lor \neg B$$

"Not both" means "at least one isn't". Likewise, "not either" means "neither":

$$\neg(A \lor B) = \neg A \land \neg B$$

**To remember both:** when a NOT moves inside the brackets, flip each part and swap AND with OR.

## Sources

- [NAND logic](https://en.wikipedia.org/wiki/NAND_logic) and [logic gate](https://en.wikipedia.org/wiki/Logic_gate), Wikipedia
- [Logic gates in CMOS](https://engineering.purdue.edu/%7Evlsi/EE456/6-logic-style1.pdf), Purdue University
