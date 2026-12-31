---
tags: [statistics, measurement, engineering]
updated: 2026-12-31
summary: How uncertainty in measurements carries into a result calculated from them
---
# Statistics - Error Propagation

**For products and powers, multiply each percentage uncertainty by its power, then add the squares and take the square root.** A 1% uncertainty in something cubed becomes 3%, because $1.01^3 \approx 1.03$.

For $y = C\,x_1^p\,x_2^q\cdots$ ($C$ constant, $x_i$ the measurements):

$$\left(\frac{u_y}{y}\right)^2 = \left(p\,\frac{u_1}{x_1}\right)^2 + \left(q\,\frac{u_2}{x_2}\right)^2 + \cdots$$

$u$ is the standard uncertainty, one standard deviation. For bell-curve errors, the true value is within $\pm u$ 68% of the time and $\pm 1.96u$ 95%.

Squares are added because independent (unrelated) errors often partly cancel. Two errors of size 1 typically make $\sqrt{1^2+1^2} = 1.4$, not 2.

For any other calculation:

$$u_y^2 = \sum\left(\frac{\partial y}{\partial x_i}\right)^2 u_i^2$$

$\partial y/\partial x_i$ is how much $y$ moves when only $x_i$ moves by 1. Both formulas need small, independent errors.

## Uncertainty is not the same as error

Uncertainty is how far off you expect to be, and error is how far off you are. A problem you didn't know about isn't in the uncertainty.

If a result misses by many times its uncertainty, something systematic is wrong, and repeating the measurement won't fix it.

## Large uncertainties

When each uncertainty is a factor, such as "within 3 times", take logs. The product becomes a sum, where squares add at any size. For factors $f_i$, the total factor is:

$$10^{\sqrt{\sum (\log_{10} f_i)^2}}$$

## Common mistakes

- **Using it when errors are linked.** Two lengths from the same bad ruler are wrong together, so their errors don't partly cancel. The formula then needs an extra term.
- **Using the first two formulas for large uncertainties.** Take logs, or simulate.

## Sources

- [NIST, combining uncertainty components](https://pml.nist.gov/cuu/Uncertainty/combination.html)
