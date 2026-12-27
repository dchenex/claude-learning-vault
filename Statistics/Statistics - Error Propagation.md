---
tags: [statistics, measurement, engineering]
updated: 2026-12-27
---
# Statistics - Error Propagation

How the uncertainty in your measurements carries into something you calculate from them.

For a result $y$ built from independent measurements $x_i$:

$$u_y^2 = \sum\left(\frac{\partial y}{\partial x_i}\right)^2 u_i^2$$

- $u$: standard uncertainty, one standard deviation. For bell-curve errors, the true value is within $\pm u$ about 68% of the time and $\pm 2u$ about 95%.
- $\partial y/\partial x_i$: sensitivity, how much $y$ moves when $x_i$ moves by 1.

Squares are added because independent errors partly cancel.

If the result is only products and powers, $y = C\,x_1^p\,x_2^q\cdots$ ($C$ constant), then $\partial y/\partial x_1 = p\,y/x_1$. Dividing the formula by $y^2$ leaves only percentages:

$$\left(\frac{u_y}{y}\right)^2 = \left(p\,\frac{u_1}{x_1}\right)^2 + \left(q\,\frac{u_2}{x_2}\right)^2 + \cdots$$

**A power multiplies the percentage.** A 1% error in something cubed becomes 3%.

## Worked example: stiffness of a steel bar

In ME 435L Lab 1 we loaded a cantilever and worked out its modulus $E$ from the deflection $\delta$:

$$E = \frac{F L^3}{3\,\delta\,I} \qquad I = \frac{b h^3}{12}$$

| Measurement | Uncertainty | Power | Contribution | Share of the total |
|---|---|---|---|---|
| Length $L$ | 0.267% | $3$ | 0.80% | 43% |
| Thickness $h$ | 0.258% | $-3$ | 0.77% | 40% |
| Force $F$ | 0.500% | $1$ | 0.50% | 17% |
| Deflection $\delta$ | 0.094% | $-1$ | 0.09% | under 1% |
| Width $b$ | 0.050% | $-1$ | 0.05% | under 1% |
| **Modulus $E$** | | | **1.2%** | |

Dividing gives a negative power, but squaring removes the sign. The 1.2% is the square root of the summed squares, and shares compare those squares.

Force has the largest uncertainty, but length and thickness matter more because they are cubed. Improve those two first.

(The report's length percentage uses 11.72 in, but $E$ uses 14.16 in. With 14.16 in both, the total is 1.1%.)

## Uncertainty is not the same as error

Uncertainty is how far off you expect to be, and error is how far off you are. A problem you didn't know about isn't in the calculation.

| Bar | Uncertainty | Actual error against the book value |
|---|---|---|
| Steel | 1.2% | 0.34% |
| Aluminum | 1.3% | 19% |
| Brass | 1.2% | 33.8% |

Aluminum missed by about 15 times its uncertainty and brass by about 28, so something systematic was wrong, which repeating the test wouldn't average away. We suspected bent bars and a bent test rod.

## Worked example: the Drake equation

The number of civilizations we could detect, $N = R_* \times f_p \times n_e \times f_l \times f_i \times f_c \times L$, multiplies seven guesses (each named on the [[Philosophy]] card). Suppose the standard uncertainty of each is a factor of 3.

The formulas above assume small errors, so take logs: the product becomes a sum, and the squares add at any size. Seven equal errors combine as $\sqrt{7}$ times one of them:

$$\sqrt{7}\times\log_{10}3 = 1.26 \quad\Rightarrow\quad \text{a factor of } 10^{1.26} \approx 18$$

So $N$ is uncertain by a factor of 18 either way, or $10^{1.96 \times 1.26} \approx 300$ for 95% confidence. Real uncertainties are far bigger. [Sandberg, Drexler and Ord](https://arxiv.org/abs/1806.02404) argue that including them leaves a substantial chance that we are alone.

## Common mistakes

- **Adding percentages directly.** Add their squares.
- **Using it when errors are linked.** Two lengths from the same bad ruler are wrong together, which needs an extra covariance term.
- **Using it for large uncertainties.** Take logs as above, or simulate.

## Sources

- [NIST, combining uncertainty components](https://pml.nist.gov/cuu/Uncertainty/combination.html)

Related: [[Statistics - Linear Regression]], [[Engineering]] (cantilever deflection). Part of [[Statistics - Overview]].
