---
tags: [reference-card, explained, philosophy]
updated: 2026-12-27
summary: Why the silence of the galaxy is a puzzle, and how the Drake equation estimates the number of civilizations we could detect
written_by: ai
---
# Philosophy - Fermi Paradox and Drake Equation

Explains part of my [[Philosophy]] card (card 3, back).

Others have had plenty of time to reach us, yet we see nobody. The Drake equation estimates how many there are, mostly from guesses.

## Fermi paradox and the Drake equation

### The paradox

Ships at 1% of light speed could cross the galaxy, 100,000 light years, in 10 million years. The galaxy is over 10 billion years old, a thousand times longer. So where is everybody?

Perhaps life or intelligence is rare, civilizations don't last, travel is too hard, or we haven't looked well enough.

### The equation

$$N = R_* \times f_p \times n_e \times f_l \times f_i \times f_c \times L$$

$N$ is the number of civilizations in our galaxy that we could detect now. Each $f$ is a fraction, from 0 to 1.

| Symbol | On the card | Meaning | Value |
|---|---|---|---|
| $R_*$ | stars | New stars per year | About 1 to 3 |
| $f_p$ | planets | Fraction with planets | Near 1 |
| $n_e$ | livable | Average number of livable planets per star with planets | Roughly 0.1 to 1 |
| $f_l$ | life | Fraction of those where life starts | Unknown |
| $f_i$ | minds | Fraction of those that get intelligence | Unknown |
| $f_c$ | radio | Fraction of those that send signals | Unknown |
| $L$ | years | Years they keep sending | Unknown |

Everything before $L$ gives how many start sending each year. Multiply by how long each lasts to get how many are sending at once.

*Example:* 2 new stars a year, all with planets, 0.2 livable planets each, 1 in 10 for each unknown fraction, and signals lasting 10,000 years:

$$N = \underbrace{2 \times 1 \times 0.2 \times 0.1^3}_{0.0004\text{ a year}} \times 10{,}000 = 4$$

Make each unknown fraction 1 in 1,000 instead, and $N = 0.000004$. That is about a 4 in a million chance of even one, so we would almost certainly be alone. Nobody can rule out either guess. [[Statistics - Error Propagation]] shows how uncertainties multiply like this.

## Test yourself

With the first example's numbers, how long must signals last for $N$ to be 1?

**Answer:** $1/0.0004 = 2{,}500$ years

## Sources

[New stars per year](https://en.wikipedia.org/wiki/Drake_equation), [livable planets](https://science.nasa.gov/universe/exoplanets/about-half-of-sun-like-stars-could-host-rocky-potentially-habitable-planets/)
