---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-28
summary: What the card's seven physics equations say, what each symbol means, and what each is used for
written_by: ai
---
# Engineering - Physics Equations

Explains part of my [[Engineering]] card (card 1, back). The von Mises equation is in [[Engineering - Structures#Von Mises stress]].

## Physics equations

### Gravitation

$$F = \frac{GMm}{r^2}$$

Masses $M$ and $m$, with centers $r$ apart, attract with force $F$. $G = 6.67\times10^{-11}\ \text{N m}^2/\text{kg}^2$. Double the distance and the force drops to a quarter.

### Fourier transform

$$F(\omega) = \int f(t)\,e^{-i\omega t}\,dt$$

Finds how much of each pure wave a signal $f(t)$ contains. A peak at 30 Hz in a shaking machine points to the part that turns 30 times a second.

- $\omega$ is the frequency being tested, in radians per second ($2\pi$ times Hz).
- $e^{-i\omega t}$ is a wave of that frequency, with $i = \sqrt{-1}$. See [[Physics and Math - Unit Circle and Euler's Identity]].
- $F(\omega)$ is a complex number. Its size is the strength of that frequency, its angle the timing.

**Why it works:** multiply the signal by the test wave and add up over all time. The products build up if the signal contains that frequency, and cancel if not.

### Natural frequency

$$f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$$

How many times a second (Hz) a mass $m$ on a spring wobbles after a push. $k$ is the spring's stiffness in N/m. Stiffer is faster, heavier is slower. With $k = 1{,}000$ N/m and $m = 10$ kg, $f = \sqrt{100}/2\pi = 1.6$ Hz.

Push at this rate and each push adds to the last. That is resonance.

### Rocket equation

$$\Delta v = v_e \ln\frac{m_0}{m_1}$$

$\Delta v$ is the speed gained, $v_e$ the exhaust speed, $m_0$ the mass with fuel and $m_1$ the mass without. Early fuel must also push the remaining fuel, so each doubling of $m_0/m_1$ adds only the same speed again. Hence the natural log, $\ln$, which undoes powers of $e = 2.718$.

*Example:* orbit takes about 9.4 km/s, including losses to gravity and air. With 3.5 km/s exhaust, $m_0/m_1 = e^{9.4/3.5} = 14.7$. Only $1/14.7 = 7\%$ is left for rocket and cargo, so real rockets drop empty stages.

### Uncertainty

$$\Delta x\,\Delta p \ge \frac{\hbar}{2}$$

The more sharply a particle's position is defined, the less sharply its momentum can be. $\Delta x$ and $\Delta p$ are the spreads in each. $\hbar = 1.055\times10^{-34}$ J s: see [[Physics and Math - Constants#Planck]].

**Why:** particles behave as waves, and a shorter wavelength means more momentum. A wave squeezed into a small space is a mix of many wavelengths, so of many momentums.

*Example:* hold an electron ($m = 9.11\times10^{-31}$ kg) within an atom's width, $10^{-10}$ m. Since $p = mv$, its speed is spread by at least

$$\frac{\hbar}{2m\,\Delta x} = \frac{1.055\times10^{-34}}{2\times9.11\times10^{-31}\times10^{-10}} = 580{,}000\ \text{m/s}$$

### Navier–Stokes

$$\rho\left(\frac{\partial\mathbf{v}}{\partial t} + \mathbf{v}\cdot\nabla\mathbf{v}\right) = -\nabla p + \mu\nabla^2\mathbf{v} + \mathbf{f}$$

This is $ma = F$ per unit of volume, for a fluid that keeps its density $\rho$, such as water. $\mathbf{v}$ is velocity. The left side is acceleration, the right side the forces.

| Term | Meaning |
|---|---|
| $\partial\mathbf{v}/\partial t$ | The flow at a fixed spot speeds up or slows down over time |
| $\mathbf{v}\cdot\nabla\mathbf{v}$ | The fluid moves to where the flow is faster or slower, as where a pipe narrows. $\nabla$ is change from place to place. |
| $-\nabla p$ | Push from high pressure $p$ to low |
| $\mu\nabla^2\mathbf{v}$ | Drag toward the speed of the neighbors. $\nabla^2$ compares a spot with its surroundings. $\mu$ is viscosity, high for honey. |
| $\mathbf{f}$ | Other forces, such as gravity |

### Schrödinger

$$i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V\psi$$

Predicts how the quantum wave $\psi$ of a particle of mass $m$ changes over time. $|\psi|^2$ gives the chance of finding it at each place.

The right side is energy. $\nabla^2\psi$ is how sharply the wave curves. Shorter waves curve more and mean more momentum, so that term is kinetic energy. $V$ is potential energy, such as an electron's near a nucleus.

It gives electrons' energy levels in atoms, which decide the colors they glow and the bonds they form.

## Test yourself

A rocket must gain 6 km/s with an exhaust speed of 3 km/s. What share of its starting mass is left at the end? What if the exhaust were twice as fast?

**Answer:** $m_0/m_1 = e^{6/3} = 7.4$, so $1/7.4 = 14\%$ is left. Twice as fast gives $e^1 = 2.7$, so 37% is left.

## Sources

- [Navier-Stokes equations](https://www.nasa.gov/aeronautics/aeronautics-stem/bga/navier-stokes-equation/), NASA
- [Ideal rocket equation](https://www.nasa.gov/aeronautics/aeronautics-stem/bga/ideal-rocket-equation/), NASA
- [Delta-v budget](https://en.wikipedia.org/wiki/Delta-v_budget), Wikipedia
