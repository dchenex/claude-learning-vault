---
tags: [reference-card, explained, physics, math]
updated: 2026-12-28
summary: The four laws of electricity and magnetism, and why they predict light
written_by: ai
---
# Physics and Math - Maxwell's Equations

Explains part of my [[Physics and Math]] card (card 1, front).

## Maxwell's equations

**Four laws say what makes electric and magnetic fields.** Together they predict light.

| Law | Equation | In words |
|---|---|---|
| Gauss | $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ | Charge makes electric field spread out, as in static cling |
| Gauss, magnetic | $\nabla\cdot\mathbf{B} = 0$ | Magnetic field only loops. Cut a magnet and you get two magnets, never a lone pole. |
| Faraday | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ | A changing magnetic field makes a swirling electric field. In a generator, a moving magnet drives current in a coil. |
| Ampère–Maxwell | $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ | A current, or a changing electric field, makes a swirling magnetic field, as in an electromagnet |

| Symbol | Meaning |
|---|---|
| $\mathbf{E}$ | Electric field: force per unit of charge. Bold means it has a direction. |
| $\mathbf{B}$ | Magnetic field: pushes on moving charges. In teslas (T). |
| $\nabla\cdot$ | Divergence: how much flows out of a point, like water from a tap |
| $\nabla\times$ | Curl: how much swirls around a point, like water around a drain |
| $\partial/\partial t$ | Rate of change with time |
| $\rho$ | Charge per volume |
| $\mathbf{J}$ | Current density, $I/A$: current $I$ per cross-section area $A$ |
| $\varepsilon_0,\ \mu_0$ | [[Physics and Math - Constants#Universal\|Constants]] that set the strength of the fields |

**Faraday's minus sign:** the current that a swirling electric field drives makes its own magnetic field, which fights the change. If it helped, you would get energy for nothing.

**Example: a long wire.** Added up around a circle of radius $r$, Ampère's law says $B\times2\pi r = \mu_0I$. For 2 amperes, at $r = 1$ cm:

$$B = \frac{\mu_0I}{2\pi r} = \frac{1.26\times10^{-6}\times2}{2\pi\times0.01} = 4\times10^{-5}\ \text{T}$$

That is about as strong as Earth's field.

**Light.** A changing $\mathbf{E}$ makes $\mathbf{B}$, and a changing $\mathbf{B}$ makes $\mathbf{E}$, so the pair keeps itself going through empty space. Combining the two curl laws gives a wave whose speed matched the measured speed of light:

$$c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 3.00\times10^8\ \text{m/s}$$

## Test yourself

1. How strong is the magnetic field 5 cm from a wire carrying 10 amperes?
2. A wireless charger sends power to a phone with no metal contact. Which law makes that possible?

**Answers**

1. $\frac{1.26\times10^{-6}\times10}{2\pi\times0.05} = 4\times10^{-5}$ T, the same as in the example: 5 times the current, 5 times as far.
2. Faraday's. A changing current in the charger makes a changing magnetic field, whose swirling electric field drives current in the phone's coil. (Ampère–Maxwell makes the magnetic field.)

## Sources

- [Maxwell's differential equations](https://phys.libretexts.org/Bookshelves/Electricity_and_Magnetism/Electromagnetics_and_Applications_\(Staelin\)/02%3A_Introduction_to_Electrodynamics/2.01%3A_Maxwell%E2%80%99s_differential_equations_in_the_time_domain), LibreTexts
- [Maxwell's equations and electromagnetic waves](https://openstax.org/books/university-physics-volume-2/pages/16-1-maxwells-equations-and-electromagnetic-waves), OpenStax University Physics
