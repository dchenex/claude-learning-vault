---
tags: [reference-card, explained, physics, math]
updated: 2026-12-27
summary: Electricity, light, relativity and rotation
written_by: ai
---
# Physics and Math - Equations and Unit Circle

Explains my [[Physics and Math]] card (card 1, front). See also [[Physics and Math - Constants and Particles]].

## Maxwell's equations

$\nabla\cdot$ (divergence) asks how much field flows out of a point. $\nabla\times$ (curl) asks how much it swirls around the point.

**Gauss:** charge density $\rho$ makes electric field spread out.

$$\nabla\cdot\mathbf{E} = \frac{\rho}{\varepsilon_0}$$

**Gauss, magnetic:** magnetic field only loops. Cut a magnet and you get two magnets, never a lone pole.

$$\nabla\cdot\mathbf{B} = 0$$

**Faraday:** a changing magnetic field makes a swirling electric field. The minus sign means it opposes the change. Generators work this way.

$$\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$$

**Ampère–Maxwell:** a current, or a changing electric field, makes a swirling magnetic field. Electromagnets work this way.

$$\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$$

$\mathbf{J}$ is current per area, $I/A$. The constants $\varepsilon_0$ and $\mu_0$ set how much field you get.

**Together:** a changing $\mathbf{E}$ makes $\mathbf{B}$, and a changing $\mathbf{B}$ makes $\mathbf{E}$. The pair keeps itself going through empty space. That is light.

## Relativity

**Energy and momentum,** with $p$ for momentum and $m$ for mass:

$$E^2 = p^2c^2 + m^2c^4$$

At rest ($p = 0$) this is $E = mc^2$. For light ($m = 0$) it is $E = pc$, so light pushes on things despite having no mass.

**Time and length.** Moving clocks run slow and moving objects shorten along their motion, both by $\gamma$, which depends on speed $v$:

$$\Delta t = \gamma\,\Delta t_0 \qquad L = \frac{L_0}{\gamma} \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}$$

$\Delta t_0$ and $L_0$ are measured by someone moving with the object. At $0.1c$, $\gamma = 1.005$. At $0.87c$, $\gamma = 2$, so your 2 hours are their 1.

**Gravity is curved spacetime**

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}$$

$\mu$ and $\nu$ each run over time and the three directions of space, so this is a set of equations.

| Symbol | Meaning |
|---|---|
| $g_{\mu\nu}$ | The metric: how to measure distance and time at each point |
| $G_{\mu\nu}$ | How that metric curves |
| $T_{\mu\nu}$ | What is there: energy, momentum, pressure |
| $\Lambda$ | Cosmological constant, the simplest form of dark energy |

Contents (right) curve spacetime (left), and objects follow the curves. Clocks also run slower in stronger gravity. GPS corrects for this and for the satellites' speed, or it would drift by kilometers a day.

## Mathematics

**Unit circle.** On a circle of radius 1, the point at angle $\theta$ is:

$$(\cos\theta,\ \sin\theta)$$

Cosine is how far across, sine is how far up. Radians measure distance walked around the edge, so a full lap is $2\pi$.

**To remember the table,** sine at 0°, 30°, 45°, 60°, 90° is:

$$\frac{\sqrt0}{2},\ \frac{\sqrt1}{2},\ \frac{\sqrt2}{2},\ \frac{\sqrt3}{2},\ \frac{\sqrt4}{2}$$

Cosine is the same list backwards. Other angles are mirror images: $5\pi/6$ is $\pi/6$ flipped left, so sine is $\frac12$ and cosine is $-\frac{\sqrt3}{2}$.

**Euler's identity.** An imaginary exponent means rotation:

$$e^{i\theta} = \cos\theta + i\sin\theta$$

Half a turn ($\theta = \pi$) lands on $-1$, so $e^{i\pi} + 1 = 0$. This is why engineers write waves as $e^{i\omega t}$.

| Number | Meaning |
|---|---|
| $\pi$ | Circumference ÷ diameter |
| $e$ | The base for growth whose rate equals its size |
| $\varphi$ | The ratio where whole : large = large : small, so $\varphi = 1 + 1/\varphi$ |

## Test yourself

What are $\sin(7\pi/6)$ and $\cos(7\pi/6)$?

*Answer:* $-\frac12$ and $-\frac{\sqrt3}{2}$
