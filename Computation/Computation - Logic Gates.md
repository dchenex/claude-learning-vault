---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-28
summary: What AND, OR, NAND and NOT do, how gates add numbers, and De Morgan's law
written_by: ai
---
# Computation - Logic Gates

Explains part of my [[Computation]] card (card 4, back).

## Logic gates

A gate takes in 0s and 1s (low and high voltages in a chip) and gives out a single 0 or 1.

| Gate | Output is 1 when | Formula | Shape on the card |
|---|---|---|---|
| AND | Both are 1 | $A \land B$ | Flat back, round front |
| OR | At least one is 1 | $A \lor B$ | Curved back, pointed front |
| NAND | Not both are 1 | $\neg(A \land B)$ | AND with a small circle |
| NOT | The input is 0 | $\neg A$ | Triangle with a small circle |

The small circle means "flip the output".

**Why NAND matters:** every other gate can be built from it, so one type is enough for a whole chip. Feed $A$ into both inputs for NOT. Put that NOT after a NAND for AND, or on each input for OR.

**How gates add.** In binary, $1 + 1 = 10$: one two and no ones. To add $A$ and $B$:

- Left digit (the carry): $A \land B$
- Right digit: $(A \lor B) \land \neg(A \land B)$, at least one but not both. This is called XOR.

## De Morgan's law

$$\neg(A \land B) = \neg A \lor \neg B$$

"Not both" means "at least one isn't". Likewise, "not either" means "neither":

$$\neg(A \lor B) = \neg A \land \neg B$$

**To remember both:** when a NOT moves inside the brackets, flip each part and swap AND with OR.

## Test yourself

1. Add $A = 1$ and $B = 1$ with the two adding formulas.
2. Rewrite "not (raining or cold)" without brackets.

*Answers:*

1. Carry $1 \land 1 = 1$. Right digit $1 \land \neg 1 = 0$. Together 10, which is two.
2. Not raining and not cold.

## Sources

- [NAND logic](https://en.wikipedia.org/wiki/NAND_logic), Wikipedia
