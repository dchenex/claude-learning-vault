---
tags: [statistics, probability, machine-learning]
updated: 2026-12-26
---
# Softmax

Turns any list of scores into probabilities. Every result is between 0 and 1, they add up to 1, and higher scores get bigger shares.

$$\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

The exponential makes every score positive, and dividing by the total makes them add up to 1.

## Worked example

| Score $z$ | $e^z$ | Probability |
|---|---|---|
| 2.0 | 7.39 | 65.9% |
| 1.0 | 2.72 | 24.2% |
| 0.1 | 1.11 | 9.9% |

Only the gaps matter. Adding 5 to every score changes nothing. A gap of 1 always means a ratio of $e \approx 2.7$.

## Temperature

Dividing the scores by a temperature $T$ first makes the result sharper or flatter:

| $T$ | Probabilities | Effect |
|---|---|---|
| 0.5 | 86.4%, 11.7%, 1.9% | more certain |
| 1 | 65.9%, 24.2%, 9.9% | normal |
| 2 | 50.2%, 30.4%, 19.4% | more even |

This is the "temperature" setting on chatbots. Near 0 it always picks the top choice. [[Entropy]] measures how even the result is.

## In attention

On the [[Computation]] card:

$$\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

1. $QK^T$ scores how well each word's question matches every other word's label.
2. $\sqrt{d_k}$ keeps the scores a sensible size. If the entries are independent with variance 1, a sum of $d_k$ products has variance $d_k$, so its standard deviation is $\sqrt{d_k}$. Without this, large scores push softmax to nearly all-or-nothing, where it learns very slowly.
3. Softmax turns the scores into weights that add up to 1.
4. Multiplying by $V$ takes a weighted average, as in [[Expected Value]].

## Link to physics

It has the same form as the Boltzmann distribution, where the chance of a state with energy $E$ is proportional to $e^{-E/kT}$ ($k$ is on the [[Physics and Math]] card). That is where the name "temperature" comes from.

## Common mistakes

- **Reading the output as true confidence.** 90% from softmax doesn't mean right 90% of the time, unless the model has been checked for that.
- **Using it when several answers can be right.** The shares compete. Use a separate yes/no probability for each instead.
- **Computing it directly with large scores.** $e^{1000}$ overflows. Subtract the largest score first, which changes nothing.

## Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762), section 3.2.1

Part of [[Statistics - Overview]].
