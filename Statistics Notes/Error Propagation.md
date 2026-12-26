---
tags: [statistics, measurement, engineering]
updated: 2026-12-26
---
# Error Propagation

How the uncertainty in your measurements carries into something you calculate from them.

For a result $y$ built from independent measurements $x_i$:

$$u_y^2 = \sum\left(\frac{\partial y}{\partial x_i}\right)^2 u_i^2$$

For products and powers, $y = A\,x_1^a\,x_2^b\cdots$, it is simpler in percentages:

$$\left(\frac{u_y}{y}\right)^2 = \left(a\,\frac{u_1}{x_1}\right)^2 + \left(b\,\frac{u_2}{x_2}\right)^2 + \cdots$$

**A power multiplies the percentage.** A 1% error in something cubed becomes 3%.

## Worked example: stiffness of a steel bar

In [ME 435L Lab 1](https://docs.google.com/document/d/1e8K_BSzGUMxSF-Twk8QgtTXCf6yCl3hIpGLWEHWyYV0/edit) we loaded a cantilever and worked out the modulus from the deflection:

$$E = \frac{F L^3}{3\,\delta\,I} \qquad I = \frac{b h^3}{12}$$

| Measurement | Uncertainty | Power | Contribution | Share of the total |
|---|---|---|---|---|
| Length $L$ | 0.267% | 3 | 0.80% | 43% |
| Thickness $h$ | 0.258% | 3 | 0.77% | 40% |
| Force $F$ | 0.500% | 1 | 0.50% | 17% |
| Deflection $\delta$ | 0.094% | 1 | 0.09% | under 1% |
| Width $b$ | 0.050% | 1 | 0.05% | under 1% |
| **Modulus $E$** | | | **1.2%** | |

Shares use the squared contributions, because those are what add up. Force has the largest raw uncertainty, but length and thickness matter more because they are cubed. A better voltmeter would change almost nothing.

## Uncertainty is not the same as error

| Bar | Uncertainty | Actual error against the book value |
|---|---|---|
| Steel | 1.2% | 0.34% |
| Aluminum | 1.3% | 19% |
| Brass | 1.2% | 33.8% |

If random measurement error were the whole story, aluminum and brass should have landed within a few percent. Being 15 or more times outside means something systematic was wrong, or the book value was for a different alloy. The report suspected bars bent by earlier groups and a bent test rod. No amount of repeating would average that away.

## Worked example: the Drake equation

$N = R_* \times f_p \times n_e \times f_l \times f_i \times f_c \times L$ multiplies seven guesses. Suppose each is only known to within a factor of 3. Errors in a product add up on a log scale:

$$\sqrt{7}\times\log_{10}3 = 1.26 \quad\Rightarrow\quad \text{a factor of } 10^{1.26} \approx 18$$

So the answer is uncertain by about 18 times either way, and a factor of about 300 either way for 95% confidence. Real uncertainties are much bigger than a factor of 3. Sandberg, Drexler and Ord argue that once you include them, there is a substantial chance we are alone, so the silence isn't a paradox.

## Common mistakes

- **Adding percentages directly.** Independent errors partly cancel, so add the squares.
- **Using the formula when errors are linked.** The same bent ruler used twice needs an extra covariance term.
- **Using it for large uncertainties.** It assumes the errors are small. For big ones, simulate.
- **Quoting too many digits.** With 1.2% uncertainty, 28.9 million psi is as precise as it gets.

## A detail to check in the lab report

The reported moduli only come out using the "Ltotal" row (14.16 in for steel). The row marked "L" (11.72 in) would give 16.4 million psi. The uncertainty table uses 11.72 in. This barely changes the 1.2%, but the labels may be swapped.

## Sources

- [NIST, combining uncertainty components](https://pml.nist.gov/cuu/Uncertainty/combination.html)
- [Dissolving the Fermi Paradox](https://arxiv.org/abs/1806.02404)

Related: [[Linear Regression]], [[Engineering]] (cantilever deflection), [[Philosophy]] (Drake equation). Part of [[Statistics - Overview]].
