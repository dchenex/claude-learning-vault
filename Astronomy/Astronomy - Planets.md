---
tags: [explained, astronomy, physics]
updated: 2026-12-30
summary: Size, gravity and year of the eight planets, what sets a planet's gravity and year, and how close a moon can orbit before it breaks up
written_by: ai
---
# Astronomy - Planets

## Planets

**Every number in the table is a multiple of Earth's:** diameter 12,756 km, gravity 9.8 m/s², year 365 days. Jupiter to Neptune have no solid surface, so their gravity is at the cloud tops.

![[planets-to-scale.png|650]]

| Planet | Diameter | Gravity | Year |
|---|---|---|---|
| Mercury | 0.38 | 0.38 | 0.24 |
| Venus | 0.95 | 0.91 | 0.62 |
| Earth | 1 | 1 | 1 |
| Mars | 0.53 | 0.38 | 1.9 |
| Jupiter | 11 | 2.4 | 12 |
| Saturn | 9.4 | 0.92 | 29 |
| Uranus | 4.0 | 0.89 | 84 |
| Neptune | 3.9 | 1.1 | 164 |

**Gravity** grows with mass, but on a wider planet you stand farther from the center. With everything as a multiple of Earth's, mass $M$ and radius $R$ give:

$$g = \frac{M}{R^2}$$

*Example:* Mars has 0.107 Earth masses and 0.53 of Earth's diameter, so 0.53 of its radius: $g = 0.107/0.53^2 = 0.38$.

Saturn, at 95 Earth masses, comes out at $95/9.4^2 = 1.08$, but the table says 0.92, because its fast spin offsets part of the pull.

**A year** depends only on distance from the Sun: farther out, the path is longer and the weaker pull means slower motion. This is Kepler's third law:

$$T^2 = \frac{4\pi^2a^3}{GM}$$

$T$ is the time for one orbit, $a$ the average distance, $G$ the gravitational constant and $M$ the mass being orbited, here the Sun. In Earth years and Earth distances it shrinks to $T = a^{3/2}$.

*Example:* Jupiter is 5.2 times as far out, so its year is $5.2^{3/2} = 11.9$ Earth years.

**Roche limit.** The planet pulls harder on a moon's near side than on its far side. Closer to the planet's center than $d$, that difference beats the moon's own gravity and the moon breaks up:

$$d = 2.4R\left(\frac{\rho_M}{\rho_m}\right)^{1/3}$$

![[roche-limit.png|600]]

$R$ is the planet's radius, $\rho_M$ its density and $\rho_m$ the moon's density. The 2.4 is worked out for a moon held together only by its gravity and stretched by the planet.

*Example:* Earth and our Moon have densities 5.51 and 3.34 g/cm³, so $d = 2.4\times6{,}371\times(5.51/3.34)^{1/3} = 18{,}000$ km. The Moon is safe at 384,000 km.

## Sources

- [Planetary fact sheet, ratio to Earth](https://nssdc.gsfc.nasa.gov/planetary/factsheet/planet_table_ratio.html), NASA
- [Roche limit](https://en.wikipedia.org/wiki/Roche_limit), Wikipedia
