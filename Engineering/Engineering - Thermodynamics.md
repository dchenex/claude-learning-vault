---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-28
summary: The three laws of thermodynamics, why heat flows from hot to cold, and the best efficiency an engine can have
written_by: ai
---
# Engineering - Thermodynamics

Explains part of my [[Engineering]] card (card 1, back).

You can't make or destroy energy, turn all of an engine's heat into work, or reach absolute zero.

## Laws of thermodynamics

### 1st: energy is never made or lost

$$dU = \delta Q - \delta W$$

A system's internal energy $U$ rises with heat added, $Q$, and falls with work it does, $W$. $d$ is a small change in something the system has, $\delta$ a small amount passing in or out. Heat a gas with 100 J while it does 30 J of work on a piston, and $U$ rises 70 J.

### 2nd: entropy never falls in an isolated system

$$\Delta S \ge 0$$

Isolated means no heat, work or matter goes in or out. $\Delta S = 0$ is the ideal, lossless case.

**What entropy is:** $S = k\ln\Omega$. $\Omega$ is how many microscopic arrangements look the same from outside, and $k = 1.38 \times 10^{-23}$ J/K is Boltzmann's constant. Spread-out energy has vastly more arrangements, so things drift that way by sheer odds.

**Why heat flows from hot to cold:** heat $Q$ moving at temperature $T$ (in kelvin) carries entropy $Q/T$. The same heat matters more to something cold: with little energy to begin with, its number of arrangements grows by a larger factor. When 100 J goes from 400 K to 300 K, the hot side loses $100/400 = 0.25$ J/K and the cold side gains $100/300 = 0.33$ J/K. The total rises, so it happens. The reverse would lower it.

**Why no engine can use all its heat:** 800 J from a source at 800 K brings 1 J/K of entropy, which can't vanish. Dumping it at 300 K takes 300 J of heat, so at most 500 J, or 62.5%, becomes work. In general, the best possible share is

$$\eta_\text{max} = 1 - \frac{T_\text{cold}}{T_\text{hot}}$$

### 3rd: entropy goes to zero at absolute zero

$$S \to 0 \text{ as } T \to 0$$

A perfect crystal at absolute zero (−273 °C) has only one arrangement, and $\ln 1 = 0$. You can approach that temperature but never reach it: each cooling step removes less than the last.

[[Statistics - Entropy]] links entropy to information.

## Test yourself

1. A freezer lowers the entropy of the food inside. Does that break the 2nd law?
2. Can an engine between 600 K and 300 K be 60% efficient?

**Answers**

1. No. The food isn't isolated. The heat released into the kitchen raises the entropy there by more.
2. No. The limit is $1 - 300/600 = 50\%$.

## Sources

- [The four laws of thermodynamics](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_\(Physical_and_Theoretical_Chemistry\)/Thermodynamics/The_Four_Laws_of_Thermodynamics), LibreTexts
- [Classical thermodynamics](https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S4.html), David Tong, Cambridge
