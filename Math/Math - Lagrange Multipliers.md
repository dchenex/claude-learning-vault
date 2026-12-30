---
tags: [explained, math]
updated: 2026-12-30
summary: Finding the best value of something under a constraint, with the largest rectangle you can fence as the example
written_by: ai
---
# Math - Lagrange Multipliers

**To find the best value of $f$ while a constraint $g = c$ holds, look where the [[Math - Vector Calculus#Gradient|gradients]] of $f$ and $g$ line up, so one is a number $\lambda$ (lambda) times the other:**

$$\nabla f = \lambda\nabla g \qquad g = c$$

*Example:* what is the largest rectangle you can fence with 40 m? Maximize the area $f = xy$ while the fence $g = 2x + 2y = 40$.

1. The gradients are $\nabla f = (y, x)$ and $\nabla g = (2, 2)$.
2. Lining them up gives $y = 2\lambda$ and $x = 2\lambda$, so $x = y$: a square.
3. The fence gives $x = y = 10$ m, so the area is 100 m².

![[calculus-lagrange.png|480]]

**Why it works:** walk along the constraint line. While it crosses contours of $f$ (the gray lines of equal area), you can still do better by going on. The best point is where it only touches one. There, line and contour run the same way, so the gradients, at right angles to them, do too.

**The multiplier $\lambda$ is what loosening the constraint a bit is worth.** Here $\lambda = 5$, so one more meter of fence adds about 5 m².

The equations find worst points as well as best ones, so compare $f$ at each answer, and at the ends of the constraint line if it has any.

## Sources

- [Lagrange multipliers](https://openstax.org/books/calculus-volume-3/pages/4-8-lagrange-multipliers), OpenStax
- [What the multiplier means](https://mjo.osborne.economics.utoronto.ca/index.php/tutorial/index/1/35), Martin Osborne, University of Toronto
