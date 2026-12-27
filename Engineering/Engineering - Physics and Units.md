---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-27
summary: Seven equations, thermodynamics, and the units to use them
written_by: ai
---
# Engineering - Physics and Units

Explains my [[Engineering]] card (card 1, back). See also [[Engineering - Structures and Materials]].

## Physics equations

**Gravitation.** Masses $M$ and $m$ attract. Double the distance $r$ between centers and the force drops to a quarter.

$$F = \frac{GMm}{r^2}$$

**Fourier transform.** Any signal is a sum of pure waves. From the signal over time $f(t)$, this finds the amount $F(\omega)$ of each frequency, by testing against a pure wave $e^{-i\omega t}$ at each $\omega = 2\pi f$. Used to find which part of a machine is vibrating.

$$F(\omega) = \int f(t)\,e^{-i\omega t}\,dt$$

**Natural frequency.** The rate a mass $m$ on a spring of stiffness $k$ wobbles by itself. Push at this rate and the motion builds up (resonance). Doubling it takes 4 times the stiffness.

$$f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$$

**Rocket equation.** Speed gained from exhaust speed $v_e$ and the ratio of full mass $m_0$ to empty mass $m_1$. The logarithm hurts: fuel must also lift fuel. Reaching orbit (9.4 km/s with losses, 3.5 km/s exhaust) takes a rocket that is 93% propellant.

$$\Delta v = v_e \ln\frac{m_0}{m_1}$$

**Uncertainty.** The better a particle's position is defined, the less its momentum is. $\Delta x$ and $\Delta p$ are the spreads in position and momentum. It is a property of waves, not bad measuring.

$$\Delta x\,\Delta p \ge \frac{\hbar}{2}$$

**Navier–Stokes.** $F = ma$ for a blob of incompressible fluid. Left: mass times acceleration. Right: pressure $p$, viscosity $\mu$, then other forces $\mathbf{f}$ such as gravity. $\rho$ is density, $\mathbf{v}$ velocity, and $\nabla$ how fast something changes from place to place. $\nabla^2$ compares a point with its surroundings.

$$\rho\left(\frac{\partial\mathbf{v}}{\partial t} + \mathbf{v}\cdot\nabla\mathbf{v}\right) = -\nabla p + \mu\nabla^2\mathbf{v} + \mathbf{f}$$

The $\mathbf{v}\cdot\nabla\mathbf{v}$ term, flow carrying itself along, is what makes turbulence.

**Schrödinger.** Predicts how a quantum wave $\psi$ changes. Right side: kinetic plus potential energy, for a particle of mass $m$ in potential energy $V$. $\hbar$ is on the [[Physics and Math]] card. $|\psi|^2$ is the probability of finding the particle at a place.

$$i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V\psi$$

## Laws of thermodynamics

**1st: energy is never made or lost.** Internal energy $U$ rises with heat added $\delta Q$ and falls with work done by the system $\delta W$.

$$dU = \delta Q - \delta W$$

**2nd: entropy never falls in an isolated system.** Entropy $S$ counts the microscopic arrangements that look the same from outside. Spread-out energy has vastly more arrangements, so things drift that way by sheer odds. This is why heat flows from hot to cold.

$$\Delta S \ge 0$$

It also caps every heat engine, in kelvin:

$$\eta_\text{max} = 1 - \frac{T_\text{cold}}{T_\text{hot}}$$

Between 800 K and 300 K, that is 62.5%. A freezer can lower the entropy inside only by raising the kitchen's more.

**3rd: a perfect crystal at absolute zero has one arrangement,** so its entropy is zero. You can approach that temperature but never reach it.

$$S \to 0 \text{ as } T \to 0$$

[[Statistics - Entropy]] links this to information.

## Earth and space

- **Gravity** is the gravitation equation above with Earth's mass and radius: $g = GM/r^2$. The radius given is at the equator.
- **Pressure** is the weight of the air above you, about 10 tonnes on each square meter.
- **Speed of sound** depends on temperature. The [[Music]] card says 343 because it uses 20 °C, not 15 °C.
- **Distance to the Sun** divided by $c$ gives the 8.3 minutes on the [[Astronomy]] card.
- **Universe diameter** covers only the part we can see, 93 billion light years.

## Conversions

**The trap:** lb is mass, lbf is force. In feet and seconds, $F = ma$ needs mass in slugs:

$$1\ \text{lbf} = 1\ \text{slug}\times 1\ \text{ft/s}^2 \qquad 1\ \text{slug} = 32.2\ \text{lb}$$

*Example:* to accelerate 64.4 lb (2 slugs) at $10\ \text{ft/s}^2$ takes $2 \times 10 = 20\ \text{lbf}$.

| Unit | Feel |
|---|---|
| N | Weight of a small apple |
| ksi | 1,000 lbf per square inch. 1 Msi is 1,000 ksi. |
| lbf ft | 1 lbf on a 1 ft wrench |
| Btu | Warms 1 lb of water by 1 °F |
| cal | Warms 1 g of water by 1 °C. A food Calorie is 1,000. |
| hp | Lifts 550 lb by 1 ft every second |

## Test yourself

1. A fridge is left open in a sealed room. Does the room cool?
2. How many pounds of force accelerate 32.2 lb at $5\ \text{ft/s}^2$?

## Answers

1. No, it warms. The motor's energy ends up as heat.
2. 5 lbf
