---
tags: [explained, math]
updated: 2026-12-30
summary: Del and its four tools (gradient, divergence, curl and Laplacian)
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

## Where it's used in this vault

- [[Physics - Maxwell's Equations]]: electricity and magnetism, written as two divergences and two curls
- [[Engineering - Physics Equations]]: fluid flow and quantum waves, both with a Laplacian
- [[Statistics - Error Propagation]]: partial derivatives carry uncertainty into a result
- [[Math - Generalized Stokes Theorem]]: how divergence, curl and gradient inside a region add up to the field at its edge
- [[Math - Lagrange Multipliers]]: lining up gradients to find the best value under a constraint

## Sources

- [The directional derivative and the gradient](https://www-users.cse.umn.edu/~nykamp/m2374/readings/directderiv), University of Minnesota
- [Divergence and curl](https://openstax.org/books/calculus-volume-3/pages/6-5-divergence-and-curl), OpenStax
- [Curl as twice the turning rate](https://math.mit.edu/~jorloff/suppnotes/suppnotes02/v4.pdf), MIT
