---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: The five parts of a QR code, how it repairs damage, and what the 30% means
written_by: ai
---
# Computation - QR Codes

Explains part of my [[Computation]] card (card 4, back).

## QR code anatomy

A grid of dots, dark for 1 and light for 0, holding a message plus repair data.

| Part | Where | What it does |
|---|---|---|
| Finder | Big squares in three corners | Shows where the code is. The corner without one shows which way is up. |
| Timing | Dashed lines between the finders | Alternate dark and light, so the scanner can count rows and columns |
| Format | Strips next to the finders | Gives the repair level and the mask |
| Data | The rest | Holds the message and repair data |
| Alignment | Small square near the fourth corner | Corrects for tilt and curved surfaces |

**The mask** flips some data dots, to avoid blank areas and fake finders. The scanner flips them back.

**How repair works.** To send 3 and 5, use them as heights at $x = 1$ and $x = 2$. That fixes a line through $(1, 3)$ and $(2, 5)$. Also send two more points on it, $(3, 7)$ and $(4, 9)$. If $(3, 7)$ arrives as $(3, 2)$, the other three still line up, so you know which point is wrong and what it should be.

Each error takes two extra points. With one extra, you would see that something is wrong, but not which point. QR codes send longer messages, so they use a curve that needs more points than a line. This is the Reed-Solomon method.

**The 30%.** Dots are read in blocks of 8. The repair level sets roughly what share of all blocks can be wrong and still be fixed:

| Level | L (low) | M (medium) | Q (quartile) | H (high) |
|---|---|---|---|---|
| Repairable blocks | 7% | 15% | 25% | 30% |

Higher levels leave less room for the message. Finders have no backup, so covering one can stop the scan.

**Your card's code** says "DC CARD 4" at level H. It holds 44 blocks: 16 for the message (padded to fill them) and 28 for repair. At two per error, 28 can fix 14 wrong blocks, just over 30% of 44.

## Test yourself

These points should lie on one line: $(1, 4)$, $(2, 6)$, $(3, 9)$, $(4, 10)$. Which is wrong, and what should it be?

*Answer:* $(3, 9)$ should be $(3, 8)$. The others lie on a line that rises 2 each step.

## Sources

- [QR code standard](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.18004.2006.pdf)
