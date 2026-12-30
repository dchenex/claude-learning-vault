---
tags: [explained, math]
updated: 2026-12-30
summary: Del and its four tools (gradient, divergence, curl and Laplacian), and the one idea behind the big theorems
written_by: ai
---
# Math - Vector Calculus

**Vector calculus is derivatives and integrals for fields, which are things spread through space.** A **scalar field** has a number at every point, like temperature. A **vector field** has an arrow at every point, like wind.

| Tool | Symbol | What it tells you | Takes → gives |
|---|---|---|---|
| [[#Partial derivatives\|Partial derivative]] | $\dfrac{\partial f}{\partial x}$ | Rate of change when only $x$ moves | scalar field → scalar field |
| [[#Del]] | $\nabla$ | The arrow of derivatives that builds the four tools below | |
| [[#Gradient]] | $\nabla f$ | Which way is steepest uphill, and how steep | scalar field → vector field |
| [[#Divergence]] | $\nabla\cdot\mathbf{F}$ | How much flows out of a point | vector field → scalar field |
| [[#Curl]] | $\nabla\times\mathbf{F}$ | How much it swirls around a point | vector field → vector field |
| [[#Laplacian]] | $\nabla^2 f$ | How a point compares with its surroundings | scalar field → scalar field |

Here are three vector fields, drawn as flowing water:

![[calculus-divergence-and-curl.png|800]]

The yellow cross is a tiny paddle wheel dropped into the water, and the yellow arrow is the way it spins.

## Partial derivatives

**A partial derivative, $\frac{\partial f}{\partial x}$, is the rate of change of $f$ when only $x$ moves and everything else stays constant.** For $f = x^2y$, treat $y$ as a number to get $\frac{\partial f}{\partial x} = 2xy$, and treat $x$ as a number to get $\frac{\partial f}{\partial y} = x^2$.

## Del

**Del, $\nabla$ (also called nabla), is an arrow made of derivatives, waiting for something to act on:**

$$\nabla = \left(\frac{\partial}{\partial x},\ \frac{\partial}{\partial y},\ \frac{\partial}{\partial z}\right)$$

**The trick is to treat del like an ordinary arrow.** Multiply a scalar field by it, and you get the gradient. Its dot product with a vector field is the divergence, and its cross product is the curl.

## Gradient

**The gradient is an arrow that points steepest uphill. Its length is the slope in that direction.**

$$\nabla f = \left(\frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y},\ \frac{\partial f}{\partial z}\right)$$

*Example:* a hill has height $f = 100 - 0.01x^2 - 0.02y^2$, with $x$ meters east and $y$ meters north of the top. So $\nabla f = (-0.02x, -0.04y)$. At 30 m east and 10 m north, that is $(-0.6, -0.4)$: steepest uphill is west and a bit south, with a slope of $\sqrt{0.6^2 + 0.4^2} = 0.72$, or 72 cm up per meter across.

Each ring below is a contour line, joining points of equal height, and the arrows are gradients:

![[calculus-gradient.png|520]]

- **Slope in any other direction:** $\nabla f\cdot\mathbf{u}$, where $\mathbf{u}$ is an arrow of length 1. This is a [[Math - Linear Algebra#Dot product|dot product]]: multiply matching parts and add them. Due north is $(0, 1)$, so the slope is $-0.4$.
- **Along a contour line** the slope is 0. A zero dot product means a right angle, so the gradient always crosses contours at a right angle.
- **Going downhill, $-\nabla f$,** is how heat flows (hot to cold) and how neural networks learn (step toward less error).

## Divergence

**Divergence is the net flow out of a tiny box around a point, per unit of volume.** Positive is a source, like a tap. Negative is a drain. Zero means that what flows in flows out.

As a dot product, with $\mathbf{F} = (F_x, F_y, F_z)$:

$$\nabla\cdot\mathbf{F} = \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}$$

*Example:* in the left picture at the top, $\mathbf{F} = (x, y)$, so the divergence is $1 + 1 = 2$ everywhere. In the other two, neither part changes along its own direction, so it is 0.

## Curl

**Curl is how a tiny paddle wheel would spin if you dropped it in.** It points along the wheel's axle: curl your right hand's fingers with the spin, and your thumb gives the direction. Its length is twice the wheel's turning rate in radians per second.

A cross product pairs parts that don't match. The $x$ part of $\mathbf{a}\times\mathbf{b}$ is $a_yb_z - a_zb_y$, and for the next part you step every letter along, $x \to y \to z \to x$. With del as $\mathbf{a}$:

$$\nabla\times\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right)$$

In a flat flow the axle points straight out of the page, so only the last part is left, and one number is enough: positive for counterclockwise, negative for clockwise.

*Example:* in the middle picture, $\mathbf{F} = (-y, x)$, so the curl is $1 - (-1) = 2$. In the right one, $\mathbf{F} = (y, 0)$, so it is $0 - 1 = -1$.

**Straight flow can still have curl.** In the right picture nothing goes in circles, but the water pushes the top of the wheel right and the bottom left, so the wheel turns clockwise.

## Laplacian

**The Laplacian, $\nabla^2 f$, is the divergence of the gradient. It is positive where a point is lower than the average around it, and negative where it is higher.**

$$\nabla^2 f = \nabla\cdot\nabla f = \frac{\partial^2f}{\partial x^2} + \frac{\partial^2f}{\partial y^2} + \frac{\partial^2f}{\partial z^2}$$

Heat follows it: a spot cooler than its surroundings warms up.

## Rules for combining del

**Unlike in an ordinary dot product, order matters.** $\nabla\cdot\mathbf{F}$ is a number at each point, but $\mathbf{F}\cdot\nabla$ is still waiting for something to act on.

**Two combinations are always zero,** for any smooth field:

- **$\nabla\times(\nabla f) = \mathbf{0}$:** a gradient never swirls. If it did, you could walk uphill all the way around a loop and end where you started.
- **$\nabla\cdot(\nabla\times\mathbf{F}) = 0$:** a curl has no sources or drains.

## One theorem, five versions

**The big theorems of calculus are all the same idea: add up a derivative over a region, and you get the field itself at the region's edge.** Only the kind of region changes, starting with the fundamental theorem of calculus, where the region is a line and its edge is two points.

| Theorem | Region → its edge | Derivative inside = field at the edge |
|---|---|---|
| Fundamental theorem | Straight line → its two ends | $\displaystyle\int_a^b f'\,dx = f(b) - f(a)$ |
| Gradient theorem | Curved path → its two ends | $\displaystyle\int_C \nabla f\cdot d\mathbf{r} = f(\text{end}) - f(\text{start})$ |
| Green's theorem | Flat area → the loop around it | $\displaystyle\iint_A \left(\frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right)dA = \oint_C \mathbf{F}\cdot d\mathbf{r}$ |
| Stokes' theorem | Curved surface → its rim | $\displaystyle\iint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S} = \oint_C \mathbf{F}\cdot d\mathbf{r}$ |
| Divergence theorem | Volume → its skin | $\displaystyle\iiint_V \nabla\cdot\mathbf{F}\,dV = \iint_S \mathbf{F}\cdot d\mathbf{S}$ |

In words: slope adds up to the height gained, swirl to the flow around the rim, and sources to the flow out through the skin. Green's theorem is Stokes' theorem on a flat surface.

The single theorem behind all five is called the **generalized Stokes theorem**.

**Why it works:** cut the region into tiny pieces, and everything inside cancels. Along a line, the end of each step is the start of the next, so only the first and last points are left. In a volume, flow out of one cell is flow into its neighbor. Swirl cancels along the sides that cells share.

**Reading the symbols:** $\int$ adds up along a line, $\iint$ over an area and $\iiint$ over a volume.

- **$\int_C \mathbf{F}\cdot d\mathbf{r}$ (line integral):** step along path $C$, adding up how much of $\mathbf{F}$ points along each step $d\mathbf{r}$. If $\mathbf{F}$ is a force, this is the work it does. $\oint$ means the path is a closed loop.
- **$\iint_S \mathbf{F}\cdot d\mathbf{S}$ (flux):** how much of $\mathbf{F}$ passes through surface $S$. $d\mathbf{S}$ is an arrow at a right angle to the surface, as long as a tiny patch's area.

**Which way is positive:** for the divergence theorem, $d\mathbf{S}$ points outward. For Stokes, curl your right hand's fingers the way you go around the rim, and your thumb gives the direction of $d\mathbf{S}$. For Green, go counterclockwise.

*Example (Green):* take the middle picture at the top, $\mathbf{F} = (-y, x)$, and a circle of radius $R$.

- **Inside:** curl × area is $2\times\pi R^2 = 2\pi R^2$.
- **Edge:** the flow runs along the circle at speed $R$, so speed × length is $R\times2\pi R = 2\pi R^2$.

## Chain rule for several variables

**When several inputs move at once, each adds its own share: the slope in that direction × how fast it moves.**

$$\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$$

$t$ is time. This is $\nabla f$ dotted with your velocity.

*Example:* on the hill from [[#Gradient]], at the spot where $\nabla f = (-0.6, -0.4)$, walk west at 1 m/s while drifting north at 0.5 m/s. You climb at $(-0.6)(-1) + (-0.4)(0.5) = 0.4$ m/s.

**For longer chains, multiply along each path from input to output, then add up the paths.** Neural networks get their gradients this way: working back from the error, layer by layer, gives its slope for every weight in one pass (**backpropagation**).

**Vanishing gradient:** in a deep network, those multiplied slopes can shrink to almost nothing. If each layer's slope is $\frac12$, 20 layers leave $\left(\frac12\right)^{20}$, about a millionth, so the early layers barely learn. More in [[Computation - Machine Learning#Vanishing gradient|Machine Learning]].

## Peaks, dips and saddles

**Solve $\nabla f = 0$ for the flat spots, then use the second derivatives to tell them apart.** For two variables:

$$D = f_{xx}f_{yy} - (f_{xy})^2$$

$f_{xx}$ is $f$ differentiated by $x$ twice, and $f_{xy}$ by $x$ and then $y$. $D$ is the [[Math - Linear Algebra#Determinant|determinant]] of the matrix of second derivatives, called the Hessian.

| $D$ | $f_{xx}$ | The flat spot is a |
|---|---|---|
| Positive | Negative | Peak |
| Positive | Positive | Dip |
| Negative | Any | Saddle: up one way, down another |
| 0 | Any | Can't tell from this test |

*Example:* the same hill, $f = 100 - 0.01x^2 - 0.02y^2$, has $f_{xx} = -0.02$, $f_{yy} = -0.04$ and $f_{xy} = 0$, so $D = 0.0008$. That is positive, and $f_{xx}$ is negative: a peak.

A peak or dip here only beats the points around it. A higher or lower one may be elsewhere.

## Where it's used in this vault

- [[Physics - Maxwell's Equations]]: electricity and magnetism, written as two divergences and two curls
- [[Engineering - Physics Equations]]: fluid flow and quantum waves, both with a Laplacian
- [[Statistics - Error Propagation]]: partial derivatives carry uncertainty into a result
- [[Math - Lagrange Multipliers]]: lining up gradients to find the best value under a constraint

## Sources

- [The fundamental theorem of calculus](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus), OpenStax
- [The directional derivative and the gradient](https://www-users.cse.umn.edu/~nykamp/m2374/readings/directderiv), University of Minnesota
- [Peaks, dips and saddles](https://openstax.org/books/calculus-volume-3/pages/4-7-maxima-minima-problems), OpenStax
- [Backpropagation calculus](https://3blue1brown.com/lessons/backpropagation-calculus), 3Blue1Brown
- [The vanishing gradient problem](https://eng.libretexts.org/Bookshelves/Computer_Science/Applied_Programming/Neural_Networks_and_Deep_Learning_\(Nielsen\)/05%3A_Why_are_deep_neural_networks_hard_to_train/5.01%3A_The_vanishing_gradient_problem), Nielsen
- [Divergence and curl](https://openstax.org/books/calculus-volume-3/pages/6-5-divergence-and-curl) and [the theorems](https://openstax.org/books/calculus-volume-3/pages/6-key-equations), OpenStax
- [Curl as twice the turning rate](https://math.mit.edu/~jorloff/suppnotes/suppnotes02/v4.pdf), MIT
- [Generalized Stokes theorem](https://en.wikipedia.org/wiki/Generalized_Stokes_theorem), Wikipedia
