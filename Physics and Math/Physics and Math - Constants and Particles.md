---
tags: [reference-card, explained, physics, math]
updated: 2026-12-27
summary: What the constants mean and what matter is made of
written_by: ai
---
# Physics and Math - Constants and Particles

Explains my [[Physics and Math]] card (card 1, front). See also [[Physics and Math - Equations and Unit Circle]].

## Planck

Light comes in packets. $h$ sets their size, for frequency $f$:

$$E = hf \qquad \hbar = \frac{h}{2\pi}$$

$h$ is tiny, which is why light looks continuous. $\hbar$ is the same constant for angles in radians.

The other units are the only length, time and mass you can build from $\hbar$, $c$ and $G$:

$$l_P = \sqrt{\frac{\hbar G}{c^3}} \qquad t_P = \frac{l_P}{c} \qquad m_P = \sqrt{\frac{\hbar c}{G}}$$

- **Length and time:** the scale where quantum mechanics and gravity both matter, and current theories stop working. Not a proven smallest length.
- **Mass:** 22 micrograms, a visible speck, but enormous for one particle.
- **Reduced mass $\bar m_P$:** $m_P/\sqrt{8\pi}$, which removes the $8\pi$ from Einstein's equation.

## Universal

| Constant | What it tells you |
|---|---|
| $c$ | The top speed for anything, including cause and effect |
| $G$ | How strongly mass attracts mass. It is tiny, so only huge masses matter. |
| $k$ | Energy per particle at a given temperature: $E \approx kT$ |
| $\sigma$ | Power radiated by a hot surface: $\sigma T^4$ for each square meter |
| $R$ | $k$ for a mole instead of a particle: $R = N_A k$ |
| $\varepsilon_0$ | Links charge to the electric field it makes in empty space |
| $\mu_0$ | Links current to the magnetic field it makes in empty space |
| $Z_0$ | $\mu_0 c$, the "resistance" empty space offers a radio wave. Antennas match circuits to it. |
| $\alpha$ | Strength of the electromagnetic force, about 1/137. It has no units, and nobody knows why it has this value. |

**The surprise:** two constants from electricity experiments give the speed of light.

$$c = \frac{1}{\sqrt{\mu_0\varepsilon_0}}$$

That is how Maxwell realized light is an electromagnetic wave.

## Atomic

**Electron volt:** the energy an electron gains crossing 1 volt. This is why 1 eV in joules has the same digits as the charge $e$. Chemistry runs on a few eV, nuclear reactions on millions.

**eV as a mass:** divide the energy by $c^2$.

$$m = \frac{E}{c^2}$$

Physicists drop the $c^2$, so the card gives masses in GeV (billions of eV).

**Proton and neutron:** the neutron is 0.0013 GeV heavier. That spare energy lets a lone neutron decay into a proton, in about 15 minutes on average.

**Avogadro's number** converts atoms to grams. Carbon-12 has atomic mass 12, so $6.02\times10^{23}$ atoms weigh 12 g.

## Standard Model masses (GeV)

Matter is made of quarks and leptons. Bosons (the circles) carry the forces between them.

- **Columns share a charge:** up-type quarks $+\frac23$, down-type $-\frac13$, charged leptons $-1$.
- **Rows are heavier copies.** Only the top row makes atoms. The rest decay quickly.

A proton is two ups and a down:

$$\tfrac23 + \tfrac23 - \tfrac13 = +1$$

| Boson | Job |
|---|---|
| $\gamma$, photon | Electromagnetism |
| $g$, gluon | Strong force, holds quarks together |
| W, Z | Weak force, causes beta decay |
| H, Higgs | Evidence of the field that gives W, Z, quarks and charged leptons their mass |

**Your mass is mostly not quarks.** The three in a proton add up to 0.009 GeV, but a proton is 0.938. The other 99% is the energy of quarks and gluons moving and binding.

**Gauge symmetry** is the rule behind the forces: certain changes to the fields must make no visible difference, and that only works if the force carriers exist.

$$SU(3)_C \times SU(2)_L \times U(1)_Y$$

The three terms name the sets of allowed changes. $SU(3)$ gives the strong force and acts on color (C), its version of charge. $SU(2)\times U(1)$ together give the weak and electromagnetic forces. $SU(2)$ acts only on left-handed particles (L), and $U(1)$ on hypercharge (Y), a mix of electric and weak charge. Gravity is not part of the model, and the card leaves out neutrinos.

## Test yourself

1. Show from quark charges that a neutron (one up, two downs) is neutral.
2. A surface gets 3 times hotter, in kelvin. How much more power does it radiate?

## Answers

1. $\frac23 - \frac13 - \frac13 = 0$
2. $3^4 = 81$ times
