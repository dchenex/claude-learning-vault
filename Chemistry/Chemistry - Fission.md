---
tags: [explained, chemistry, nuclear]
updated: 2026-12-30
summary: Why splitting a heavy nucleus releases energy, how a chain reaction keeps going, and what affects criticality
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

## Sources

- [Fission](https://openstax.org/books/college-physics-ap-courses-2e/pages/32-6-fission), OpenStax College Physics
- [Critical mass](https://en.wikipedia.org/wiki/Critical_mass) and [nuclear chain reaction](https://en.wikipedia.org/wiki/Nuclear_chain_reaction), Wikipedia
