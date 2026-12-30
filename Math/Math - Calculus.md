---
tags: [explained, math]
updated: 2026-12-30
summary: Derivatives and integrals, then the same ideas in 3D, with gradient, divergence, curl and the one idea behind the big theorems
written_by: ai
---
# Math - Calculus

**Calculus answers two questions: how fast is something changing (the derivative), and how much has it added up to (the integral). Each undoes the other.** Vector calculus asks the same questions about things spread through space, such as temperature or wind. One symbol, [[#Del|del]] ($\nabla$), ties its tools together.

| Tool | Symbol | What it tells you | Takes → gives |
|---|---|---|---|
| [[#Derivatives\|Derivative]] | $\dfrac{df}{dx}$ or $f'(x)$ | Rate of change | function → function |
| [[#Integrals\|Integral]] | $\displaystyle\int_a^b f\,dx$ | Running total from $a$ to $b$ | function → number |
| [[#Partial derivatives\|Partial derivative]] | $\dfrac{\partial f}{\partial x}$ | Rate of change when only $x$ moves | scalar field → scalar field |
| [[#Gradient\|Gradient]] | $\nabla f$ | Which way is steepest uphill, and how steep | scalar field → vector field |
| [[#Divergence\|Divergence]] | $\nabla\cdot\mathbf{F}$ | How much flows out of a point | vector field → scalar field |
| [[#Curl\|Curl]] | $\nabla\times\mathbf{F}$ | How much it swirls around a point | vector field → vector field |
| [[#Laplacian\|Laplacian]] | $\nabla^2 f$ | How a point compares with its surroundings | scalar field → scalar field |

A **scalar field** has a number at every point, like temperature. A **vector field** has an arrow at every point, like wind.

## One variable

### Limits

**A limit is the value a function closes in on, even if it never gets there.** At $x = 0$, $\frac{\sin x}{x}$ is $\frac00$, which has no value. But at $x = 0.1$ it is 0.998 and at $x = 0.01$ it is 0.99998, so

$$\lim_{x\to0}\frac{\sin x}{x} = 1$$

Limits make both big ideas exact: a slope over a step that shrinks to 0, and a sum of strips whose width shrinks to 0.

### Derivatives

**The derivative is the slope of the curve at one point:** rise over run, as the run $h$ shrinks to 0.

$$f'(x) = \lim_{h\to0}\frac{f(x+h) - f(x)}{h}$$

*Example:* a car has gone $x = t^2$ meters after $t$ seconds. Its speed is the derivative:

$$\frac{(t+h)^2 - t^2}{h} = \frac{2th + h^2}{h} = 2t + h \;\to\; 2t$$

At 3 seconds it is doing 6 m/s.

![[calculus-slope-and-area.png|700]]

**The second derivative, $f''$,** is the rate of change of the rate of change. Here it is the acceleration, 2 m/s².

**To find a peak or a dip, solve $f' = 0$.** The curve is flat there. $f'' < 0$ means a peak and $f'' > 0$ a dip. If $f'' = 0$, check the slope on either side: if its sign doesn't change, it is neither, like $x^3$ at 0.

### Integrals

**The integral is the area under the curve:** cut it into thin strips, each $f(x)$ tall and $dx$ wide, and add them up. Area below the axis counts as negative.

**The fundamental theorem of calculus** saves you from adding strips. If $F$ is any function whose derivative is $f$, then

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

*Example:* the car's speed is $2t$, and $t^2$ has derivative $2t$. So in the first 3 seconds it goes $\int_0^3 2t\,dt = 3^2 - 0^2 = 9$ meters.

**Why it works:** speed × a moment of time is the distance gone in that moment. Add up every moment, and you have the change in position.

An integral with no limits, $\int f\,dx = F(x) + C$, means every function whose derivative is $f$. The constant $C$ is there because adding a constant doesn't change a slope.

### Table of derivatives and integrals

Read left to right to differentiate, and right to left to integrate (then add $C$).

| Function | Derivative |
|---|---|
| $x^n$ | $nx^{n-1}$ |
| $\dfrac{x^{n+1}}{n+1}$, for $n \ne -1$ | $x^n$ |
| $\ln\lvert x\rvert$ | $1/x$ |
| $e^{kx}$ | $ke^{kx}$ |
| $a^x$, for $a > 0$ | $a^x\ln a$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $\tan x$ | $1/\cos^2x$ |
| $\arcsin x$ | $1/\sqrt{1-x^2}$ |
| $\arctan x$ | $1/(1+x^2)$ |

The trig rows need [[Math - Unit Circle and Euler's Identity#Unit circle|radians]].

### Rules for combining functions

| Rule | Formula | Example |
|---|---|---|
| Sums and constants | $(af + bg)' = af' + bg'$, for constants $a$ and $b$ | $(3x^2 + 5x)' = 6x + 5$ |
| Product | $(fg)' = f'g + fg'$ | $(x\sin x)' = \sin x + x\cos x$ |
| Quotient | $\left(\dfrac fg\right)' = \dfrac{f'g - fg'}{g^2}$ | $\left(\dfrac{x}{x+1}\right)' = \dfrac{1}{(x+1)^2}$ |
| Chain (a function inside another) | $f(g(x))' = f'(g(x))\,g'(x)$ | $(\sin x^2)' = \cos(x^2)\cdot2x$ |
| Substitution (chain rule backward) | $\displaystyle\int f(g(x))\,g'(x)\,dx = \int f(u)\,du$, with $u = g(x)$ | $\displaystyle\int 2x\cos(x^2)\,dx = \sin(x^2) + C$ |
| By parts (product rule backward) | $\displaystyle\int fg'\,dx = fg - \int f'g\,dx$ | $\displaystyle\int xe^x\,dx = xe^x - e^x + C$ |

**Why the chain rule multiplies:** if $u$ changes 3 times as fast as $x$, and $y$ changes 2 times as fast as $u$, then $y$ changes 6 times as fast as $x$.

## Several variables

### Partial derivatives

**Move one variable and treat the rest as constants.** For a hill of height $f = 100 - 0.01x^2 - 0.02y^2$, with $x$ meters east and $y$ meters north of the top:

$$\frac{\partial f}{\partial x} = -0.02x \qquad \frac{\partial f}{\partial y} = -0.04y$$

### Gradient

**The gradient collects the partial derivatives into an arrow that points steepest uphill. Its length is the slope in that direction.**

$$\nabla f = \left(\frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y},\ \frac{\partial f}{\partial z}\right)$$

*Example:* 30 m east and 10 m north of the top, $\nabla f = (-0.6, -0.4)$. So steepest uphill is west and a bit south, with a slope of $\sqrt{0.6^2 + 0.4^2} = 0.72$: 72 cm up per meter across.

![[calculus-gradient.png|520]]

- **Slope in any other direction:** $\nabla f\cdot\mathbf{u}$, where $\mathbf{u}$ is an arrow of length 1. The [[Math - Linear Algebra#Dot product|dot product]] multiplies matching parts and adds them. Due north is $(0, 1)$, so the slope is $-0.4$.
- **Along a contour line** the height doesn't change, so the gradient always crosses contours at a right angle.
- **At a peak, dip or saddle** (a mountain pass), $\nabla f = 0$. [[#Peaks, dips and saddles|How to tell which]].
- **Going downhill, $-\nabla f$,** is how heat flows (hot to cold) and how neural networks learn (step toward less error).

### Chain rule for several variables

**When several inputs move at once, each adds its own share: the slope in that direction × how fast it moves.**

$$\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$$

*Example:* from the same spot on the hill, walk west at 1 m/s while drifting north at 0.5 m/s. You climb at $(-0.6)(-1) + (-0.4)(0.5) = 0.4$ m/s.

**For longer chains, multiply along each path from input to output, then add up the paths.** Neural networks get their gradients this way: working back from the error, layer by layer, gives its slope for every weight in one pass (**backpropagation**).

**Vanishing gradient:** in a deep network, those multiplied slopes can shrink to almost nothing. If each layer's slope is $\frac12$, 20 layers leave $\left(\frac12\right)^{20}$, about a millionth, so the early layers barely learn. **Skip connections** help by adding a layer's input $x$ to its output $g(x)$. The slope of $x + g(x)$ is $1 + g'(x)$, and that 1 is a path straight back that doesn't shrink.

### Peaks, dips and saddles

**Solve $\nabla f = 0$ for the flat spots, then use the second derivatives to tell them apart.** For two variables:

$$D = f_{xx}f_{yy} - (f_{xy})^2$$

$f_{xx}$ is $f$ differentiated by $x$ twice, and $f_{xy}$ by $x$ and then $y$. $D$ is the [[Math - Linear Algebra#Determinant|determinant]] of the matrix of second derivatives, called the Hessian.

| $D$ | $f_{xx}$ | The flat spot is a |
|---|---|---|
| Positive | Negative | Peak |
| Positive | Positive | Dip |
| Negative | Any | Saddle: up one way, down another |
| 0 | Any | Can't tell from this test |

*Example:* the hill has $f_{xx} = -0.02$, $f_{yy} = -0.04$ and $f_{xy} = 0$, so $D = 0.0008$. That is positive, and $f_{xx}$ is negative: a peak.

A peak or dip here only beats the points around it. A higher or lower one may be elsewhere.

### Lagrange multipliers

**To find the best $f$ while a constraint $g = c$ holds, look where the two gradients line up, so one is a number $\lambda$ (lambda) times the other:**

$$\nabla f = \lambda\nabla g \qquad g = c$$

*Example:* what is the largest rectangle you can fence with 40 m? Maximize the area $f = xy$ while the fence $g = 2x + 2y = 40$.

1. The gradients are $\nabla f = (y, x)$ and $\nabla g = (2, 2)$.
2. Lining them up gives $y = 2\lambda$ and $x = 2\lambda$, so $x = y$: a square.
3. The fence gives $x = y = 10$ m, so the area is 100 m².

![[calculus-lagrange.png|480]]

**Why it works:** walk along the constraint line. While it crosses contours of $f$, you can still do better by going on. The best point is where it only touches one. There, line and contour run the same way, so the gradients, at right angles to them, do too.

**The multiplier $\lambda$ is what loosening the constraint a bit is worth.** Here $\lambda = 5$, so one more meter of fence adds about 5 m².

The equations find worst points as well as best ones, so compare $f$ at each answer, and at the ends of the constraint line if it has any.

### Integrals over areas and volumes

**$\iint f\,dA$ adds up $f$ over an area, and $\iiint f\,dV$ over a volume.** Do one variable at a time, from the inside out.

In other coordinates, a tiny patch changes size from place to place. A polar patch is $dr$ long and $r\,d\theta$ wide, so it grows with $r$:

| Coordinates | Tiny patch |
|---|---|
| Flat, $x, y$ | $dA = dx\,dy$ |
| Polar, $r, \theta$ | $dA = r\,dr\,d\theta$ |
| Cylindrical, $r, \theta, z$ | $dV = r\,dr\,d\theta\,dz$ |
| Spherical, $r, \phi, \theta$ ($\phi$ measured down from the $z$ axis, $\theta$ around it) | $dV = r^2\sin\phi\,dr\,d\phi\,d\theta$ |

*Example:* the area of a circle of radius $R$ is $\int_0^{2\pi}\int_0^R r\,dr\,d\theta = 2\pi\cdot\frac{R^2}{2} = \pi R^2$.

## Vector fields

Picture $\mathbf{F}$ as the velocity of flowing water. The yellow cross is a tiny paddle wheel, and the yellow arrow is the way it turns:

![[calculus-divergence-and-curl.png|800]]

### Del

**Del, $\nabla$ (also called nabla), is an arrow made of derivatives, waiting for something to act on:**

$$\nabla = \left(\frac{\partial}{\partial x},\ \frac{\partial}{\partial y},\ \frac{\partial}{\partial z}\right)$$

It has no value on its own. Treat it like an ordinary arrow, and one symbol gives you all four tools:

| Do this with $\nabla$ | Write | Get |
|---|---|---|
| Multiply a scalar field by it | $\nabla f$ | [[#Gradient]] |
| Dot it with a vector field | $\nabla\cdot\mathbf{F}$ | [[#Divergence]] |
| Cross it with a vector field | $\nabla\times\mathbf{F}$ | [[#Curl]] |
| Dot it with itself, then apply it to a scalar field | $\nabla^2 f$ | [[#Laplacian]] |

**The formulas below follow from this.** With $\mathbf{F} = (F_x, F_y, F_z)$, the dot product multiplies matching parts and adds them, so $\frac{\partial}{\partial x}$ meets $F_x$, and so on. The cross product pairs parts that don't match. The $x$ part of $\mathbf{a}\times\mathbf{b}$ is $a_yb_z - a_zb_y$, so curl's is $\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z}$. For the next part, step every letter along: $x \to y \to z \to x$.

**One difference:** order matters. $\nabla\cdot\mathbf{F}$ is a number at each point, but $\mathbf{F}\cdot\nabla$ is still waiting for something to act on.

### Divergence

**Divergence is the net flow out of a tiny box around a point, per unit of volume.** Positive is a source, like a tap. Negative is a drain. Zero means that what flows in flows out.

$$\nabla\cdot\mathbf{F} = \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}$$

*Example:* in the left picture, $\mathbf{F} = (x, y)$, so the divergence is $1 + 1 = 2$ everywhere.

### Curl

**Curl is how a tiny paddle wheel would spin if you dropped it in.** It points along the wheel's axle: curl your right hand's fingers with the spin, and your thumb gives the direction. Its length is twice the wheel's turning rate in radians per second.

$$\nabla\times\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right)$$

For flow in a flat plane, only the last part is left. Positive is counterclockwise.

*Example:* in the middle picture, $\mathbf{F} = (-y, x)$, so the curl is $1 - (-1) = 2$. In the right one, $\mathbf{F} = (y, 0)$, so it is $0 - 1 = -1$.

**Straight flow can still have curl.** In the right-hand picture nothing goes in circles, but the water pushes the top of the wheel right and the bottom left, so the wheel turns clockwise.

### Laplacian

**The Laplacian is the divergence of the gradient. It is positive where a point is lower than the average around it, and negative where it is higher.**

$$\nabla^2 f = \nabla\cdot\nabla f = \frac{\partial^2f}{\partial x^2} + \frac{\partial^2f}{\partial y^2} + \frac{\partial^2f}{\partial z^2}$$

Heat follows it: a spot cooler than its surroundings warms up.

### Two results that are always zero

These hold for any smooth field:

- **$\nabla\times(\nabla f) = \mathbf{0}$:** a gradient never swirls. If it did, you could walk uphill all the way around a loop and end where you started.
- **$\nabla\cdot(\nabla\times\mathbf{F}) = 0$:** a curl has no sources or drains.

## One theorem, five versions

**The big theorems of calculus are all the same idea: add up a derivative over a region, and you get the field itself at the region's edge.** Only the kind of region changes, starting with the [[#Integrals|fundamental theorem of calculus]], where the region is a line and its edge is two points.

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

**Reading the symbols:**

- **$\int_C \mathbf{F}\cdot d\mathbf{r}$ (line integral):** step along path $C$, adding up how much of $\mathbf{F}$ points along each step $d\mathbf{r}$. If $\mathbf{F}$ is a force, this is the work it does. $\oint$ means the path is a closed loop.
- **$\iint_S \mathbf{F}\cdot d\mathbf{S}$ (flux):** how much of $\mathbf{F}$ passes through surface $S$. $d\mathbf{S}$ is an arrow at a right angle to the surface, as long as a tiny patch's area. For the divergence theorem it points outward.
- **Directions:** for Stokes, curl your right hand's fingers the way you go around the rim, and your thumb gives the direction of $d\mathbf{S}$. For Green, go counterclockwise.

*Example (Green):* take the [[#Vector fields|middle picture above]], $\mathbf{F} = (-y, x)$, and a circle of radius $R$.

- **Inside:** curl × area is $2\times\pi R^2 = 2\pi R^2$.
- **Edge:** the flow runs along the circle at speed $R$, so speed × length is $R\times2\pi R = 2\pi R^2$.

## Where it's used in this vault

- [[Physics - Maxwell's Equations]]: electricity and magnetism, written as two divergences and two curls
- [[Engineering - Physics Equations]]: fluid flow and quantum waves, both with a Laplacian
- [[Statistics - Error Propagation]]: partial derivatives carry uncertainty into a result

## Sources

- [Calculus Volume 1: derivatives](https://openstax.org/books/calculus-volume-1/pages/3-key-equations), [peaks and dips](https://openstax.org/books/calculus-volume-1/pages/4-key-concepts) and [the fundamental theorem](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus), OpenStax
- [Table of derivatives](https://openstax.org/books/calculus-volume-2/pages/b-table-of-derivatives), OpenStax
- [The directional derivative and the gradient](https://www-users.cse.umn.edu/~nykamp/m2374/readings/directderiv), University of Minnesota
- [Peaks, dips and saddles](https://openstax.org/books/calculus-volume-3/pages/4-7-maxima-minima-problems) and [Lagrange multipliers](https://openstax.org/books/calculus-volume-3/pages/4-8-lagrange-multipliers), OpenStax
- [What the multiplier means](https://mjo.osborne.economics.utoronto.ca/index.php/tutorial/index/1/35), Martin Osborne, University of Toronto
- [Backpropagation calculus](https://3blue1brown.com/lessons/backpropagation-calculus), 3Blue1Brown
- [The vanishing gradient problem](https://eng.libretexts.org/Bookshelves/Computer_Science/Applied_Programming/Neural_Networks_and_Deep_Learning_\(Nielsen\)/05%3A_Why_are_deep_neural_networks_hard_to_train/5.01%3A_The_vanishing_gradient_problem), Nielsen
- [How skip connections carry the gradient](https://ar5iv.labs.arxiv.org/html/1603.05027), He and others, 2016
- [Area and volume integrals](https://openstax.org/books/calculus-volume-3/pages/5-key-equations), OpenStax
- [Divergence and curl](https://openstax.org/books/calculus-volume-3/pages/6-5-divergence-and-curl) and [the theorems](https://openstax.org/books/calculus-volume-3/pages/6-key-equations), OpenStax
- [Curl as twice the turning rate](https://math.mit.edu/~jorloff/suppnotes/suppnotes02/v4.pdf), MIT
- [Generalized Stokes theorem](https://en.wikipedia.org/wiki/Generalized_Stokes_theorem), Wikipedia
