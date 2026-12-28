---
tags: [statistics, measurement, engineering]
updated: 2026-12-28
summary: How uncertainty in measurements carries into a result calculated from them
---
# Statistics - Error Propagation

How uncertainty in measurements carries into something you calculate from them.

**For products and powers, multiply each percentage uncertainty by its power, then add the squares and take the square root.** A 1% uncertainty in something cubed becomes 3%, because $1.01^3 \approx 1.03$.

For $y = C\,x_1^p\,x_2^q\cdots$ ($C$ constant, $x_i$ the measurements):

$$\left(\frac{u_y}{y}\right)^2 = \left(p\,\frac{u_1}{x_1}\right)^2 + \left(q\,\frac{u_2}{x_2}\right)^2 + \cdots$$

$u$ is the standard uncertainty, one standard deviation. For bell-curve errors, the true value is within $\pm u$ 68% of the time and $\pm 1.96u$ 95%.

Squares are added because independent (unrelated) errors often partly cancel. Two errors of size 1 typically make $\sqrt{1^2+1^2} = 1.4$, not 2.

For any other calculation:

$$u_y^2 = \sum\left(\frac{\partial y}{\partial x_i}\right)^2 u_i^2$$

$\partial y/\partial x_i$ is how much $y$ moves when only $x_i$ moves by 1. Both formulas need small, independent errors.

## Worked example: stiffness of a steel bar

In ME 435L Lab 1 we loaded a cantilever and worked out its modulus $E$ (the metal's stiffness) from the force $F$ and deflection $\delta$:

$$E = \frac{F L^3}{3\,\delta\,I} \qquad I = \frac{b h^3}{12}$$

$I$ is how much the cross-section resists bending.

| Measurement | Reported uncertainty | Power | Contribution | Share of the total |
|---|---|---|---|---|
| Length $L$ | 0.267% | $3$ | 0.801% | 43% |
| Thickness $h$ | 0.258% | $-3$ | 0.774% | 40% |
| Force $F$ | 0.500% | $1$ | 0.500% | 17% |
| Deflection $\delta$ | 0.094% | $-1$ | 0.094% | under 1% |
| Width $b$ | 0.050% | $-1$ | 0.050% | under 1% |
| **Modulus $E$** | | | **1.2%** | |

- **Contribution:** uncertainty times power. Dividing gives a negative power, but squaring removes the sign.
- **Total:** the squared contributions add to 1.502, and $\sqrt{1.502} = 1.2\%$.
- **Share:** each square divided by 1.502. For length, $0.801^2/1.502 = 43\%$.

Force has the largest uncertainty, but length and thickness matter more because they're cubed.

(The report's length percentage uses 11.72 in, but its $E$ uses 14.16 in. The same 0.031 in uncertainty is only 0.221% of 14.16 in, which brings the total down to 1.1%.)

## Uncertainty is not the same as error

Uncertainty is how far off you expect to be, and error is how far off you are. A problem you didn't know about isn't in the uncertainty.

| Bar | Uncertainty | Actual error against the book value |
|---|---|---|
| Steel | 1.2% | 0.34% |
| Aluminum | 1.3% | 19% |
| Brass | 1.2% | 33.8% |

Aluminum missed by about 15 times its uncertainty ($19/1.3$) and brass by about 28 ($33.8/1.2$). Something systematic was wrong, which repeating wouldn't fix. We suspected bent bars and a bent test rod.

## Worked example: the Drake equation

The number of civilizations we could detect, $N = R_* \times f_p \times n_e \times f_l \times f_i \times f_c \times L$, multiplies seven guesses (each explained in [[Philosophy - Fermi Paradox and Drake Equation]]). Suppose the standard uncertainty of each is a factor of 3.

That is too large for the formulas above, so take logs. The product becomes a sum, where squares add at any size. Each guess contributes $\log_{10}3 = 0.477$:

$$\sqrt{7 \times 0.477^2} = 1.26 \quad\Rightarrow\quad \text{a factor of } 10^{1.26} \approx 18$$

So $N$ could easily be 18 times larger or smaller. For 95% confidence, the factor is $10^{1.96 \times 1.26} \approx 300$. Real uncertainties are far bigger, and [Sandberg, Drexler and Ord](https://arxiv.org/abs/1806.02404) argue that they leave a substantial chance that we are alone.

## Common mistakes

- **Using it when errors are linked.** Two lengths from the same bad ruler are wrong together, so their errors don't partly cancel. The formula then needs an extra term.
- **Using it for large uncertainties.** Take logs as above, or simulate.

## Test yourself

A cylinder's volume is $V = \pi r^2 h$, with 2% uncertainty in $r$ and 3% in $h$. What is the uncertainty in $V$?

> [!success]- Answer
> The contributions are $2 \times 2\% = 4\%$ and $3\%$, so the total is $\sqrt{4^2 + 3^2} = 5\%$.

## Sources

- [NIST, combining uncertainty components](https://pml.nist.gov/cuu/Uncertainty/combination.html)

Related: [[Statistics - Linear Regression]], [[Engineering - Structures]] (cantilever deflection). Part of [[Statistics - Overview]].
