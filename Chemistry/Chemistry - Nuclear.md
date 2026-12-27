---
tags: [reference-card, explained, chemistry, nuclear]
updated: 2026-12-27
summary: Which nuclei last, how they decay, and where the energy comes from
written_by: ai
---
# Chemistry - Nuclear

Explains my [[Chemistry]] card (card 2, front). See also [[Chemistry - Atoms and Bonds]].

## Nuclide chart

Each square is one nucleus: protons up, neutrons across. Moving sideways changes the isotope, not the element. The solid squares are stable, and the outline encloses the known unstable ones.

**Why the stable line bends.** The strong force glues neighboring particles, but protons repel each other across the whole nucleus. Big nuclei need extra neutrons, which add glue without repulsion. Carbon-12 has 6 and 6. Lead-208 has 82 protons and 126 neutrons.

**Magic numbers** (2, 8, 20, 28, 50, 82, 126) are full shells of protons or neutrons, like noble gases for nuclei. **Doubly magic** means both counts are magic. It means tougher than its neighbors, not always stable: Sn-132 lasts under a minute.

**Checking the uranium chain**

$$^{238}_{92}\text{U} \to {}^{206}_{82}\text{Pb} + 8\alpha + 6\beta^-$$

Mass falls by 32, and each alpha takes 4, so 8 alphas. Those remove 16 protons, but the total falls by only 10, so 6 betas add 6 back.

The first step takes 4.5 billion years for half the uranium, so the uranium-to-lead ratio dates old rocks.

## Decay moves

A nucleus off the stable line moves toward it. Up is more protons, right is more neutrons.

**Beta −, too many neutrons:** up 1, left 1. A neutron turns into a proton, throwing out an electron and an antineutrino ($\bar\nu$). *Used in carbon-14 dating.*

$$n \to p + e^- + \bar\nu$$

**Beta +, too many protons:** down 1, right 1. A proton turns into a neutron, using energy from the nucleus because a neutron is heavier. It throws out a positron ($e^+$, the electron's antimatter twin) and a neutrino ($\nu$). *Used in PET scans.*

$$p \to n + e^+ + \nu$$

**Alpha, too heavy:** down 2, left 2. It throws out a helium nucleus. *Used in smoke detectors.*

$$^{238}_{92}\text{U} \to {}^{234}_{90}\text{Th} + {}^{4}_{2}\text{He}$$

**Gamma, too much energy:** no move. The same nucleus settles down and gives off a high-energy photon. *Used in medical imaging.*

Except for gamma, every move changes the number of protons, so it makes a different element.

## Binding energy

This is the energy needed to pull a nucleus apart, per nucleon (proton or neutron). A nucleus weighs less than its parts, and the missing mass $\Delta m$ is the energy that holds it together. Divide by the number of nucleons to get the card's curve, in MeV (a million electron volts, where 1 eV is what an electron gains crossing 1 volt):

$$E = \Delta m\,c^2$$

**Why the curve rises, then falls.** In small nuclei, adding nucleons gives each one more neighbors to stick to. In big ones, the protons' repulsion builds up and loosens the whole.

**Moving toward the peak releases energy.** Light nuclei get there by fusion, heavy ones by fission. Fusion gives more per nucleon:

| Reaction | Energy per nucleon |
|---|---|
| Deuterium + tritium fusion | $17.6/5 = 3.5$ MeV |
| Uranium fission | $200/236 \approx 0.85$ MeV |

**Iron is the end of the road.** It sits at the peak, so fusing it costs energy. A heavy star's core collapses once it is iron.

## Lawson criterion

D-T fuel is deuterium and tritium, two heavy forms of hydrogen. Nuclei repel, so they must be hot, dense and held together to fuse. What counts is the product:

$$n\,T\,\tau \ge 3\times10^{21}\ \text{keV·s/m}^3$$

- **$n$, density:** more particles, more collisions
- **$T$, temperature:** harder collisions. Fusion plasma is measured in keV (a thousand electron volts), and 1 keV is about 11.6 million °C. D-T fuel works best near 14.
- **$\tau$, confinement time:** how long the plasma keeps its heat, not how long the machine runs

Above this, **ignition**: the helium made by fusion stays in the plasma and keeps it hot without outside heating.

*Example:* at $n = 10^{20}\ \text{m}^{-3}$ and $T = 15\ \text{keV}$:

$$\tau = \frac{3\times10^{21}}{10^{20}\times15} = 2\ \text{s}$$

**Two routes.** Magnets hold thin plasma for seconds. Lasers crush fuel to extreme density for under a billionth of a second. Lasers got there first: ignition in 2021, then in 2022 more fusion energy out than laser energy in.

## Test yourself

1. A nucleus makes one alpha and two beta − decays. What element is it now?
2. Why can't a star get energy by fusing iron?

## Answers

1. The same one: $-2 + 1 + 1 = 0$ protons changed. It is a lighter isotope.
2. Iron is at the peak of the binding curve, so there is no energy left to gain.

## Sources

- [The most tightly bound nuclei](https://hyperphysics.gsu.edu/hbase/NucEne/nucbin2.html), HyperPhysics
- [Progress toward fusion breakeven](https://arxiv.org/pdf/2505.03834)
