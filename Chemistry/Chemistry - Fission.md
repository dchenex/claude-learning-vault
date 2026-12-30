---
tags: [explained, chemistry, nuclear]
updated: 2026-12-30
summary: Why splitting a heavy nucleus releases energy, what keeps a chain reaction going, which materials can be used, how reactors are built and controlled, and their safety systems
written_by: ai
---
# Chemistry - Fission

## Why splitting releases energy

![[card-binding-energy.png|400]]

Fission splits a heavy nucleus, such as uranium-235, into two middle-sized ones. Those sit higher on the curve, so they are more tightly bound, and the difference comes out as energy. [[Chemistry - Fusion#Binding energy]] explains the curve.

**How much:** uranium has about 7.6 MeV of binding energy per nucleon (proton or neutron), and the pieces about 8.5. With 236 nucleons, counting the neutron that causes the split:

$$236\times(8.5 - 7.6) \approx 200\ \text{MeV}$$

Burning one carbon atom gives about 4 eV, so one fission gives around 50 million times as much.

## Chain reaction

A neutron splits a uranium-235 nucleus, which releases two or three more neutrons (2.5 on average). Each of those can split another nucleus, escape, or be absorbed without a split:

![[fission-chain-reaction.png|700]]

**$k$ is how many of them, on average, cause another split.**

| $k$ | Name | The reaction |
|---|---|---|
| Below 1 | Subcritical | Dies out |
| Exactly 1 | Critical | Holds steady, as in the diagram and in a running reactor |
| Above 1 | Supercritical | Grows |

**Critical mass** is the least fuel that reaches $k = 1$. Neutrons are made throughout the fuel but escape only through its surface, and a bigger piece has less surface for its volume. For a bare sphere of pure uranium-235 it is about 52 kg, a ball 17 cm across.

### What affects criticality

Critical mass is not one fixed number. Anything that changes how many neutrons escape, get absorbed or cause a split changes $k$:

| Factor | Raises $k$ | Why |
|---|---|---|
| Amount | More fuel | Fewer neutrons reach the surface |
| Shape | Closer to a sphere | A sphere has the least surface for its volume |
| Density | Denser | Nuclei are closer together, so a neutron is likelier to hit one before it escapes |
| Enrichment | A larger share of uranium-235 | Natural uranium is 99.3% uranium-238, which mostly absorbs neutrons without splitting |
| Reflector | Surrounding the fuel with one, such as beryllium, graphite or water | Bounces escaping neutrons back in |
| Moderator | Adding one, such as water or graphite | Slows neutrons by collisions. Slow ones are far likelier to split uranium-235. Too much moderator absorbs more than it helps. |
| Absorbers | Removing them | Boron or cadmium, for example, soaks up neutrons |
| Temperature | Cooler fuel | Hot fuel expands, and its uranium-238 absorbs more neutrons |

## Fissile materials

**Fissile** means a slow neutron can split it, so it can keep a chain reaction going. Each splits in many ways, so these reactions are one example each, with $n$ for a neutron:

| Material | Where it comes from | Example reaction | Neutrons released, on average |
|---|---|---|---|
| Uranium-235 | Mined: 0.7% of natural uranium | $^{235}\text{U} + n \to {}^{141}\text{Ba} + {}^{92}\text{Kr} + 3n$ | 2.5 |
| Plutonium-239 | Made from uranium-238 | $^{239}\text{Pu} + n \to {}^{134}\text{Xe} + {}^{103}\text{Zr} + 3n$ | 2.9 |
| Uranium-233 | Made from thorium-232 | $^{233}\text{U} + n \to {}^{137}\text{Xe} + {}^{94}\text{Sr} + 3n$ | 2.5 |

All three release about 200 MeV per split. The top numbers balance: $235 + 1 = 141 + 92 + 3$.

**Fertile** materials can't keep a chain going, but turn fissile after absorbing a neutron. Two [[Chemistry - Nuclide Chart and Decay#Decay moves|beta decays]] each turn a neutron into a proton:

$$^{238}\text{U} + n \to {}^{239}\text{U} \xrightarrow{\beta^-} {}^{239}\text{Np} \xrightarrow{\beta^-} {}^{239}\text{Pu}$$

$$^{232}\text{Th} + n \to {}^{233}\text{Th} \xrightarrow{\beta^-} {}^{233}\text{Pa} \xrightarrow{\beta^-} {}^{233}\text{U}$$

This happens in every uranium reactor. Plutonium made in the fuel ends up giving about a third of the energy.

## Reactor design

**A reactor is a way to boil water.** Fission heats the core, a coolant carries the heat away, and steam turns a turbine. This is a pressurized water reactor, the most common kind, with its safety systems in orange:

![[fission-reactor.png|800]]

| Part | Job |
|---|---|
| Fuel | Uranium oxide pellets stacked in metal tubes, usually enriched to 3.5 to 5% uranium-235 |
| Moderator | Slows neutrons so they split more uranium-235 |
| Coolant | Carries heat out of the core. In most reactors, the same water is also the moderator. |
| Control rods | Absorb neutrons. Pushed in, they slow or stop the reaction. |
| Containment | Thick concrete and steel that keeps radioactive material in if something breaks |

About a third of the heat becomes electricity. [[Engineering - Thermodynamics]] explains why it can't all be used.

### Main types

| Type | Moderator | Coolant | What sets it apart |
|---|---|---|---|
| Pressurized water (PWR) | Water | Water | 150 atmospheres keep the water liquid at 325 °C. It boils a separate loop, so the turbine's steam never touches the core. |
| Boiling water (BWR) | Water | Water | Water boils in the core and drives the turbine directly. Simpler, but the turbine needs shielding. |
| Heavy water (CANDU) | Heavy water | Heavy water | Heavy water, made with deuterium, absorbs few neutrons, so natural uranium works without enrichment |
| Gas-cooled (AGR) | Graphite | Carbon dioxide | Runs hotter, so about 41% of the heat becomes electricity |
| RBMK (Chernobyl) | Graphite | Water | If the water boils away, the graphite keeps moderating, so the reaction can speed up |
| Fast reactor | None | Liquid sodium | Uses fast neutrons, and can make more plutonium-239 than it burns |

### Keeping it under control

- **Late neutrons give time to react.** Most neutrons come out at the instant of the split, but 0.66% come seconds to a minute later, from the pieces. Reactors run so that $k$ reaches 1 only with their help, so power changes slowly enough to steer.
- **Most designs slow themselves down.** Hotter fuel absorbs more neutrons without splitting. In water-moderated reactors, boiling also removes moderator. Both lower $k$.
- **Heat doesn't stop at shutdown.** The pieces are radioactive and keep decaying: about 6.5% of full power at first, 1.5% after an hour and 0.4% after a day. So a stopped reactor still needs cooling. At Fukushima the pumps lost power, and cores melted.

### Safety systems

Three jobs must always get done: stop the reaction, cool the core, and keep radioactive material in. **Every key part has a backup,** so one failure can't stop a job. There are at least two separate sets of pumps, with separate power, and one set is enough. These are for a pressurized water reactor:

| System | What it does | If that fails |
|---|---|---|
| Control rods | Drop into the core and stop the reaction. Magnets hold them up, so losing power drops them. | Water with boron, which absorbs neutrons |
| Backup feedwater | Keeps the steam generators supplied, so they go on removing heat | Some pumps run on electricity and others on the plant's own steam |
| Emergency cooling pumps | Replace water lost through a leak. High-pressure pumps handle small leaks, and low-pressure pumps large ones. | A second set. When the tank runs low, they reuse the water that collected on the floor. |
| Passive tanks | Gas pushes water into the core as soon as its pressure falls, with no pumps or power | There are several |
| Containment spray | Cools the steam from a leak, so pressure can't break the building | A second set of pumps |
| Diesel generators | Power the pumps if the grid goes down | A second generator, then batteries for the controls |

**Radioactive material has three walls to get through:** the metal tubes around the fuel, the steel vessel and pipes, and the containment building.

## Sources

- [Fission](https://openstax.org/books/college-physics-ap-courses-2e/pages/32-6-fission), OpenStax College Physics
- [Critical mass](https://en.wikipedia.org/wiki/Critical_mass) and [nuclear chain reaction](https://en.wikipedia.org/wiki/Nuclear_chain_reaction), Wikipedia
- [Physics of nuclear energy](https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/physics-of-nuclear-energy) and [nuclear power reactors](https://world-nuclear.org/information-library/nuclear-power-reactors/overview/nuclear-power-reactors), World Nuclear Association
- [Uranium-233](https://en.wikipedia.org/wiki/Uranium-233), [plutonium-239](https://en.wikipedia.org/wiki/Plutonium-239) and [decay heat](https://en.wikipedia.org/wiki/Decay_heat), Wikipedia
- [Pressurized water reactor systems](https://www.nrc.gov/docs/ML1122/ML11221A150.pdf), US Nuclear Regulatory Commission, and [reactor safety systems](https://en.wikipedia.org/wiki/Nuclear_reactor_safety_system), Wikipedia
- Still without a source: the example reactions for plutonium-239 and uranium-233 (their numbers balance), and uranium-233's 2.5 neutrons
