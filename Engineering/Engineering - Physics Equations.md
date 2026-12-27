---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-27
summary: Gravity, Fourier, vibration, rockets, uncertainty, fluid flow and Schrödinger, explained.
written_by: ai
---
# Engineering - Physics Equations

Explains this section of my card: [[Engineering#Physics equations|Physics equations]]. Part of [[Engineering - Overview]].

**Gravitation.** Twice the distance gives a quarter of the pull, measured from centers. At the space station, 400 km up, gravity is still about 89% of what it is here. Astronauts float because they are falling around the Earth, not because gravity is gone.

**Fourier transform.** Any signal can be built from pure waves. The transform takes the signal, multiplies by a spinning wave $e^{-i\omega t}$, and adds up. If the signal contains that frequency the sum grows, and if not it cancels. $F(\omega)$ is the recipe: how much of each frequency. MP3s, MRI and vibration testing all depend on it. Your ear does a mechanical version, which is why you can hear the separate notes in a chord in [[Music - Chords]].

**Natural frequency.** Everything springy has a favorite wobble. Stiffer raises it and heavier lowers it. Push at that frequency and the motion builds up, which is resonance. A 1 kg mass on a 1,000 N/m spring wobbles at 5.0 Hz. To double a frequency you need 4 times the stiffness, because of the square root.

**Rocket equation.** $v_e$ is exhaust speed, $m_0$ the full mass and $m_1$ the mass once the fuel is gone. The logarithm is the painful part: extra fuel mostly goes into lifting fuel. Reaching orbit takes about 9.4 km/s including losses. With 3.5 km/s exhaust, $m_0/m_1 = e^{9.4/3.5} \approx 15$, so 93% of the rocket must be propellant. That is why rockets drop stages.

**Uncertainty.** A particle does not have an exact position and an exact momentum at once. It is a property of waves, not clumsy measuring: a short pulse has no single wavelength. Confine an electron to an atom ($10^{-10}$ m) and its speed must be uncertain by at least 580 km/s. This is the reason atoms don't collapse.

**Navier–Stokes** is $F = ma$ for a blob of fluid.

| Term | Meaning |
|---|---|
| $\rho\,\partial\mathbf{v}/\partial t$ | The flow at a fixed point changing with time |
| $\rho\,\mathbf{v}\cdot\nabla\mathbf{v}$ | A blob speeding up because it moves somewhere faster. This is the term that makes turbulence. |
| $-\nabla p$ | A push from high pressure to low |
| $\mu\nabla^2\mathbf{v}$ | Viscosity, smoothing out differences in speed |
| $\mathbf{f}$ | Other forces, such as gravity |

The card's version is for incompressible flow, meaning liquids and slow-moving air. Whether smooth solutions always exist in 3D is unsolved, with a \$1 million prize.

**Schrödinger** does for quantum particles what $F = ma$ does for balls: given $\psi$ now, it gives $\psi$ later. The first term on the right is kinetic energy and the second is potential energy, so it reads "total energy drives change in time". $|\psi|^2$ is the probability of finding the particle at a place. The orbital shapes in [[Chemistry - Orbitals]] are solutions of it.
