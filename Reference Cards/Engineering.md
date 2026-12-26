---
tags: [reference-card, engineering, physics]
card: 1
side: back
updated: 2026-12-26
---

# Engineering

Card 1, back. Front: [[Physics and Math]]. All cards: [[Reference Cards]].

![[Card 1 back - Engineering.png]]

## Structures

| Case | Equation | Symbols |
|---|---|---|
| Bending stress | $\sigma = My/I$ | $M$ moment, $y$ distance from neutral axis, $I$ second moment of area |
| Euler buckling | $P = \pi^2EI/(KL)^2$ | $P$ load, $E$ modulus, $L$ length, $K$ end-condition factor |
| Thin-wall hoop stress | $\sigma = pr/t$ | $p$ pressure, $r$ radius, $t$ wall thickness |
| Thin-wall axial stress | $\sigma = pr/2t$ | as above |
| Cantilever tip deflection | $\delta = PL^3/3EI$ | $P$ tip load, $L$ length |

For a worked cantilever measurement, see [[Error Propagation]].

Von Mises stress (plane stress):

$$\sigma_v = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}$$

## Physics equations

Gravitation:

$$F = \frac{GMm}{r^2}$$

Fourier transform:

$$F(\omega) = \int f(t)\,e^{-i\omega t}\,dt$$

Natural frequency:

$$f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$$

Rocket equation:

$$\Delta v = v_e \ln\frac{m_0}{m_1}$$

Uncertainty:

$$\Delta x\,\Delta p \ge \hbar/2$$

Navier–Stokes:

$$\rho\left(\frac{\partial\mathbf{v}}{\partial t} + \mathbf{v}\cdot\nabla\mathbf{v}\right) = -\nabla p + \mu\nabla^2\mathbf{v} + \mathbf{f}$$

Schrödinger:

$$i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V\psi$$

## Laws of thermodynamics

| Law | Equation |
|---|---|
| 1st, energy | $dU = \delta Q - \delta W$ |
| 2nd, isolated system | $\Delta S \ge 0$ |
| 3rd, absolute zero | $S \to 0$ as $T \to 0$ |

For how this $S$ relates to information, see [[Entropy]].

## Earth and space

Air at 15 °C.

| Quantity | Value |
|---|---|
| Gravity | 9.81 m/s² |
| Pressure | $1.01\times10^{5}$ Pa |
| Speed of sound | 340 m/s |
| Earth radius | $6.38\times10^{6}$ m |
| Distance to Sun | $1.50\times10^{11}$ m |
| Universe diameter | $8.80\times10^{26}$ m |

## Conversions

| Length and volume | Mass, force, stress | Torque, energy, power |
|---|---|---|
| in = 25.4 mm | lb = 0.454 kg | lbf ft = 1.36 N m |
| ft = 0.305 m | slug = 14.6 kg | Btu = 1.06 kJ |
| mi = 1.61 km | lbf = 4.45 N | cal = 4.18 J |
| gal = 3.79 L | ksi = 6.89 MPa | hp = 746 W |

## Materials (typical)

| Material | ρ, lb/in³ | E, Msi | Yield, ksi | Ultimate, ksi |
|---|---|---|---|---|
| Al 6061-T6 | 0.098 | 9.9 | 35 | 38 |
| Al 7075-T6 | 0.101 | 10.3 | 68 | 78 |
| CFRP quasi | 0.057 | 8.4 | – | 105 |
| Ti-6Al-4V | 0.160 | 16.0 | 120 | 130 |
| 304L, half hard | 0.289 | 28.0 | 110 | 150 |
| 17-4 PH, H1025 | 0.282 | 28.5 | 145 | 155 |
| Inconel 718, aged | 0.297 | 29.4 | 150 | 180 |
