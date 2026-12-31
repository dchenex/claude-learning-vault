---
tags: [statistics, modeling, engineering]
updated: 2026-12-31
summary: Fitting a straight line to data, judging the fit, and avoiding overfitting
---
# Statistics - Linear Regression

Fit the straight line that makes the squared vertical misses as small as possible. Squaring stops misses above and below from canceling, and makes big misses count most.

![[regression-residuals.png|600]]

$$y = mx + c \qquad m = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2} \qquad c = \bar{y} - m\bar{x}$$

- **$\bar{x}$ and $\bar{y}$:** the averages of $x$ and $y$.
- **Slope $m$:** how much $y$ changes when $x$ goes up by 1. The fraction is how much $x$ and $y$ vary together, divided by how much $x$ varies.
- **Intercept $c$:** the value of $y$ when $x$ is 0.
- **Correlation $r$:** how tightly the points follow a line, from $-1$ (perfect falling line) through 0 (no trend) to $1$ (perfect rising line).
- **$R^2$:** the share of the variation in $y$ that the line explains, from 0 to 1. For one straight line it equals $r^2$.

$$R^2 = 1 - \frac{\sum (\text{residual})^2}{\sum (y_i-\bar{y})^2}$$

**A high $R^2$ says the points follow a line. It doesn't say the answer is right.** A mistake that scales every reading leaves the line perfectly straight. See [[Statistics - Error Propagation]].

## Overfitting

A model that is too flexible learns the noise as well as the pattern, so it fails on new data. Here a straight line and a degree 9 curve (terms up to $x^9$) are fitted to 11 readings of how far a steel bar bends under a weight. Degree 9 has the better $R^2$, but with 10 coefficients for 11 points it chases every wobble:

![[regression-overfitting.png|600]]

- **Judge a model on data it hasn't seen.** Hide each point in turn and predict it from the others (**cross-validation**). $R^2$ can't warn you, because extra terms never lower it: the fit could always set them to 0.
- **Keep an extra term only if it lowers the error on hidden data.** This is Occam's razor: see [[Philosophy - Razors]].
- **Ask what the term means.** If physics says a straight line, a curve may come from the setup.
- **Distrust the winner's score.** Try thousands of options, and the best score is partly luck.

The opposite is **underfitting**: a model too simple for the pattern does badly on old and new data alike.

## Common mistakes

- **Reading cause into it.** Two things can move together because of a third.
- **Extending the line past the data.** The pattern may not continue there.
- **Skipping the plot.** One outlier can set the slope. Plot the residuals too: a pattern there means a line is the wrong shape.
- **Swapping $x$ and $y$.** That gives a different line, because only vertical misses are counted.

## Sources

- NIST handbook: [least squares](https://itl.nist.gov/div898/handbook/pmd/section4/pmd431.htm), and [why a high $R^2$ isn't enough](https://itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm)
- [scikit-learn, underfitting and overfitting](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)
