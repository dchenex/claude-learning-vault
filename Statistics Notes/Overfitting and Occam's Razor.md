---
tags: [statistics, modeling]
updated: 2026-12-26
---
# Overfitting and Occam's Razor

A model that is too flexible learns the noise as well as the pattern. It looks great on the data you have and fails on data you don't.

Occam's razor, "fewest assumptions wins", is the everyday version. In statistics there is a concrete reason for it: every extra knob gives the model another way to fit accidents.

## Worked example: one bar, five curves

The steel readings from [ME 435L Lab 1](https://docs.google.com/document/d/1e8K_BSzGUMxSF-Twk8QgtTXCf6yCl3hIpGLWEHWyYV0/edit), 11 weights from 0 to 1 lb, fitted with more and more complicated curves. The test error comes from hiding each point in turn and predicting it from the other ten.

| Curve | $R^2$ | Typical error on a hidden point, inches | Predicted bend at 1.2 lb, inches |
|---|---|---|---|
| Straight line | 0.9990 | 0.0007 | 0.065 |
| Degree 2 | 0.9997 | **0.0004** | 0.063 |
| Degree 3 | 0.9997 | 0.0006 | 0.063 |
| Degree 6 | 0.9999 | 0.0012 | 0.062 |
| Degree 9 | 0.99998 | 0.0518 | −0.484 |

The degree 9 curve has the best $R^2$ and is by far the worst. It says that adding weight bends the bar half an inch *upward*. $R^2$ kept rising the whole way and gave no warning.

Degree 2 predicts slightly better than the straight line. Physics says a bar should bend in a straight line, so the small curve may come from the setup. The razor doesn't always pick the simplest model. It asks the extra part to earn its place.

## Ways to guard against it

- **Hold data back.** Fit on one part and judge on another. Taking turns, as above, is called cross-validation.
- **Charge for complexity.** One common score is $\text{AIC} = 2k - 2\ln\hat{L}$, with $k$ parameters and best likelihood $\hat{L}$. Lower is better.
- **Shrink the answers.** [[Empirical Bayes]] pulls extreme estimates back toward the group.
- **Get more data.** Noise is harder to memorize when there is a lot of it.

The opposite problem is **underfitting**, a model too simple to follow the real pattern. It does badly on old and new data alike.

## Choosing the winner overfits too

If you try thousands of options and keep the one with the best score, that score is partly luck or partly built in. [[Dartboard Layout Comparison]] notes this about its own result: the comparison favors the new board "because it was searched for using several of these scores." The fairest test is a score that wasn't used in the search.

## Common mistakes

- **Judging a model on the data that built it.**
- **Peeking at the test data repeatedly.** After enough peeks it becomes training data.
- **Treating the razor as proof.** Simpler is a good bet when the evidence is equal. It isn't evidence itself.

## Where I use it

- [[Philosophy]] card, under razors

Related: [[Linear Regression]], [[Hypothesis Testing]]. Part of [[Statistics - Overview]].
