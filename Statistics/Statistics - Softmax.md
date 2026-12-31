---
tags: [statistics, probability, machine-learning]
updated: 2026-12-31
summary: How to turn a list of scores into probabilities, and what temperature does
---
# Statistics - Softmax

Turns any list of scores into probabilities. Higher scores get bigger shares.

$$\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Raising $e \approx 2.718$ to each score $z_i$ makes it positive, and dividing by the total makes them add up to 1.

**Only the gaps between scores matter**, because the ratio of two probabilities is $e^{z_i}/e^{z_j} = e^{z_i - z_j}$. A gap of 1 always means a ratio of $e$, and adding 5 to every score changes nothing.

## Temperature

Dividing the scores by a temperature $T$ first makes the result sharper or flatter. For scores of 2, 1 and 0.1:

| $T$ | Probabilities | Effect |
|---|---|---|
| 0.5 | 86.4%, 11.7%, 1.9% | more certain |
| 1 | 65.9%, 24.2%, 9.9% | normal |
| 2 | 50.2%, 30.4%, 19.4% | more even |

This is the "temperature" setting on chatbots. Near 0 it almost always picks the top choice. [[Statistics - Entropy]] measures how even the result is.

The name comes from physics, where the chance of a state with energy $E$ is proportional to $e^{-E/kT}$. That is softmax with $-E$ as the score and $kT$ as the temperature ($k$ is Boltzmann's constant).

## In attention

Language models use softmax to turn match scores between words into weights that add up to 1. The scores are first divided by $\sqrt{d_k}$, which works like a temperature: it stops one word from taking nearly all the weight. [[Computation - Equations#Attention]] goes through the steps.

## Common mistakes

- **Reading the output as true confidence.** 90% from softmax doesn't mean right 90% of the time, unless the model has been checked for that.
- **Using it when several answers can be right.** The shares compete. Use a separate yes/no probability for each.
- **Computing it directly with large scores.** $e^{1000}$ is too big for a computer to store normally. Subtract the largest score from all first, which keeps the gaps.

## Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762), section 3.2.1
