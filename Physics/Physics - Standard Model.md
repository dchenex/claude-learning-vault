---
tags: [reference-card, explained, physics]
updated: 2026-12-29
summary: The particles that make up matter and carry forces, how to read Feynman diagrams, the symmetry behind the forces, and what the model leaves open
written_by: ai
---
# Physics - Standard Model

Explains part of my [[Physics and Math]] card (card 1, front).

**Matter is 12 particles. Forces act by swapping bosons between them, and the Higgs field gives most particles their mass.**

## Standard Model masses (GeV)

![[sm-particles.png|800]]

On the card, boxes are matter, circles are bosons, and neutrinos (ν) are left out. [[Physics - Constants#Atomic|GeV]] is energy used as mass.

### Matter

Each generation is a heavier copy of the last. Only the first makes atoms.

**A proton is two ups and a down.** Their masses are only 1% of its 0.938 GeV. The rest is the energy of quarks and gluons moving and binding.

### Bosons

**A heavy carrier can't reach far,** which is why the weak force is so short-range. Gluons have no mass, but they pull on each other, and that locks them inside particles like the proton.

The Higgs boson is a ripple in the Higgs field.

**The W at work:** in [[Chemistry - Nuclide Chart and Decay#Decay moves|beta decay]], one of a neutron's two downs becomes an up, making it a proton.

![[sm-beta-decay.png|500]]

### Feynman diagrams

The picture above is one. Time runs left to right, and height means nothing. An arrow pointing back in time marks antimatter, which still moves forward.

![[sm-feynman-lines.png|600]]

**Every vertex obeys the same rules:**

- Charge in equals charge out. Above, $-\frac13 = +\frac23 - 1$.
- One arrow in, one arrow out, so the antineutrino and electron are a single line. Type changes only at a W.

**Turn a vertex around and it is still allowed.** The one that makes an electron and an antineutrino can also turn a neutrino into an electron, which is one way neutrinos are detected.

**Lines that start and end inside the diagram are virtual:** never seen, and not bound to the particle's usual mass. That is how a neutron, only 0.0013 GeV heavier than a proton, can go through an 80 GeV W.

**A diagram is a term in a sum, not a path.** Each stands for a number. Add up every diagram with the same start and end, square the size of the total, and you get the chance of it happening. In electromagnetism, each extra pair of vertices brings in a factor of [[Physics - Constants#Universal|$\alpha$]], 1/137, so the simplest diagrams give nearly the whole answer.

### Gauge symmetry

$$SU(3)_C \times SU(2)_L \times U(1)_Y$$

**These are changes you can make to the fields without any visible difference.** The forces follow from them: [[Physics - Gauge Symmetry]] shows how.

| Part | What it changes | Force |
|---|---|---|
| $SU(3)_C$ | Mixes the three colors (C), the strong force's version of charge | Strong |
| $SU(2)_L$ | Mixes pairs, such as up and down, if left-handed (L) | Weak and electromagnetic, jointly with $U(1)_Y$ |
| $U(1)_Y$ | Turns the phase, by an amount set by hypercharge (Y) | Same |

### Left and right

![[sm-handedness.png|600]]

A particle is right-handed if your right hand's fingers curl with its spin when your thumb points along its motion. (For slow particles, this picture and the handedness the W responds to come apart.)

**The W acts only on left-handed particles** and right-handed antiparticles. So the weak force, unlike the others, would behave differently in a mirror. Nobody knows why.

### The whole model in one line

$$\mathcal{L} = -\tfrac14F_{\mu\nu}F^{\mu\nu} + i\bar\psi\gamma^\mu D_\mu\psi + \left(\bar\psi_i\,y_{ij}\,\psi_j\,\phi + \text{h.c.}\right) + |D_\mu\phi|^2 - V(\phi)$$

| Term | What it holds |
|---|---|
| $-\frac14F_{\mu\nu}F^{\mu\nu}$ | Energy of the force fields. $F$ is field strength, with one such term for each part of the symmetry. |
| $i\bar\psi\gamma^\mu D_\mu\psi$ | Matter, $\psi$, moving and feeling the forces, which are built into the rate of change $D_\mu$ |
| $\bar\psi_i\,y_{ij}\,\psi_j\,\phi$ + h.c. | Matter getting mass from the Higgs field, $\phi$. $y_{ij}$ sets how much, and $i$ and $j$ run over the three generations. h.c. (Hermitian conjugate) keeps the total a real number. |
| $\lvert D_\mu\phi\rvert^2 - V(\phi)$ | The Higgs field moving and giving W and Z mass, minus its stored energy, $V$ |

$\mathcal{L}$ is the Lagrangian, which the equations of motion follow from. [[Physics - Gauge Symmetry#The math, in four steps]] explains $\gamma^\mu$ and $\bar\psi$. Written out in full, this fills about a page.

### What follows

- **Atoms are exactly neutral.** The math only works if each generation's charges add up to zero, counting quarks once per color: $3(\frac23 - \frac13) - 1 + 0 = 0$. With the W changing charge by exactly 1, that makes a proton opposite to an electron, and a neutron as neutral as a neutrino.
- **Atoms need the Higgs field.** The lighter the electron, the larger the atom. With no mass, it would not be held at all.
- **The electron never decays.** Charge has to be conserved, and nothing lighter has any.

### What it leaves open

- **Gravity, dark matter and dark energy** are not in it.
- **19 numbers have to be measured:** the 9 matter masses on the card, 4 for how the W mixes the generations of quarks, 3 force strengths, 2 for the Higgs, and 1 for how differently the strong force treats matter and antimatter. That last one is zero, or very close, and nobody knows why.
- **Neutrino mass:** the original model says zero, but they have some.
- **More matter than antimatter:** the model's difference between them is far too small to explain it.
- **The Higgs boson's mass** is $10^{17}$ times below the [[Physics - Constants#Planck|Planck mass]] ($1.2\times10^{19}$ GeV). Any new physics in between should pull it up.

## Sources

- [Particle summary tables](https://pdg.lbl.gov/2026/tables/contents_tables.html), Particle Data Group, 2026
- [The Standard Model](https://davidtong.org/pdfs/teaching/standard-model/standardmodel.pdf), David Tong, Cambridge lecture notes
- [Feynman diagrams](https://www.hep.phy.cam.ac.uk/~lester/teaching/partIIIparticles/handouts2023/H3.pdf), Cambridge particle physics handout
- [Standard Model](https://en.wikipedia.org/wiki/Standard_Model), Wikipedia (the 19 numbers and open problems)
