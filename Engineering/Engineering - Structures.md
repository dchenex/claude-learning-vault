---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-27
summary: Stress, buckling, pressure and deflection, with worked examples.
written_by: ai
---
# Engineering - Structures

Explains this section of my card: [[Engineering#Structures|Structures]]. Part of [[Engineering - Overview]].

## Bending stress, $\sigma = My/I$

Bend a beam and one face stretches while the other squashes. Somewhere between is a layer that does neither, the neutral axis. Stress grows in a straight line from zero there to its maximum at the surface, which is what the triangle drawing on the card shows.

$I$ measures how far the material sits from that neutral axis. For a rectangle, $I = bh^3/12$. Height is cubed, so a plank on edge is far stiffer than the same plank lying flat. An I-beam works by putting most of its metal at the top and bottom, where the stress is.

## Euler buckling, $P = \pi^2EI/(KL)^2$

A slender column in compression fails by bowing sideways, often at a stress far below yield. Yield strength does not appear in the equation. A stronger alloy does not help, but a stiffer or fatter one does. $K$ depends on how the ends are held:

| Ends | $K$ (ideal) |
|---|---|
| Both pinned (the card's drawing) | 1 |
| Both fixed | 0.5 |
| One fixed, one pinned | 0.7 |
| One fixed, one free | 2 |

**Worked example:** a ½ inch diameter 6061 rod, 36 inches long, pinned at both ends. $I = \pi d^4/64 = 0.00307$ in⁴, so $P = \pi^2(9.9\times10^6)(0.00307)/36^2 \approx 230$ lbf. By yield alone it could carry 6,900 lbf. Buckling is 30 times more limiting.

## Thin-wall pressure, $\sigma = pr/t$ and $pr/2t$

Pressure tries to split a cylinder along its length (hoop stress) and to pull its ends off (axial stress). Hoop stress is twice as big, which is why an overcooked sausage splits lengthwise. The equations assume the wall is thin, roughly $r/t > 10$. The axial one needs closed ends.

## Cantilever tip deflection, $\delta = PL^3/3EI$

Length is cubed, so doubling the length makes the tip move 8 times as far. Stress only doubles. Long parts usually run into a stiffness limit before a strength limit.

**Worked example:** a 1 inch square 6061 bar, 24 inches long, with 50 lbf at the tip. $I = 1/12$ in⁴.

- Deflection: $50(24)^3/(3 \times 9.9\times10^6 \times 1/12) = 0.28$ in
- Stress at the wall: $My/I = (50\times24)(0.5)(12) = 7.2$ ksi, about a fifth of yield

The steel bar in [[Error Propagation]] is this same equation, run backwards to find $E$.

## Von Mises stress

Material test data comes from pulling a bar in one direction, but real parts are loaded in several at once. Von Mises combines them into one number to compare with yield. It works because ductile metals yield from being distorted, not from being squeezed evenly on all sides.

**Worked example:** a pressurized tube with 200 MPa hoop and 100 MPa axial gives $\sqrt{200^2 - 200\cdot100 + 100^2} = 173$ MPa. That is lower than the hoop stress alone, because the two pulls partly even out the distortion.

**Limits:** the card's form is for plane stress (thin parts and free surfaces), with $\sigma_1$ and $\sigma_2$ as principal stresses. Don't use it for brittle materials or for carbon fibre.
