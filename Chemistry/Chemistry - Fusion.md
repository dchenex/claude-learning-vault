---
tags: [explained, chemistry, nuclear]
updated: 2026-12-30
summary: What binding energy is, why joining light nuclei releases it, what a fusion plasma needs to keep itself hot, and the main reactor designs
written_by: ai
---
# Chemistry - Fusion

## Binding energy

Fusion joins light nuclei. It releases energy because the new nucleus is more tightly bound: it sits closer to the peak of the curve. [[Chemistry - Fission|Fission]] reaches the peak from the other side, by splitting heavy nuclei.

![[card-binding-energy.png|400]]

**The curve** shows the energy needed to pull a nucleus apart into its protons and neutrons (nucleons), divided by how many it has. Higher means more tightly bound. The unit is MeV, a million [[Physics - Constants#Atomic|electron volts]].

**Why it rises, then falls.** In small nuclei, each added nucleon gives the others more neighbors to stick to. In big ones, the protons' repulsion builds up and loosens the whole.

**Where the energy comes from.** A bound nucleus weighs less than its separate parts. The missing mass $\Delta m$ left as energy ($c$ is the speed of light; see [[Physics - Relativity#Energy and momentum]]):

$$E = \Delta m\,c^2$$

Helium-4 is 0.0304 atomic mass units lighter than its 4 nucleons, and one unit is worth 931.5 MeV:

$$0.0304\times931.5 \approx 28.3\ \text{MeV} \qquad \frac{28.3}{4} \approx 7.1\ \text{MeV per nucleon}$$

**Fusion's side is steeper,** so the usual fusion fuel, deuterium and tritium (hydrogen with 1 and 2 neutrons), gives more per nucleon than fission:

| Reaction | Energy | Nucleons | Per nucleon |
|---|---|---|---|
| Deuterium + tritium | 17.6 MeV | $2 + 3 = 5$ | 3.5 MeV |
| Uranium-235 + the neutron that splits it | about 200 MeV | $235 + 1 = 236$ | 0.85 MeV |

**Iron-56 sits practically at the peak,** at almost 9 MeV, so fusing it costs energy. When a heavy star's core has turned to iron, no fusion heat is left to hold it up, and it collapses: see [[Astronomy - Stars#Stellar evolution]].

## Lawson criterion

This is what a deuterium-tritium (D-T) plasma, a gas so hot that its electrons have come loose, needs to keep itself hot. At that point, called ignition, the helium made by fusion replaces the heat that leaks out:

$$n\,T\,\tau \ge 3\times10^{21}\ \text{keV·s/m}^3$$

- **$n$, density:** nuclei per cubic meter ($\text{m}^{-3}$). More nuclei collide more often.
- **$T$, temperature:** nuclei repel each other, so they must hit hard to fuse. It is given as energy: 1 keV (a thousand electron volts) is about 11.6 million °C.
- **$\tau$ (tau), confinement time:** the plasma's heat divided by how fast it leaks out, not how long the machine runs.

The $3\times10^{21}$ is the lowest value, reached near 14 keV, about 160 million °C. Colder, too few collisions end in fusion. Much hotter, the extra heat costs more than the added fusion gives back.

*Example:* at $n = 10^{20}\ \text{m}^{-3}$ and $T = 15\ \text{keV}$, close to the best temperature:

$$\tau = \frac{3\times10^{21}}{10^{20}\times15} = 2\ \text{s}$$

## Reactor designs

No material can touch a plasma this hot without cooling it, so designs differ in how they hold it. Magnets hold thin plasma, so it must keep its heat for seconds. Lasers crush fuel to extreme density for under a billionth of a second. Others sit in between.

### Tokamak and stellarator

Charged particles spiral along magnetic field lines, so a ring-shaped field gives them no end to leak from. But in a plain ring the field is stronger on the inside, and particles drift out. The field lines must also twist around the ring, which cancels the drift. The two designs make that twist differently:

![[fusion-tokamak-stellarator.png|700]]

| | Tokamak | Stellarator |
|---|---|---|
| Twist comes from | A large current driven through the plasma | The shape of the magnets |
| Strength | Simpler to build, holds heat well, most studied | Runs steadily, with no current to fail |
| Weakness | The usual way of driving the current works only in pulses. If the current collapses (a disruption), it can damage the walls. | Magnets are hard to design and build. Has tended to hold heat less well. |
| Example | ITER, in France, planned to give 10 times the heat put into its plasma. Deuterium-tritium runs are planned from 2039. | Wendelstein 7-X, in Germany, running since 2015 |

**Stronger magnets are shrinking the machines.** High-temperature superconductors, made as a tape called REBCO, carry current without resistance at about 20 K (−253 °C) instead of 4 K, and in much stronger fields. A test magnet reached 20 teslas in 2021. Fusion power climbs steeply with field strength, so SPARC, a tokamak being built near Boston, can be far smaller than ITER.

### Other designs

- **Laser (inertial):** lasers crush a tiny fuel capsule, which fuses before it can fly apart. The National Ignition Facility in California was the first to get more fusion energy out than the laser put in, in 2022. Its 2025 record is 8.6 MJ from 2.08 MJ, but the whole facility draws about 300 MJ per shot.
- **Field-reversed configuration:** a smoke ring of plasma held mostly by its own current, so it needs no magnets through the middle
- **Magnetized target:** a magnetic field holds the plasma while something, such as liquid metal, squeezes it
- **Z-pinch:** a strong current through a column of plasma makes a field that squeezes the column

### Getting power out

Deuterium-tritium fusion makes helium and a fast neutron. The charged helium stays in the magnetic field and keeps the plasma hot. The neutron has no charge, so it flies out with 80% of the energy into a thick **blanket** around the plasma. The blanket has two jobs:

- **Heat:** stopping the neutrons heats it, and that heat makes steam for a turbine.
- **Fuel:** tritium is rare because half of it decays in 12 years. Lithium in the blanket makes more: $^{6}\text{Li} + n \to {}^{4}\text{He} + {}^{3}\text{H}$. Nobody has done this at large scale yet.

## Test yourself

Old stars fuse three helium-4 nuclei into one carbon-12, which is 0.0989 atomic mass units lighter than its 12 nucleons. Does that release energy, and how much?

**Answer:** Yes. Carbon-12's binding energy is $0.0989\times931.5 \approx 92.1$ MeV, and three helium-4 nuclei have $3\times28.3 = 84.9$ MeV. The difference, about 7 MeV, comes out.

## Sources

- [Lawson criterion](https://en.wikipedia.org/wiki/Lawson_criterion), Wikipedia
- [Progress toward fusion breakeven](https://arxiv.org/pdf/2505.03834)
- [Nuclear fusion power](https://world-nuclear.org/information-library/current-and-future-generation/nuclear-fusion-power), World Nuclear Association
- [Magnetic confinement](https://en.wikipedia.org/wiki/Magnetic_confinement_fusion), [tokamak](https://en.wikipedia.org/wiki/Tokamak), [magnetized target fusion](https://en.wikipedia.org/wiki/Magnetized_target_fusion), [breeding blanket](https://en.wikipedia.org/wiki/Breeding_blanket) and [SPARC](https://en.wikipedia.org/wiki/SPARC_\(tokamak\)), Wikipedia
- [Nuclear fusion, explained](https://www.nuclearnewsnetwork.com/news/nuclear-fusion-explained), Nuclear News Network (laser results)
