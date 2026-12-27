---
tags: [reference-card, explained, chemistry, nuclear]
updated: 2026-12-27
summary: Why both joining light nuclei and splitting heavy ones release energy, and what a fusion plasma needs to keep itself hot
written_by: ai
---
# Chemistry - Fusion and Fission

Explains part of my [[Chemistry]] card (card 2, front). See also [[Chemistry - Nuclide Chart and Decay]].

## Binding energy

Fusion joins light nuclei and fission splits heavy ones. Both release energy because the new nuclei are more tightly bound: they move toward the peak of the curve.

**The curve** shows the energy needed to pull a nucleus apart into its protons and neutrons (nucleons), divided by how many it has. Higher means more tightly bound. The unit is MeV, a million electron volts.

**Why it rises, then falls.** In small nuclei, each added nucleon gives the others more neighbors to stick to. In big ones, the protons' repulsion builds up and loosens the whole.

**Where the energy comes from.** A bound nucleus weighs less than its separate parts. The missing mass $\Delta m$ left as energy ($c$ is the speed of light):

$$E = \Delta m\,c^2$$

Helium-4 is 0.0304 atomic mass units lighter than its 4 nucleons, and one unit is worth 931.5 MeV:

$$0.0304\times931.5 \approx 28.3\ \text{MeV} \qquad \frac{28.3}{4} \approx 7.1\ \text{MeV per nucleon}$$

**Fusion's side is steeper,** so the usual fusion fuel, deuterium and tritium (hydrogen with 1 and 2 neutrons), gives more per nucleon than fission:

| Reaction | Energy | Nucleons | Per nucleon |
|---|---|---|---|
| Deuterium + tritium | 17.6 MeV | $2 + 3 = 5$ | 3.5 MeV |
| Uranium-235 + the neutron that splits it | about 200 MeV | $235 + 1 = 236$ | 0.85 MeV |

**Iron-56 sits practically at the peak,** at almost 9 MeV, so fusing it costs energy. When a heavy star's core has turned to iron, no fusion heat is left to hold it up, and it collapses.

## Lawson criterion

This is what a deuterium-tritium (D-T) plasma, a gas so hot that its electrons have come loose, needs to keep itself hot. At that point, called ignition, the helium made by fusion replaces the heat that leaks out:

$$n\,T\,\tau \ge 3\times10^{21}\ \text{keV·s/m}^3$$

- **$n$, density:** nuclei per cubic meter ($\text{m}^{-3}$). More nuclei collide more often.
- **$T$, temperature:** nuclei repel each other, so they must hit hard to fuse. It is given as energy: 1 keV (a thousand electron volts) is about 11.6 million °C.
- **$\tau$ (tau), confinement time:** the plasma's heat divided by how fast it leaks out, not how long the machine runs.

The $3\times10^{21}$ is the lowest value, reached near 14 keV, about 160 million °C. Colder, too few collisions end in fusion. Much hotter, the extra heat costs more than the added fusion gives back.

*Example:* at $n = 10^{20}\ \text{m}^{-3}$ and $T = 15\ \text{keV}$, close to the best temperature:

$$\tau = \frac{3\times10^{21}}{10^{20}\times15} = 2\ \text{s}$$

**Two routes.** Magnets hold thin plasma, so it must keep its heat for seconds. Lasers crush fuel to extreme density for under a billionth of a second.

## Test yourself

A D-T plasma at 14 keV has $n = 1.5\times10^{20}\ \text{m}^{-3}$. What $\tau$ does it need?

**Answer:** $\frac{3\times10^{21}}{1.5\times10^{20}\times14} \approx 1.4\ \text{s}$

## Sources

- [Progress toward fusion breakeven](https://arxiv.org/pdf/2505.03834)
