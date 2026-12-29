---
tags: [explained, physics]
updated: 2026-12-29
summary: What it means to set c and ħ to 1, how mass, energy, length and time turn into each other, and how to convert back
written_by: ai
---
# Physics - Natural Units

Used in [[Physics - Gauge Symmetry#The math, in four steps]] and in the masses on my [[Physics and Math]] card. The values of the constants are in [[Physics - Constants]].

**Natural units are chosen so that the speed of light $c$ and the reduced Planck constant $\hbar$ both equal 1.** Both then drop out of the equations, and one unit, usually the GeV, measures almost everything.

## Why you can set a constant to 1

**The size of $c$ depends on your units.** It is about 300,000,000 in meters per second, but exactly 1 in light-seconds per second. Nature didn't change, only the ruler.

**Setting $c = 1$** measures length and time in the same unit, and makes $E = mc^2$ into $E = m$. So a proton's mass can be given as 0.938 GeV, an energy.

**Setting $\hbar = 1$** as well ties energy to time and length. $E = \hbar\omega$ becomes $E = \omega$: a wave's energy is its frequency, in radians per second. Frequency is 1 over time, so time is measured in 1/GeV, and with $c = 1$ so is length. Higher energy means a shorter time and a shorter length.

## What one GeV stands for

| Quantity | In natural units | 1 unit in SI | Put back |
|---|---|---|---|
| Energy | GeV | $1.60\times10^{-10}$ J | |
| Mass | GeV | $1.78\times10^{-27}$ kg | $1/c^2$ |
| Momentum | GeV | $5.34\times10^{-19}$ kg m/s | $1/c$ |
| Length | 1/GeV | $1.97\times10^{-16}$ m | $\hbar c$ |
| Time | 1/GeV | $6.58\times10^{-25}$ s | $\hbar$ |

**To convert back,** multiply by the last column, which restores the units. The one to remember is $\hbar c = 0.197$ GeV fm. A femtometer (fm) is $10^{-15}$ m, about the size of a proton.

*Example:* how far does the [[Physics - Standard Model#Bosons|weak force]] reach? In natural units it is 1 over the W's mass, $1/80.4$ GeV. Multiply by $\hbar c$:

$$\frac{0.197\ \text{GeV fm}}{80.4\ \text{GeV}} = 0.00245\ \text{fm} = 2.5\times10^{-18}\ \text{m}$$

## Planck units go one step further

**Set the gravitational constant $G$ to 1 too, and no choice of unit is left.** Length, time and mass are then counted in [[Physics - Constants#Planck|Planck lengths, times and masses]]. That suits quantum gravity, and little else: a person is about $10^{35}$ Planck lengths tall.

Particle physics leaves $G$ out, because gravity between particles is far too weak to matter.

## What you lose

**Units catch fewer mistakes.** In SI, adding a mass to an energy is clearly wrong. With $c = 1$, it looks fine. Adding a mass to a length still looks wrong, because one is in GeV and the other in 1/GeV. And someone has to put the $c$'s and $\hbar$'s back before the answer can be compared with a ruler or a clock.

## Sources

- [Natural units](https://en.wikipedia.org/wiki/Natural_units), Wikipedia
- [Fundamental physical constants](https://www.physics.nist.gov/cuu/pdf/wall_2022.pdf), NIST (2022 values)
