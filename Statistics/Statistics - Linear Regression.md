---
tags: [statistics, modeling, engineering]
updated: 2026-12-28
summary: Fitting a straight line to data, judging the fit, and avoiding overfitting
---
# Statistics - Linear Regression

Fit the straight line that makes the squared vertical misses as small as possible. Squaring stops misses above and below from canceling, and makes big misses count most.

$$y = mx + c \qquad m = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2} \qquad c = \bar{y} - m\bar{x}$$

- **$\bar{x}$ and $\bar{y}$:** the averages of $x$ and $y$.
- **Slope $m$:** how much $y$ changes when $x$ goes up by 1. The fraction is how much $x$ and $y$ vary together, divided by how much $x$ varies.
- **Intercept $c$:** the value of $y$ when $x$ is 0.
- **Residual:** actual minus predicted $y$.
- **Correlation $r$:** how tightly the points follow a line, from $-1$ (perfect falling line) through 0 (no trend) to $1$ (perfect rising line).
- **$R^2$:** the share of the variation in $y$ that the line explains, from 0 to 1. For one straight line it equals $r^2$.

$$R^2 = 1 - \frac{\sum (\text{residual})^2}{\sum (y_i-\bar{y})^2}$$

## Worked example: bending three bars

ME 435L Lab 1 hung 11 weights from 0 to 1 lb on each bar and measured how far it bent. The slope gives the metal's stiffness, its modulus $E$, through the cantilever formula:

$$E = \frac{L^3}{3I \times \text{slope}}$$

$L$ is the bar's length and $I$ is how much its cross-section resists bending, both in the lab report.

| Bar | Slope, in/lb | $R^2$ | $E$, million psi | Error against book value |
|---|---|---|---|---|
| Steel | 0.0537 | 0.9990 | 28.9 | 0.34% |
| Aluminum | 0.1494 | 0.9996 | 11.9 | 19% |
| Brass | 0.1613 | 0.9949 | 9.6 | 33.8% |

Aluminum has the best $R^2$ and is still 19% off. **A high $R^2$ says the points follow a line. It doesn't say the answer is right.** A mistake that scales every reading leaves the line perfectly straight. See [[Statistics - Error Propagation]].

## Worked example: energetic songs are louder

Across the 2,300 songs in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit), with energy as $x$ and loudness as $y$, $r = 0.69$. So $R^2 = 0.69^2 = 0.48$: energy explains about half the variation in loudness. Each 10 extra energy points go with about 1.4 dB more loudness. That doesn't show cause: the energy score may itself be partly calculated from loudness (a guess, not checked).

## Overfitting

A model that is too flexible learns the noise as well as the pattern, so it fails on new data. Here the steel readings are fitted with increasingly complicated curves (degree 2 adds an $x^2$ term, degree 3 also adds $x^3$, and so on). For the error column, each point was hidden in turn and predicted from the other ten (**cross-validation**).

| Curve | $R^2$ | Typical error on a hidden point, inches | Predicted bend at 1.2 lb, inches |
|---|---|---|---|
| Straight line | 0.9990 | 0.0007 | 0.065 |
| Degree 2 | 0.9997 | **0.0004** | 0.063 |
| Degree 3 | 0.9997 | 0.0006 | 0.063 |
| Degree 6 | 0.9999 | 0.0012 | 0.062 |
| Degree 9 | 0.99998 | 0.0518 | $-0.484$ |

Degree 9 has the best $R^2$ and says that adding weight bends the bar half an inch *upward*. With 10 coefficients for 11 points, it chases every wobble and swings wildly between and beyond them.

- **Judge a model on data it hasn't seen.** $R^2$ can't warn you, because extra terms never lower it: the fit could always set them to 0.
- **Keep an extra term only if it lowers the error on hidden data.** Degree 2 does and degree 3 doesn't. This is Occam's razor: see [[Philosophy - Razors]].
- **Ask what the term means.** Physics says a straight line, so the curve may come from the setup.
- **Distrust the winner's score.** Try thousands of options, and the best score is partly luck.

The opposite is **underfitting**: a model too simple for the pattern does badly on old and new data alike.

## Common mistakes

- **Reading cause into it.** Two things can move together because of a third.
- **Extending the line past the data.** The bars stop following it once they yield (bend permanently).
- **Skipping the plot.** One outlier can set the slope. Plot the residuals too: a pattern there means a line is the wrong shape.
- **Swapping $x$ and $y$.** That gives a different line, because only vertical misses are counted.

## Test yourself

A faulty gauge reads every bend 10% too high. What happens to the slope, $R^2$ and $E$?

> [!success]- Answer
> The slope rises by 10%. $R^2$ doesn't change, because the points are just as close to a line. $E$ is divided by 1.1, so it comes out about 9% too low.

Related: [[Astronomy - Distances and Expansion]] (Hubble's law is a fitted line). Part of [[Statistics - Overview]].
