---
tags: [reference-card, explained, physics, math]
updated: 2026-12-28
summary: Finding sine and cosine for any angle on the card, why e^(iπ) + 1 = 0, and what π, e and the golden ratio φ are
written_by: ai
---
# Physics and Math - Unit Circle and Euler's Identity

Explains part of my [[Physics and Math]] card (card 1, front).

## Mathematics

### Unit circle

**Cosine is how far across, sine is how far up.** Go counterclockwise by angle $\theta$ from the right of a circle of radius 1. You are at $(\cos\theta,\ \sin\theta)$.

**Radians** measure the distance walked around the edge, so a full lap (360°) is $2\pi$. Multiply degrees by $\pi/180$: 150° is $5\pi/6$.

| Degrees | Radians | sin | cos |
|---|---|---|---|
| 0° | 0 | 0 | 1 |
| 30° | $\pi/6$ | $1/2$ | $\sqrt3/2$ |
| 45° | $\pi/4$ | $\sqrt2/2$ | $\sqrt2/2$ |
| 60° | $\pi/3$ | $\sqrt3/2$ | $1/2$ |
| 90° | $\pi/2$ | 1 | 0 |

**Where the values come from:** at 45°, across equals up, and $\cos^2\theta + \sin^2\theta = 1$ (Pythagoras), so each is $\sqrt{1/2} = \sqrt2/2$. The points at $+30°$ and $-30°$ make an equilateral triangle with the center. Its sides are 1, so each point is $1/2$ from the axis: that is $\sin30°$. Pythagoras gives the cosine, and 60° swaps the two.

**For any other angle on the circle:**

1. Look up its distance from the nearest of 0, $\pi$ and $2\pi$ in the table.
2. Set the signs. Cosine is negative in the left half, sine in the bottom half.

*Example:* $4\pi/3$ is $\pi/3$ past $\pi$, in the lower left. So its sine is $-\sqrt3/2$ and its cosine $-1/2$.

### Euler's identity

$$e^{i\pi} + 1 = 0$$

**Half a turn from 1 lands on $-1$.** This comes from Euler's formula, where an imaginary exponent means rotation:

$$e^{i\theta} = \cos\theta + i\sin\theta$$

That is the same point on the unit circle, with real numbers across and imaginary numbers up. At $\theta = \pi$ it is $-1 + 0i$.

**Why rotation?** Multiplying by $i = \sqrt{-1}$ is a quarter turn: $1 \to i \to -1 \to -i \to 1$. Just as $e^{2x}$ grows at 2 times its size, $e^{i\theta}$ changes at $i$ times itself. That is always at a right angle to where it is, so it moves in a circle.

### The three numbers

- **$\pi = 3.1416$:** circumference ÷ diameter
- **$e = 2.7183$:** the base for growth whose rate equals its size. At 100% interest, compounded nonstop, \$1 becomes \$2.72 in a year.
- **$\varphi = 1.6180$:** the golden ratio. Split a line so that whole : large = large : small. With small = 1 and large = $\varphi$, that is $(\varphi + 1)/\varphi = \varphi$, or $\varphi^2 = \varphi + 1$, so $\varphi = (1 + \sqrt5)/2$.

## Test yourself

What are $\sin(5\pi/3)$ and $\cos(5\pi/3)$?

**Answer:** $\pi/3$ before $2\pi$, lower right: $-\sqrt3/2$ and $1/2$.

## Sources

- [Unit circle](https://en.wikipedia.org/wiki/Unit_circle), Wikipedia
- [Euler's identity](https://en.wikipedia.org/wiki/Euler%27s_identity), Wikipedia
- [Golden ratio](https://mathworld.wolfram.com/GoldenRatio.html), MathWorld
