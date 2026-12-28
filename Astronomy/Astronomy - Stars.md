---
tags: [reference-card, explained, astronomy, physics]
updated: 2026-12-28
summary: Reading the H-R diagram, how stars live and die, and the equations for their size, color and end state
written_by: ai
---
# Astronomy - Stars

Explains part of my [[Astronomy]] card (card 3, front).

## Stars (H-R diagram)

**Each dot is a star, and where it sits tells you its life stage.** Up is brighter (total power, Sun = 1). Left is hotter (surface temperature). A cool surface gives little light per square meter, so a cool but bright star, upper right, must be huge.

| Region | What is happening |
|---|---|
| Main sequence | Fusing hydrogen in the core, as most stars are. Heavy stars are top left, light ones bottom right. In order: Sirius, the Sun, Proxima. |
| Giants | Core hydrogen used up. The outside swells and cools. |
| Supergiants | Heavy stars after the main sequence, hot (Rigel) to cool (Betelgeuse), with Polaris between |
| White dwarfs | The bare core left when the outer layers drift off (Sirius B). Hot, but dim because it is only Earth-sized. |

**O B A F G K M** runs from hot to cool: O is above 30,000 K, the Sun is a G near 5,800 K, and M is below about 3,900 K.

**Heavy stars die young.** Ten Suns of mass is 10 times the fuel, burned thousands of times faster, because the extra weight makes the core hotter. That gives tens of millions of years, against 10 billion for the Sun.

## Stellar evolution

**Starting mass picks the path.** All start in a nebula, a gas cloud that gravity pulls together until fusion starts.

| Starting mass | After the main sequence |
|---|---|
| Below about 0.5 Suns | Should end as a white dwarf too. None has yet, because they burn for longer than the universe's age. |
| About 0.5 to 8 Suns | Red giant → white dwarf, which no longer fuses and slowly cools |
| About 8 to 20 Suns | Supergiant → supernova → neutron star |
| Heavier (the 20 is uncertain) | Supergiant → supernova → black hole |

- **Supernova:** energy from fusion holds a star up, but fusing iron uses energy. So an iron core collapses, and the outer star is blasted away.
- **Neutron star:** the collapsed core, more than a Sun's mass in a ball about 20 km across
- **Pulsar:** a spinning neutron star whose beam sweeps past us like a lighthouse
- **Black hole:** a collapsed core over roughly 2 to 3 Suns, too heavy for anything to hold up

## Star equations

$G$, $c$, $\hbar$, $k$ and $\sigma$ are in [[Physics and Math - Constants]].

**Stefan–Boltzmann, star brightness.** Power $L$ is surface area ($4\pi R^2$ for radius $R$) times power per square meter ($\sigma T^4$ for surface temperature $T$):

$$L = 4\pi R^2\sigma T^4$$

With $L$, $R$ and $T$ as multiples of the Sun's, the constants drop out: $L = R^2T^4$. So brightness and temperature give size, $R = \sqrt{L}/T^2$.

*Example:* Rigel gives off 120,000 Suns of power at 12,100 K, 2.1 times the Sun's temperature. Its radius is $\sqrt{120{,}000}/2.1^2 = 79$ Suns.

**Wien's law, star color.** The hotter a star, the shorter its brightest wavelength $\lambda$, so the bluer it looks:

$$\lambda T = 2.9\ \text{mm·K}$$

*Example:* for the Sun, $2.9/5{,}772 = 0.00050$ mm, or 500 nm, in the middle of visible light.

**Chandrasekhar limit.** The heaviest a white dwarf can be. No two of its electrons can be in the same state, so they resist being squeezed together, but past 1.4 Suns gravity wins:

$$M = \frac{3.1\,(\hbar c/G)^{3/2}}{(\mu_e m_H)^2} = 1.4\ \text{Suns}$$

$\mu_e$ is the number of protons and neutrons per electron, about 2. $m_H$ is the mass of a hydrogen atom. The 3.1 comes from how density falls from center to surface.

**Schwarzschild radius.** Squeeze mass $M$ inside this radius and not even light escapes. For the Sun it is 3 km.

$$r_s = \frac{2GM}{c^2}$$

**Hawking temperature.** Quantum theory predicts a faint glow from just outside that radius, colder for heavier holes:

$$T = \frac{\hbar c^3}{8\pi GMk}$$

For one Sun of mass it is $6\times10^{-8}$ K, far too faint to have been detected.

## Test yourself

A star has the Sun's surface temperature but gives off 100 times its power. How big is it, and which region of the diagram is it in?

**Answer:** $R = \sqrt{100}/1^2 = 10$ Suns. It is bright for its temperature, so it is a giant.

## Sources

- [Rigel](https://www.star-facts.com/rigel/): power and temperature
