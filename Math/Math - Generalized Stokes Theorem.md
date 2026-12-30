---
tags: [explained, math]
updated: 2026-12-30
summary: Why the fundamental theorem of calculus and the gradient, Green's, Stokes' and divergence theorems are one idea
written_by: ai
---
# Math - Generalized Stokes Theorem

**The big theorems of calculus are five versions of one theorem: add up a derivative over a region, and you get the field itself at the region's edge.** Only the kind of region changes, starting with the fundamental theorem of calculus, where the region is a line and its edge is two points.

| Theorem | Region → its edge | Derivative inside = field at the edge |
|---|---|---|
| Fundamental theorem | Straight line → its two ends | $\displaystyle\int_a^b f'\,dx = f(b) - f(a)$ |
| Gradient theorem | Curved path → its two ends | $\displaystyle\int_C \nabla f\cdot d\mathbf{r} = f(\text{end}) - f(\text{start})$ |
| Green's theorem | Flat area → the loop around it | $\displaystyle\iint_A \left(\frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right)dA = \oint_C \mathbf{F}\cdot d\mathbf{r}$ |
| Stokes' theorem | Curved surface → its rim | $\displaystyle\iint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S} = \oint_C \mathbf{F}\cdot d\mathbf{r}$ |
| Divergence theorem | Volume → its skin | $\displaystyle\iiint_V \nabla\cdot\mathbf{F}\,dV = \iint_S \mathbf{F}\cdot d\mathbf{S}$ |

The derivatives are the [[Math - Vector Calculus#Gradient|gradient]] ($\nabla f$), [[Math - Vector Calculus#Curl|curl]] ($\nabla\times\mathbf{F}$) and [[Math - Vector Calculus#Divergence|divergence]] ($\nabla\cdot\mathbf{F}$). In words: slope adds up to the height gained, swirl to the flow around the rim, and sources to the flow out through the skin. Green's theorem is Stokes' theorem on a flat surface.

**Why it works:** cut the region into tiny pieces, and everything inside cancels. Along a line, the end of each step is the start of the next, so only the first and last points are left. In a volume, flow out of one cell is flow into its neighbor. Swirl cancels along the sides that cells share.

**Reading the symbols:** $\int$ adds up along a line, $\iint$ over an area and $\iiint$ over a volume.

- **$\int_C \mathbf{F}\cdot d\mathbf{r}$ (line integral):** step along path $C$, adding up how much of $\mathbf{F}$ points along each step $d\mathbf{r}$. If $\mathbf{F}$ is a force, this is the work it does. $\oint$ means the path is a closed loop.
- **$\iint_S \mathbf{F}\cdot d\mathbf{S}$ (flux):** how much of $\mathbf{F}$ passes through surface $S$. $d\mathbf{S}$ is an arrow at a right angle to the surface, as long as a tiny patch's area.

**Which way is positive:** for the divergence theorem, $d\mathbf{S}$ points outward. For Stokes, curl your right hand's fingers the way you go around the rim, and your thumb gives the direction of $d\mathbf{S}$. For Green, go counterclockwise.

*Example (Green):* take the turning flow $\mathbf{F} = (-y, x)$, whose [[Math - Vector Calculus#Curl|curl]] is 2 everywhere, and a circle of radius $R$.

- **Inside:** curl × area is $2\times\pi R^2 = 2\pi R^2$.
- **Edge:** the flow runs along the circle at speed $R$, so speed × length is $R\times2\pi R = 2\pi R^2$.

## Sources

- [Generalized Stokes theorem](https://en.wikipedia.org/wiki/Generalized_Stokes_theorem), Wikipedia
- [The fundamental theorem of calculus](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus), OpenStax
- [Green's, Stokes' and the divergence theorem](https://openstax.org/books/calculus-volume-3/pages/6-key-equations), OpenStax
