---
tags: [reference-card, explained, physics, math]
updated: 2026-12-28
summary: What each physical constant on the card means, with values, units and a use for each
written_by: ai
---
# Physics and Math - Constants

Explains part of my [[Physics and Math]] card (card 1, front).

**Many constants convert one quantity into another, and the unit tells you which.** Boltzmann's $k$ is in joules per kelvin: multiply by a temperature and you get an energy.

## Planck

| Symbol | Value | What it is |
|---|---|---|
| $h$ | $6.63\times10^{-34}$ J s | Planck constant: energy of a light packet per hertz of frequency |
| $\hbar$ | $1.05\times10^{-34}$ J s | Reduced Planck constant, $h/2\pi$: for frequency in radians per second |
| $l_P$ | $1.62\times10^{-35}$ m | Planck length, $\sqrt{\hbar G/c^3}$ |
| $t_P$ | $5.39\times10^{-44}$ s | Planck time, $l_P/c$: how long light takes to cross $l_P$ |
| $m_P$ | $2.18\times10^{-8}$ kg | Planck mass, $\sqrt{\hbar c/G}$ |
| $\bar m_P$ | $4.34\times10^{-9}$ kg | Reduced Planck mass, $m_P/\sqrt{8\pi}$: shortens gravity formulas, which are full of $8\pi G$ |

**Light comes in packets (photons)** of energy $E = hf$. Green light has frequency $f = 6\times10^{14}$ Hz, so one packet is $4\times10^{-19}$ J.

**Planck length, time and mass** are the only ones you can build from $\hbar$, $c$ and $G$, apart from a plain number in front. At that length and time, quantum mechanics and gravity both matter, and current theories stop working. Neither is a proven smallest size. The mass, 22 micrograms, is enormous for one particle.

## Universal

| Symbol | Value | What it tells you |
|---|---|---|
| $c$ | $3.00\times10^8$ m/s | Speed of light: the top speed for anything |
| $G$ | $6.67\times10^{-11}$ N m²/kg² | Gravitation: the pull in newtons between two 1 kg masses 1 m apart |
| $k$ | $1.38\times10^{-23}$ J/K | Boltzmann: turns temperature into energy per particle, $E \approx kT$. At room temperature (300 K), $4.1\times10^{-21}$ J. |
| $\sigma$ | $5.67\times10^{-8}$ W/(m² K⁴) | Stefan–Boltzmann: a perfectly black surface radiates $\sigma T^4$ watts per square meter, about 460 at 300 K |
| $R$ | 8.31 J/(mol K) | Molar gas: $k$ for a mole instead of a particle, $R = N_A k$ |
| $\varepsilon_0$ | $8.85\times10^{-12}$ F/m | Permittivity: links charge to the electric field it makes in empty space. A farad (F) is a coulomb per volt. |
| $\mu_0$ | $1.26\times10^{-6}$ N/A² | Permeability: links current to the magnetic field it makes in empty space. Per ampere squared, because the force between two wires grows with both currents. |
| $Z_0$ | 377 Ω | Impedance, $\mu_0 c$: the "resistance" empty space offers a radio wave |
| $\alpha$ | $7.30\times10^{-3}$, or 1/137 | Fine structure, $e^2/(4\pi\varepsilon_0\hbar c)$: how strongly charged particles and light affect each other. The units cancel. |

$c = 1/\sqrt{\mu_0\varepsilon_0}$, because light is an [[Physics and Math - Maxwell's Equations|electromagnetic wave]].

## Atomic

| Symbol | Value | What it is |
|---|---|---|
| $m_p$ | 0.938 GeV | Proton mass |
| $m_n$ | 0.940 GeV | Neutron mass |
| 1 eV | $1.60\times10^{-19}$ J | Electron volt: the energy an electron gains crossing 1 volt. Same digits as $e$, because a volt is 1 joule per coulomb. |
| 1 eV/c² | $1.78\times10^{-36}$ kg | The same energy as a mass |
| $e$ | $1.60\times10^{-19}$ C | Charge of a proton. An electron has $-e$. |
| $N_A$ | $6.02\times10^{23}$ per mole | Avogadro: particles in a mole. That many carbon-12 atoms (mass 12) weigh 12 g. |

**eV as a mass:** $E = mc^2$, so divide by $c^2$: $1.60\times10^{-19}/(3.00\times10^8)^2 = 1.78\times10^{-36}$ kg. Physicists drop the $c^2$, so the card gives masses in GeV (billions of eV).

## Test yourself

Light has a frequency of $5\times10^{14}$ Hz. How much energy is in one packet, in eV?

**Answer:** $hf = 3.3\times10^{-19}$ J. Divide by $1.60\times10^{-19}$: about 2 eV.

## Sources

- [Fundamental physical constants](https://www.physics.nist.gov/cuu/pdf/wall_2022.pdf), NIST (2022 values)
