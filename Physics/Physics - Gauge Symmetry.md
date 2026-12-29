---
tags: [explained, physics]
updated: 2026-12-29
summary: Why SU(3), SU(2) and U(1) each lead to a force, what the Higgs field and hypercharge do to them, and the math behind it
written_by: ai
---
# Physics - Gauge Symmetry

Explains the $SU(3)_C \times SU(2)_L \times U(1)_Y$ line in [[Physics - Standard Model]], which has the particles, their masses and what each force does.

## What it is

**A gauge symmetry is the freedom to pick your own zero at every point in space. Keeping track of everyone's zeros takes a field, and that field is a force.**

**Think of heights on a map.** Only differences matter, so every town could measure from its own zero. To compare two towns, you need a rule that converts one town's heights to the other's.

**Particles carry dials.** A dial is an inner setting of the particle's wave, not a direction in space. Its zero can be chosen differently at every point, so a moving particle needs a conversion rule too. That rule is a field that fills space, and its ripples are the force's carriers.

**How can bookkeeping push on anything?** Convert from town to town around a loop. With heights, you always return to the number you started with. With a force field, you can come back with a different one, like a survey that doesn't close. No choice of zeros removes that mismatch, so it is real, and it is the force.

## SU(3): the strong force

- **The dial:** a quark's color, a mix of red, green and blue.
- **The free choice:** which mix counts as red, which as green and which as blue.
- **The conversion:** 8 fields, the gluons. One can turn a red quark green, so it must carry color itself. That is why gluons pull on each other.

## SU(2): the weak force

- **The dial:** a pair of partners, such as neutrino and electron, or up and down quark.
- **The free choice:** which mix counts as the upper partner and which as the lower.
- **The conversion:** 3 fields. $W^1$ and $W^2$ swap the partners. $W^3$ acts on each without swapping them.

**Only [[Physics - Standard Model#Left and right|left-handed]] particles have this dial.**

## U(1): the simplest dial

- **The dial:** one hand on a clock face, the phase.
- **The free choice:** where 12 o'clock is.
- **The conversion:** 1 field, called $B$. (It is not the magnetic field.)

**How strongly a particle responds to $B$ is its hypercharge, $Y$,** a fixed number for each kind of particle.

**Electromagnetism has the same kind of dial, with electric charge in place of hypercharge.** Carry a charge $q$ around a loop, and its hand comes back turned if a magnetic field passes through:

$$\Delta\theta = \frac{q\Phi}{\hbar}$$

$\Delta\theta$ is in radians, $\hbar$ is the reduced [[Physics - Constants#Planck|Planck constant]], and $\Phi$, the magnetic flux, is the strength of the field straight through the loop times its area.

*Example:* Earth's field, $4\times10^{-5}$ T, through 1 square micrometer ($10^{-12}$ m²) turns an electron's hand by $\frac{1.6\times10^{-19}\times4\times10^{-17}}{1.05\times10^{-34}} = 0.06$ radians, about 3.5° (ignoring the sign of its charge).

## The Higgs field and hypercharge

**The Higgs field is not a conversion rule. It is a separate field, switched on even in empty space, that hides part of the symmetry.** It has weak charge and hypercharge but no color, so it affects the last four fields and leaves gluons alone:

| Before | After |
|---|---|
| $W^1$, $W^2$ | W⁺ and W⁻, heavy |
| $W^3$, $B$ | Z, heavy, and the photon, massless: two different mixes |

**Electric charge is what the photon responds to, so it is a mix too:**

$$Q = T_3 + Y$$

Some books use a $Y$ twice as big and write $Q = T_3 + Y/2$.

$T_3$ is the weak charge (weak isospin): $+\frac12$ for the upper partner, $-\frac12$ for the lower, and 0 for right-handed particles.

| Particle | $T_3$ | $Y$ | $Q$ |
|---|---|---|---|
| Neutrino, left-handed | $+\frac12$ | $-\frac12$ | 0 |
| Electron, left-handed | $-\frac12$ | $-\frac12$ | $-1$ |
| Electron, right-handed | 0 | $-1$ | $-1$ |
| Up quark, left-handed | $+\frac12$ | $+\frac16$ | $+\frac23$ |
| Down quark, left-handed | $-\frac12$ | $+\frac16$ | $-\frac13$ |

**Why the photon stays massless:** the switched-on part of the Higgs field has $T_3 = -\frac12$ and $Y = +\frac12$, so its electric charge is 0 and the photon doesn't feel it. The W and Z do.

**How quarks and electrons get mass:** mass ties a particle's left- and right-handed versions together. Their charges differ, so a plain mass would break the symmetry, and the Higgs field makes up the difference. Each quark's or charged lepton's mass is 174 GeV, set by how strongly the field is switched on, times its own measured number, $y$: about 1 for the top quark, $3\times10^{-6}$ for the electron. (This $y$ is not hypercharge.)

## The math, in four steps

This is the textbook route to electromagnetism. It uses [[Physics - Natural Units|natural units]], where $\hbar = c = 1$.

**1. Take an electron with no forces on it.** Its Lagrangian, the formula its equation of motion follows from, is

$$\mathcal{L} = \bar\psi\,(i\gamma^\mu\partial_\mu - m)\,\psi$$

$\psi$ is the electron's field and $\bar\psi$ its partner. $\partial_\mu$ is the rate of change in time and the three directions, added up with the fixed matrices $\gamma^\mu$. $m$ is the mass.

**2. Turn the phase by the same angle everywhere:** $\psi \to e^{i\theta}\psi$ ([[Math - Unit Circle and Euler's Identity#Euler's identity|why]]). $\bar\psi$ turns the opposite way, so nothing changes.

**3. Let the angle vary from place to place.** Now $\partial_\mu$ acts on $\theta$ too, which leaves an extra piece, $-(\partial_\mu\theta)\,\bar\psi\gamma^\mu\psi$.

**4. Add a field that absorbs it.** $A_\mu$ is the conversion rule:

$$\partial_\mu \to \partial_\mu + iqA_\mu \qquad A_\mu \to A_\mu - \tfrac{1}{q}\,\partial_\mu\theta$$

The extra piece cancels, and a new one appears: $-q\,\bar\psi\gamma^\mu\psi A_\mu$, an electron interacting with light. All we asked for was the symmetry. The simplest energy term for $A_\mu$ then gives [[Physics - Maxwell's Equations|Maxwell's equations]]. A mass term would break the symmetry, so the photon has none.

**For $SU(2)$ and $SU(3)$,** the steps are the same, but the changes mix a list of $n$ fields. There are $n^2$ independent ways to do that. One just turns every phase together, which is $U(1)$'s job, so $n^2 - 1$ are left: 3 and 8 carriers.

**One bigger symmetry?** The simplest that holds all three, $SU(5)$, predicted that protons decay within about $10^{31}$ years. They last over $10^{34}$, so that version is ruled out.

## Sources

- [The Standard Model](https://davidtong.org/pdfs/teaching/standard-model/standardmodel.pdf), David Tong, Cambridge lecture notes
- [Electroweak model](https://pdg.lbl.gov/2019/mobile/reviews/pdf/rpp2019-rev-standard-model-m.pdf), Particle Data Group, 2019
- [Grand unified theories](https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-guts.pdf), Particle Data Group, 2026
- [Proton decay predictions](https://ar5iv.labs.arxiv.org/html/2306.02401), Ohlsson
