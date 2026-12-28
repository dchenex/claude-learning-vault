---
tags: [reference-card, explained, physics, math]
updated: 2026-12-28
summary: How mass, energy, speed and gravity change time and space
written_by: ai
---
# Physics and Math - Relativity

Explains part of my [[Physics and Math]] card (card 1, front).

## Relativity

**Mass is a form of energy, moving clocks run slow, and gravity is curved spacetime** (space and time treated as one thing).

### Energy and momentum

$$E^2 = p^2c^2 + m^2c^4$$

$E$ is energy, $p$ momentum, $m$ mass and $c$ the speed of light.

- **At rest** ($p = 0$) this is $E = mc^2$. One gram holds $0.001\times(3\times10^8)^2 = 9\times10^{13}$ J, like a 21 kiloton bomb.
- **For light** ($m = 0$) it is $E = pc$. So light has momentum and pushes on things.

### Time dilation and length contraction

$$\Delta t = \gamma\,\Delta t_0 \qquad L = \frac{L_0}{\gamma} \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}$$

$\Delta t_0$ and $L_0$ are the time and length measured by someone moving with the object. $\Delta t$ and $L$ are what you measure as it passes at speed $v$. $\gamma$ is never below 1, so you measure more time, and a shorter length along the motion.

*Example:* a ship passes at $0.6c$, so $\gamma = 1/\sqrt{1 - 0.36} = 1.25$. One hour on its clock is 1.25 on yours, and its 10 m length measures $10/1.25 = 8$ m to you.

**Why time slows:** everyone measures the same speed of light. Picture a clock on the ship that ticks as light bounces up and down between two mirrors. You see the light take a slanted, longer path, so each tick takes longer. The crew sees your clock run slow in the same way, because to them you are the one moving. [[Philosophy - Thought Experiments]] (Twins) shows who ends up older.

**Why length shrinks:** both sides agree on the speed. The crew's clock counts less time for a trip, so they must measure a shorter distance.

### Einstein field equations

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}$$

**Matter and energy (right) curve spacetime (left), and objects follow the curves.**

| Symbol | Meaning |
|---|---|
| $G_{\mu\nu}$ | Curvature of spacetime |
| $g_{\mu\nu}$ | The metric: turns coordinates into real distances and times, as a map's scale does |
| $T_{\mu\nu}$ | Stress–energy tensor: the energy, momentum and pressure at each point |
| $\Lambda$ | Cosmological constant: speeds up the expansion of the universe, the simplest form of [[Astronomy - Distances and Expansion#The expanding universe\|dark energy]] |
| $8\pi G/c^4$ | About $2\times10^{-43}$ in SI units, so only a huge mass bends spacetime noticeably. $G$ is the gravitational constant. |
| $\mu,\ \nu$ | Each stands for time or one of the three directions of space, so each symbol with $\mu\nu$ is a 4 by 4 table (a tensor) |

**Clocks run slower nearer a large mass.** GPS satellites are higher up, so their clocks gain 45 microseconds a day on ours, and lose 7 because they move fast. The net 38 must be corrected: light covers 11 km in that time.

## Test yourself

A ship passes you at $0.8c$ while its clock ticks off 3 hours. Its crew says it is 100 m long. What do you measure?

**Answer:** $\gamma = 1/\sqrt{1 - 0.64} = 1.67$, so 5 hours and 60 m.

## Sources

- [Time dilation](https://openstax.org/books/university-physics-volume-3/pages/5-3-time-dilation), OpenStax University Physics
- [GPS and relativity](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps), Ohio State University
