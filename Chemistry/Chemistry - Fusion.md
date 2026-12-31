---
tags: [explained, chemistry, nuclear]
updated: 2026-12-30
summary: What binding energy is, why joining light nuclei releases it, the main fusion reactions, how nuclei tunnel through their repulsion, what a plasma needs to keep itself hot (compared with the Sun), and the main reactor designs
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

## Fusion reactions

**Deuterium-tritium (D-T) is the one nearly every reactor plans to use,** because it fuses fastest at the lowest temperature:

![[fusion-deuterium-tritium.png|650]]

$$^{2}\text{H} + {}^{3}\text{H} \to {}^{4}\text{He}\ (3.5\ \text{MeV}) + n\ (14.1\ \text{MeV})$$

The light neutron flies off fastest, so it takes 80% of the 17.6 MeV.

At fusion temperatures the fuel is a **plasma**, a gas so hot that its electrons have come loose.

| Fuel                  | Makes                                                        | Energy         | Best temperature | For and against                                                                               |
| --------------------- | ------------------------------------------------------------ | -------------- | ---------------- | --------------------------------------------------------------------------------------------- |
| Deuterium + tritium   | Helium-4 + neutron                                           | 17.6 MeV       | 160 million °C   | Easiest. Tritium must be made, and the neutrons damage the walls and make them radioactive.   |
| Deuterium + deuterium | Helium-3 + neutron, or tritium + proton, about equally often | 3.3 or 4.0 MeV | Similar          | Deuterium comes from seawater, but it fuses far more slowly                                   |
| Deuterium + helium-3  | Helium-4 + proton                                            | 18.3 MeV       | 670 million °C   | Few neutrons, but helium-3 is very rare on Earth                                              |
| Proton + boron-11     | 3 helium-4                                                   | 8.7 MeV        | 1,400 million °C | Common fuel and almost no neutrons, but the plasma tends to lose heat faster than it makes it |

## What fusion needs

Nuclei are all positive, so they repel each other. To fuse, they must almost touch, where the strong force takes over and pulls them together. That takes speed, luck, and enough collisions before the heat leaks away.

### Quantum tunneling

**Nuclei don't have enough energy to push past their repulsion. They leak through it.** In quantum mechanics a particle is spread out like a wave. The wave fades inside the barrier but doesn't stop at once, so there is a small chance of the particle turning up on the other side.

![[fusion-tunneling.png|650]]

For D-T the barrier is about 400 keV (thousand electron volts) high, while an average nucleus in the plasma has only about 20 keV. Most fusion comes from the faster ones, near 40 keV.

**Where the wave comes from.** The Schrödinger equation gives the wave $\psi$ (psi) for a particle of mass $m$ and energy $E$:

$$-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} + V(x)\,\psi = E\,\psi$$

The first term is the energy of motion, and $\hbar$ is the reduced [[Physics - Constants#Planck|Planck constant]]. $|\psi|^2$ gives the chance of finding the particle at $x$.

**$V(x)$ is the barrier.** It is the potential energy at each point: how much energy it takes just to be there. It isn't fitted to the result. It comes from the forces, so for two nuclei it is the electric repulsion from Coulomb's law, down to where the strong force takes over:

$$V(r) = \frac{Z_1Z_2\,e^2}{4\pi\varepsilon_0\,r}$$

$Z_1$ and $Z_2$ are the numbers of protons, $e$ is the charge of one, $\varepsilon_0$ is the electric constant, and $r$ is the distance between them. This is the white curve in the chart. Comparing it with $E$ says what the wave does:

- **Where $E > V$,** the particle has energy to spare, and the wave ripples.
- **Where $E < V$,** inside the hill, the wave fades as $e^{-\kappa x}$, with $\kappa = \sqrt{2m(V-E)}/\hbar$. A heavier particle, a higher hill or a wider one lets less through.

**For fusion,** adding up the fading across the whole curved hill gives the chance that a pair meeting at energy $E$ gets through, roughly

$$P \approx e^{-\sqrt{E_G/E}}$$

$E_G$ is the Gamow energy. It is 1,180 keV for D-T and grows with the charge and mass of the nuclei.

- **Why heat matters so much:** going from 10 to 40 keV makes tunneling about 200 times more likely.
- **Why hydrogen is the best fuel:** it has the smallest charge. Boron has 5 protons, so proton-boron fusion has to run far hotter.
- **Why the Sun shines:** its core is far too cold for protons to get over the barrier. Without tunneling, it would make almost no fusion.

### Lawson criterion

This is what a D-T plasma needs to keep itself hot. At that point, called ignition, the helium made by fusion replaces the heat that leaks out:

$$n\,T\,\tau \ge 3\times10^{21}\ \text{keV·s/m}^3$$

- **$n$, density:** nuclei per cubic meter ($\text{m}^{-3}$). More nuclei collide more often.
- **$T$, temperature:** faster nuclei tunnel far more often. It is given as energy: 1 keV is about 11.6 million °C.
- **$\tau$ (tau), confinement time:** the plasma's heat divided by how fast it leaks out, not how long the machine runs.

The $3\times10^{21}$ is the lowest value, reached near 14 keV, about 160 million °C. Colder, too few collisions end in fusion. Much hotter, the extra heat costs more than the added fusion gives back.

*Example:* at $n = 10^{20}\ \text{m}^{-3}$ and $T = 15\ \text{keV}$, close to the best temperature:

$$\tau = \frac{3\times10^{21}}{10^{20}\times15} = 2\ \text{s}$$

### Compared with the Sun

**A reactor can't copy the Sun, so it has to run about ten times hotter.** The Sun's weight does the holding, and its size keeps the heat in:

| | The Sun's core | A reactor (ITER's plan) |
|---|---|---|
| Held by | Gravity | Magnets |
| Temperature | 15 million °C | 150 million °C |
| Density | 150 times that of water | About 3 million times less than air |
| Heat stays in for | About 30 million years | A few seconds |
| Fuel | Ordinary hydrogen | Deuterium and tritium |
| Heat made per cubic meter | 280 W, about like a compost heap | 600,000 W |

**The Sun burns slowly.** It turns 4 protons into one helium-4, releasing 26.7 MeV. The first step needs a proton to turn into a neutron just as two protons meet, which is so unlikely that an average proton waits billions of years. That is why the Sun lasts, and why a reactor needs a faster fuel. The Sun is bright only because it is huge.

## Reactor designs

No material can touch a plasma this hot without cooling it, so designs differ in how they hold it. Magnets hold thin plasma, so it must keep its heat for seconds. Lasers crush fuel to extreme density for under a billionth of a second. Others sit in between.

![[fusion-reactor-designs.png]]

### Tokamak and stellarator

Charged particles spiral along magnetic field lines, so a ring-shaped field gives them no end to leak from. But in a plain ring the field is stronger on the inside, and particles drift out. The field lines must also twist around the ring, which cancels the drift. The two designs make that twist differently:

| | Tokamak | Stellarator |
|---|---|---|
| Twist comes from | A large current driven through the plasma | The shape of the magnets |
| Strength | Simpler to build, holds heat well, most studied | Runs steadily, with no current to fail |
| Weakness | The usual way of driving the current works only in pulses. If the current collapses (a disruption), it can damage the walls. | Magnets are hard to design and build. Has tended to hold heat less well. |
| Example | ITER, in France, planned to give 10 times the heat put into its plasma. Deuterium-tritium runs are planned from 2039. | Wendelstein 7-X, in Germany, running since 2015 |

**Stronger magnets are shrinking the machines.** High-temperature superconductors, made as a tape called REBCO, carry current without resistance at about 20 K (−253 °C) instead of 4 K, and in much stronger fields. A test magnet reached 20 teslas in 2021. Fusion power climbs steeply with field strength, so SPARC, a tokamak being built near Boston, can be far smaller than ITER.

### Other designs

- **Laser (inertial):** lasers heat a small gold can until it gives off X-rays, which crush the fuel capsule inside. It fuses before it can fly apart. The National Ignition Facility in California was the first to get more fusion energy out than the laser put in, in 2022. Its 2025 record is 8.6 MJ from 2.08 MJ, but the whole facility draws about 300 MJ per shot.
- **Field-reversed configuration:** a smoke ring of plasma held mostly by its own current, so it needs no magnets through the middle
- **Magnetized target:** a magnetic field holds the plasma while something, such as liquid metal, squeezes it
- **Z-pinch:** a strong current through a column of plasma makes a field that squeezes the column

### Getting power out

The helium from D-T fusion is charged, so it stays in the magnetic field and keeps the plasma hot. The neutron has no charge, so it flies out into a thick **blanket** around the plasma. The blanket has two jobs:

- **Heat:** stopping the neutrons heats it, and that heat makes steam for a turbine.
- **Fuel:** tritium is rare because half of it decays in 12 years. Lithium in the blanket makes more: $^{6}\text{Li} + n \to {}^{4}\text{He} + {}^{3}\text{H}$. Nobody has done this at large scale yet.

## Test yourself

Old stars fuse three helium-4 nuclei into one carbon-12, which is 0.0989 atomic mass units lighter than its 12 nucleons. Does that release energy, and how much?

**Answer:** Yes. Carbon-12's binding energy is $0.0989\times931.5 \approx 92.1$ MeV, and three helium-4 nuclei have $3\times28.3 = 84.9$ MeV. The difference, about 7 MeV, comes out.

## Sources

- [Quantum tunneling through potential barriers](https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_\(OpenStax\)/University_Physics_III_-_Optics_and_Modern_Physics_\(OpenStax\)/07%3A_Quantum_Mechanics/7.07%3A_Quantum_Tunneling_of_Particles_through_Potential_Barriers), OpenStax
- [Gamow factor](https://en.wikipedia.org/wiki/Gamow_factor), [quantum tunnelling](https://en.wikipedia.org/wiki/Quantum_tunnelling), [inertial confinement fusion](https://en.wikipedia.org/wiki/Inertial_confinement_fusion) and [the Sun](https://en.wikipedia.org/wiki/Sun), Wikipedia. The barrier height, the 40 keV and the plasma's density are worked out, not quoted.
- [Lawson criterion](https://en.wikipedia.org/wiki/Lawson_criterion), Wikipedia
- [Progress toward fusion breakeven](https://arxiv.org/pdf/2505.03834)
- [Nuclear fusion](https://en.wikipedia.org/wiki/Nuclear_fusion), [solar core](https://en.wikipedia.org/wiki/Solar_core), [proton–proton chain](https://en.wikipedia.org/wiki/Proton%E2%80%93proton_chain) and [ITER](https://en.wikipedia.org/wiki/ITER), Wikipedia
- [Nuclear fusion power](https://world-nuclear.org/information-library/current-and-future-generation/nuclear-fusion-power), World Nuclear Association
- [Magnetic confinement](https://en.wikipedia.org/wiki/Magnetic_confinement_fusion), [tokamak](https://en.wikipedia.org/wiki/Tokamak), [magnetized target fusion](https://en.wikipedia.org/wiki/Magnetized_target_fusion), [breeding blanket](https://en.wikipedia.org/wiki/Breeding_blanket) and [SPARC](https://en.wikipedia.org/wiki/SPARC_\(tokamak\)), Wikipedia
- [Nuclear fusion, explained](https://www.nuclearnewsnetwork.com/news/nuclear-fusion-explained), Nuclear News Network (laser results)
