---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-29
summary: How to check a part for bending, buckling, pressure and combined stress, with worked examples
written_by: ai
---
# Engineering - Structures

Explains part of my [[Engineering]] card (card 1, back). See also [[Engineering - Materials]].

## Structures

A part can fail by stress (it breaks or bends for good), deflection (it bends too far) or buckling (it bows sideways).

![[card-structures.png|600]]

In every formula, $\sigma$ is stress, $L$ length, $P$ load, and $E$ the material's stiffness. $I$, the second moment of area, is the shape's stiffness, in in⁴. Area far from the middle counts most. All hold only below yield.

The examples use a 1 in square bar of 6061 aluminum: $E = 9.9$ Msi ($9.9\times10^6$ psi), yield 35 ksi, $I = 1/12 = 0.0833\ \text{in}^4$.

### Bending stress

$$\sigma = \frac{My}{I} \qquad I_\text{rectangle} = \frac{bh^3}{12} \qquad I_\text{round bar} = \frac{\pi d^4}{64}$$

$M$ is the bending moment (force times distance). One face stretches, the other squashes, and stress is zero at the neutral axis between them. $y$ is the distance from it, so stress peaks at the surface.

$h$ is the side in line with the load, $b$ the other side, $d$ the diameter. Height is cubed, so a 2 × 8 in plank is 16 times as stiff on edge as flat.

### Euler buckling

$$P = \frac{\pi^2EI}{(KL)^2}$$

The load at which a slender column suddenly bows sideways, in its weakest direction, so use the smallest $I$. Yield isn't in the formula, so a stronger alloy doesn't help.

$KL$ is the length of the pinned column it acts like:

| Ends | $K$ | Load, compared with pinned |
|---|---|---|
| Both pinned (free to turn) | 1 | 1 |
| Both fixed (can't turn) | 0.5 | 4 times |
| One fixed, one pinned | 0.7 | 2 times |
| One fixed, one free (a flagpole) | 2 | 1/4 |

*Example:* 48 in long and pinned, the bar buckles at $\pi^2 \times 9.9\times10^6 \times 0.0833 / 48^2 \approx 3{,}500$ lbf. Squashing it to yield takes $35{,}000\ \text{psi} \times 1\ \text{in}^2 = 35{,}000$ lbf. The smaller number decides, which in a short column is yield.

### Thin-wall pressure

$$\sigma_\text{hoop} = \frac{pr}{t} \qquad \sigma_\text{axial} = \frac{pr}{2t}$$

$p$ is the pressure inside, $r$ the radius, $t$ the wall thickness. Hoop stress runs around the pipe, axial stress along it if the ends are closed. Valid when $r/t$ is above about 10.

**Why hoop is double:** imagine cutting the pipe, and divide the pressure force by the wall that holds it.

- **Lengthwise,** per inch of pipe: pressure on a width $2r$, held by two walls. $2rp/2t = pr/t$.
- **Across:** pressure on a circle, held by a ring. $\pi r^2p/2\pi rt = pr/2t$.

So pipes split along their length.

### Cantilever

$$\delta = \frac{PL^3}{3EI}$$

A beam fixed at one end, with the load at the tip, which moves by $\delta$. Double the length and it moves 8 times as far.

*Example:* the bar, 24 in long with 50 lbf at the tip, moves $50\times24^3/(3\times9.9\times10^6\times0.0833) = 0.28$ in. Stress is highest at the wall, where $M = PL = 1{,}200$ lbf in. So $\sigma = 1{,}200\times0.5/0.0833 = 7{,}200$ psi, about a fifth of yield.

See [[Statistics - Error Propagation]] for a measured cantilever.

### Von Mises stress

$$\sigma_v = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}$$

Turns stresses in two directions into one to compare with yield. $\sigma_1$ and $\sigma_2$ are the principal stresses: the largest and smallest pulls along the surface. In a plain pipe they are hoop and axial. A push is negative.

**Why the minus term:** metal yields when its layers slide, and differences in stress drive sliding. With 200 MPa one way, a 100 MPa pull at right angles gives 173 MPa, a little safer than 200 alone. A 100 MPa push gives 265 MPa.

Use it for metals that bend before they break, in plane stress: none through the thickness, as in thin walls.

## Test yourself

1. The 48 in bar from the buckling example must carry 10,000 lbf. Which helps: switching to 7075, or fixing both ends so they can't turn?
2. A pipe with closed ends holds 2 MPa, with a 100 mm radius and 4 mm wall. Find the hoop and von Mises stress.

**Answers**

1. Fixing the ends: $4\times3{,}500 = 14{,}000$ lbf. 7075 is stronger but only 4% stiffer, so it would still buckle under 4,000 lbf.
2. Hoop $2\times100/4 = 50$ MPa, axial 25 MPa, von Mises 43 MPa

## Sources

- [Thin-walled pressure vessels](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/13%3A_Thin-Walled_Pressure_Vessels) and [columns](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/15%3A_Columns), LibreTexts
- [Von Mises yield criterion](https://en.wikipedia.org/wiki/Von_Mises_yield_criterion), Wikipedia
