---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-27
summary: Will it break, bend or buckle, and what to make it from
written_by: ai
---
# Engineering - Structures and Materials

Explains my [[Engineering]] card (card 1, back). See also [[Engineering - Physics and Units]].

$\sigma$ is stress (force per area), $E$ is the material's stiffness, $L$ is length and $P$ is load.

## Structures

**Bending stress.** One face stretches and the other squashes. Stress is zero at the neutral axis between them and largest at the surface. $M$ is the bending moment (force times distance), $y$ the distance from the neutral axis, $b$ the width and $h$ the height.

$$\sigma = \frac{My}{I} \qquad I_\text{rectangle} = \frac{bh^3}{12}$$

$I$ measures how far the material sits from the axis. Height is cubed, so a plank on edge is much stiffer than one lying flat.

**Euler buckling.** A slender column bows sideways at load $P$, often far below yield.

$$P = \frac{\pi^2EI}{(KL)^2}$$

Yield strength is not in it, so a stronger alloy doesn't help. A thicker or shorter column does. $K$ depends on the ends: 1 both pinned, 0.5 both fixed, 0.7 fixed and pinned, 2 fixed and free.

**Thin-wall pressure.** $p$ is the pressure inside, $r$ the radius and $t$ the wall thickness. Hoop stress runs around the pipe, axial along it. Valid when $r/t$ is above about 10, with closed ends for the axial case.

$$\sigma_\text{hoop} = \frac{pr}{t} \qquad \sigma_\text{axial} = \frac{pr}{2t}$$

Hoop stress is double, so pipes split along their length.

**Cantilever.** A beam fixed at one end, with the load at the tip, which moves by $\delta$. Double the length and the tip moves 8 times as far, but stress only doubles. Long parts usually hit a stiffness limit first.

$$\delta = \frac{PL^3}{3EI}$$

*Example:* a 1 in square 6061 bar, 24 in long, with 50 lbf at the tip, moves 0.28 in. Its stress is 7.2 ksi, a fifth of yield.

**Von Mises stress** turns stresses in several directions into one number to compare with yield. $\sigma_1$ and $\sigma_2$ are the principal stresses: the largest and smallest direct stresses within the surface at that point. Use it for ductile metals, not carbon fiber or brittle materials.

$$\sigma_v = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}$$

*Example:* 200 MPa hoop and 100 MPa axial give 173 MPa.

## Materials (typical)

- **$\rho$, density:** weight for its size
- **$E$, modulus:** stiffness. It hardly changes between alloys of the same metal, so a stronger aluminum won't fix a part that bends too much.
- **Yield:** stress where it bends permanently
- **Ultimate:** the most stress it can take

| Material | What the name means | Why choose it |
|---|---|---|
| Al 6061-T6 | Magnesium–silicon alloy, heat treated | Cheap, easy to machine and weld |
| Al 7075-T6 | Zinc alloy, heat treated | Twice the strength, hard to weld |
| CFRP quasi | Carbon fiber layered at 0°, ±45°, 90° | Lightest. It snaps without yielding, hence the dash. |
| Ti-6Al-4V | 6% aluminum, 4% vanadium | Strong, light, resists heat and corrosion |
| 304L, half hard | Low-carbon stainless, cold rolled | Resists corrosion |
| 17-4 PH, H1025 | 17% chromium, 4% nickel, hardened at 1025 °F | Strong stainless |
| Inconel 718, aged | Nickel alloy, heat treated | Stays strong when very hot |

**Stiffness for weight.** Every metal here has almost the same $E/\rho$, about $100\times10^6$ in. Carbon fiber has 147. Swapping metals won't make a rod in tension stiffer for its weight.

**Check your stock.** The card's 6061 values are guaranteed minimums. Typical is nearer 39 / 45 ksi.

## Test yourself

1. A cantilever sags 8 mm. You halve its length. What is the new sag?
2. A thin column buckles. Will switching from 6061 to 7075 fix it?

## Answers

1. 1 mm, since $(1/2)^3 = 1/8$
2. No. $E$ rises only 4%, from 9.9 to 10.3 Msi.

## Sources

- [Aluminum Association, property limits](https://www.aluminum.org/sites/default/files/2022-12/Table_11.1.pdf)
- [6061 alloy, typical values](https://en.wikipedia.org/wiki/6061)
