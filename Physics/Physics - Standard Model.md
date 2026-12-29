---
tags: [reference-card, explained, physics]
updated: 2026-12-29
summary: The particles that make up matter and carry forces, their masses, the symmetry behind them, what follows from it, and what it leaves open
written_by: ai
---
# Physics - Standard Model

Explains part of my [[Physics and Math]] card (card 1, front).

## Standard Model masses (GeV)

**Boxes on the card are matter. Circles are bosons: four carry forces, and the fifth, the Higgs, is tied to mass.** One GeV is about the mass of a proton (see [[Physics - Constants#Atomic]]).

### Matter

| Up-type quarks, charge $+\frac23$ | Down-type quarks, charge $-\frac13$ | Charged leptons, charge $-1$ |
|---|---|---|
| u, up: 0.00216 | d, down: 0.00470 | e, electron: 0.000511 |
| c, charm: 1.27 | s, strange: 0.0929 | μ, muon: 0.106 |
| t, top: 173 | b, bottom: 4.19 | τ, tau: 1.78 |

- **Quarks** feel the strong force, **leptons** don't.
- **Each row is a heavier copy of the one above.** Only the top row makes atoms. The rest decay quickly.
- **Not on the card:** neutrinos, leptons with no charge and almost no mass.

**A proton** is two ups and a down, so its charge is $\frac23 + \frac23 - \frac13 = +1$. Those quarks are only 0.009 of its 0.938 GeV. The other 99% is the energy of quarks and gluons moving and binding.

### Bosons

| Boson | Mass | Job |
|---|---|---|
| γ, photon | 0 | Carries electromagnetism |
| g, gluon | 0 | Carries the strong force, which holds quarks together |
| W | 80.4 | Carries the weak force and changes a particle's type. In [[Chemistry - Nuclide Chart and Decay#Decay moves\|beta decay]] a down quark becomes an up, turning a neutron into a proton. The W carries off charge $-1$ and becomes an electron and an antineutrino. |
| Z | 91.2 | Carries the weak force without changing the type |
| H, Higgs | 125 | Evidence of the field that gives W, Z, quarks and charged leptons their mass |

**A carrier's mass limits its force's reach.** A heavy carrier takes a lot of energy to make, so its effect fades quickly. The weak force reaches far less than a proton's width, while the massless photon carries electromagnetism any distance. Gluons are massless too, but pull on each other, which locks them inside particles like the proton.

### Gauge symmetry

$$SU(3)_C \times SU(2)_L \times U(1)_Y$$

**This lists the changes you can make to the fields without any visible difference.** The forces follow from it.

| Part      | What it changes                                                                     | Force                                            |     |
| --------- | ----------------------------------------------------------------------------------- | ------------------------------------------------ | --- |
| $SU(3)_C$ | Mixes the three colors (C), the strong force's version of charge                    | Strong                                           |     |
| $SU(2)_L$ | Mixes pairs, such as up and down. Only for left-handed particles (L).               | Weak and electromagnetic, together with $U(1)_Y$ |     |
| $U(1)_Y$  | Turns the phase, by an amount set by hypercharge (Y), a relative of electric charge | Same two, together with $SU(2)_L$                |     |

[[Physics - Gauge Symmetry]] explains how each part leads to a force, and how the Higgs field gives mass.

### Left and right

Point your right thumb along a particle's motion. If your fingers curl the way it spins, it is right-handed. If not, it is left-handed. (That is exact for massless particles, and close for fast ones.)

**The W acts only on left-handed particles** and right-handed antiparticles. The Z acts on both, with different strengths. So the weak force would behave differently in a mirror. The other forces would not, and nobody knows why.

### The whole model in one line

$$\mathcal{L} = -\tfrac14F_{\mu\nu}F^{\mu\nu} + i\bar\psi\gamma^\mu D_\mu\psi + \left(\bar\psi_i\,y_{ij}\,\psi_j\,\phi + \text{h.c.}\right) + |D_\mu\phi|^2 - V(\phi)$$

| Term | What it holds |
|---|---|
| $-\frac14F_{\mu\nu}F^{\mu\nu}$ | The energy of the force fields. $F$ is a field's strength, and there is one such term for each part of the symmetry. |
| $i\bar\psi\gamma^\mu D_\mu\psi$ | Matter, $\psi$, moving and feeling the forces. $D_\mu$ is a rate of change with the force fields built in. |
| $\bar\psi_i\,y_{ij}\,\psi_j\,\phi$ + h.c. | Matter getting mass from the Higgs field, $\phi$. The numbers $y_{ij}$ set how much, and $i$ and $j$ run over the three rows. h.c. (Hermitian conjugate) is a matching term that keeps the total a real number. |
| $\lvert D_\mu\phi\rvert^2 - V(\phi)$ | The Higgs field moving and giving W and Z their mass, minus its stored energy, $V$ |

$\mathcal{L}$ is the Lagrangian, the formula the equations of motion follow from. [[Physics - Gauge Symmetry#The math, in four steps]] builds the first two terms for electromagnetism. This is shorthand: written out in full, it fills about a page. It leaves out one term whose measured size is about zero (the last of the 19 numbers below).

### What follows

- **Atoms are exactly neutral.** The math only works if the charges in each row above, with its neutrino, add up to zero, counting quarks once per color: $3(\frac23 - \frac13) + 0 - 1 = 0$. Up- and down-type charges also always differ by 1, the charge the W carries. Together, these make a proton exactly opposite to an electron. The neutrino's charge is 0, which makes the neutron's 0 too.
- **Atoms need the Higgs field.** The lighter the electron, the larger the atom. With no mass, it would not be held at all.
- **The electron never decays.** Charge has to be conserved, and nothing lighter has any.
- **There had to be a Higgs boson.** The field has four parts. Three become part of the W⁺, W⁻ and Z. The fourth is the boson, predicted in 1964 and found in 2012.

### What it leaves open

- **Gravity, dark matter and dark energy** are not part of the model.
- **19 numbers have to be measured:** the 9 matter masses above, 4 for how the W mixes the rows of quarks, 3 force strengths, 2 for the Higgs, and 1 for how differently the strong force treats matter and antimatter. Nobody knows why that last one is zero, or very close.
- **Neutrino mass:** the original model gives them none, but they have some.
- **More matter than antimatter:** the model's difference between the two is far too small to explain it.
- **The Higgs boson's mass** is $10^{17}$ times below the [[Physics - Constants#Planck|Planck mass]] ($1.2\times10^{19}$ GeV). Quantum effects should pull it up if there is new physics at high energy.

## Sources

- [Particle summary tables](https://pdg.lbl.gov/2026/tables/contents_tables.html), Particle Data Group, 2026
- [The Standard Model](https://davidtong.org/pdfs/teaching/standard-model/standardmodel.pdf), David Tong, Cambridge lecture notes
- [Standard Model](https://en.wikipedia.org/wiki/Standard_Model), Wikipedia (the 19 numbers and open problems)
