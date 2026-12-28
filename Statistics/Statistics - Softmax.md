---
tags: [statistics, probability, machine-learning]
updated: 2026-12-28
summary: How to turn a list of scores into probabilities, and what temperature does
---
# Statistics - Softmax

Turns any list of scores into probabilities. Higher scores get bigger shares.

$$\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Raising $e \approx 2.718$ to each score $z_i$ makes it positive, and dividing by the total makes them add up to 1.

## Worked example

| Score $z$ | $e^z$ | Probability |
|---|---|---|
| 2.0 | 7.39 | $7.39/11.21 = 65.9\%$ |
| 1.0 | 2.72 | $2.72/11.21 = 24.2\%$ |
| 0.1 | 1.11 | $1.11/11.21 = 9.9\%$ |
| **Total** | **11.21** (unrounded sum) | **100%** |

**Only the gaps between scores matter**, because the ratio of two probabilities is $e^{z_i}/e^{z_j} = e^{z_i - z_j}$. A gap of 1 always means a ratio of $e$, and adding 5 to every score changes nothing.

## Temperature

Dividing the scores by a temperature $T$ first makes the result sharper or flatter. At $T = 2$, the scores above become 1, 0.5, 0.05:

| $T$ | Probabilities | Effect |
|---|---|---|
| 0.5 | 86.4%, 11.7%, 1.9% | more certain |
| 1 | 65.9%, 24.2%, 9.9% | normal |
| 2 | 50.2%, 30.4%, 19.4% | more even |

This is the "temperature" setting on chatbots. Near 0 it almost always picks the top choice. [[Statistics - Entropy]] measures how even the result is.

The name comes from physics, where the chance of a state with energy $E$ is proportional to $e^{-E/kT}$. That is softmax with $-E$ as the score and $kT$ as the temperature ($k$ is Boltzmann's constant).

## In attention

Attention lets each word in a language model gather information from the others. On the [[Computation]] card:

$$\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

Every word has three lists of numbers, rows of $Q$, $K$ and $V$:

- **Query $Q$:** what this word is looking for
- **Key $K$:** what this word offers for matching
- **Value $V$:** the information it passes on

The $T$ in $K^T$ is not temperature. It means transpose (swap rows and columns), so every query meets every key.

Take the word "it" in "the cat sat because it was tired":

1. **Score.** Each entry of $QK^T$ compares one query with one key: multiply the lists position by position and add up. The query of "it" should score high with the key of "cat".
2. **Scale.** Divide by $\sqrt{d_k}$, where $d_k$ is how many numbers are in each query and key. Longer lists give bigger scores, typically around $\sqrt{d_k}$, because the products partly cancel. Huge scores make softmax nearly all-or-nothing, where small changes barely move the output, so training has little to learn from.
3. **Softmax.** Each word's row of scores becomes its own set of weights that add up to 1.
4. **Average.** Multiplying by $V$ takes the weighted average of the values, as in [[Statistics - Expected Value]]. So "it" ends up carrying mostly information from "cat".

## Common mistakes

- **Reading the output as true confidence.** 90% from softmax doesn't mean right 90% of the time, unless the model has been checked for that.
- **Using it when several answers can be right.** The shares compete. Use a separate yes/no probability for each.
- **Computing it directly with large scores.** $e^{1000}$ is too big for a computer to store normally. Subtract the largest score from all first, which keeps the gaps.

## Test yourself

Two options score 12 and 10. What are their probabilities at $T = 1$?

> [!success]- Answer
> The gap is 2, so the ratio is $e^2 = 7.39$ to 1. That gives $7.39/8.39 = 88.1\%$ and 11.9%.

## Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762), section 3.2.1

Part of [[Statistics - Overview]].
