---
tags: [statistics, modeling, engineering]
updated: 2026-12-26
---
# Linear Regression

Fit the straight line that makes the squared vertical misses as small as possible.

$$y = mx + c \qquad m = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2} \qquad c = \bar{y} - m\bar{x}$$

- **Slope $m$:** how much $y$ changes when $x$ goes up by 1.
- **Residual:** actual minus predicted.
- **Correlation $r$:** how tightly the points follow a line, from −1 to 1.
- **$R^2$:** the share of the variation in $y$ that the line explains. For one straight line it equals $r^2$.

## Worked example: bending three bars

[ME 435L Lab 1](https://docs.google.com/document/d/1e8K_BSzGUMxSF-Twk8QgtTXCf6yCl3hIpGLWEHWyYV0/edit) hung weights from 0 to 1 lb on each bar and measured how far it bent. The slope, in inches per pound, gives the modulus.

| Bar | Slope, in/lb | $R^2$ | $E$, million psi | Error against book value |
|---|---|---|---|---|
| Steel | 0.0537 | 0.9990 | 28.9 | 0.34% |
| Aluminum | 0.1494 | 0.9996 | 11.9 | 19% |
| Brass | 0.1613 | 0.9949 | 9.6 | 33.8% |

Aluminum has the best $R^2$ and is still 19% off. **A high $R^2$ says the points follow a line. It doesn't say the answer is right.** A mistake that scales every reading leaves the line perfectly straight. See [[Error Propagation]].

Using the slope is better than using one reading, because it averages over 11 of them and cancels any constant offset.

## Worked example: louder songs feel more energetic

Across the 2,300 songs in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit), energy and loudness have $r = 0.69$, so $R^2 = 0.48$. Each 10 extra points of energy goes with about 1.4 dB more loudness. About half the variation in loudness is left unexplained. This doesn't show that turning a song up adds energy, since the energy score may itself be calculated partly from loudness.

## Hubble's law is a regression

$v = H_0 d$ on the [[Astronomy]] card is a line through galaxies' distances and speeds. The slope, 70 km/s per megaparsec, is the expansion rate of the universe.

## Common mistakes

- **Reading cause into it.** Two things can move together because of a third.
- **Extending the line past the data.** The bars stop being straight once they yield.
- **Skipping the plot.** One outlier can set the slope, and a curve can still have a high $R^2$. Plot the residuals.
- **Swapping $x$ and $y$.** That gives a different line, because only vertical misses are counted.
- **Adding more terms to raise $R^2$.** It never goes down. See [[Overfitting and Occam's Razor]].

Part of [[Statistics - Overview]].
