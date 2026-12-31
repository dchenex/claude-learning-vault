---
tags: [statistics, probability, estimation]
updated: 2026-12-31
summary: Updating a belief when evidence arrives, and empirical Bayes for improving many noisy averages
---
# Statistics - Bayes' Theorem

A rule for updating a belief when new evidence arrives. Something rare can stay unlikely even after strong evidence.

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

$P(A \mid B)$ means "the chance of A, given B".

| Part | Name | Meaning |
|---|---|---|
| $P(A)$ | prior | how likely A was before the evidence |
| $P(B \mid A)$ | likelihood | how likely the evidence is if A is true |
| $P(B)$ | evidence | how likely the evidence is overall |
| $P(A \mid B)$ | posterior | how likely A is now |

$P(B)$ adds up both ways the evidence could happen ($\neg A$ is "not A"):

$$P(B) = P(B \mid A)\,P(A) + P(B \mid \neg A)\,P(\neg A)$$

A condition affects 1% of people. The test catches 90% of the sick and wrongly flags 5% of the healthy (made-up numbers), so a positive result means only a 15% chance of being sick:

![[bayes-10000-people.png|600]]

## The odds version

Odds compare the chance of A with the chance of not A, so 1% is odds of 1 to 99. Updating takes one multiplication, because dividing the formula for A by the one for not A cancels $P(B)$:

$$\text{new odds} = \text{old odds} \times \frac{P(B \mid A)}{P(B \mid \neg A)}$$

A positive test is $\frac{0.90}{0.05} = 18$ times likelier if you are sick, so 1 to 99 becomes 18 to 99, a chance of $\frac{18}{18+99} = 15.4\%$.

**Sagan's razor** (extraordinary claims need extraordinary evidence) follows: tiny starting odds need a very large ratio.

## Empirical Bayes

Improves many noisy averages at once by pulling each one toward the group average. It is Bayes' theorem with the prior estimated from the group's own data. The less data behind an average, the harder it gets pulled.

For person $i$ with average $\bar{x}_i$ from $n_i$ results, and group average $\mu$, the improved estimate is:

$$\hat\theta_i = \mu + w_i(\bar{x}_i - \mu) \qquad w_i = \frac{\tau^2}{\tau^2 + \sigma^2/n_i}$$

- $\sigma^2$: the variance of one person's results (average squared distance from the mean). For a yes/no result with chance $p$, it is $p(1-p)$.
- $\sigma^2/n_i$: the variance luck gives their average.
- $\tau^2$: the variance of people's true averages (real differences). Measure the variance of the averages and subtract luck's part. If that comes out negative, use 0: luck alone explains the spread, and everyone gets the group average.
- $w_i$: how much to trust that person's own average, from 0 to 1.

Efron and Morris tried it on 18 baseball players from 1970, where $w = 0.21$. Against the rest of the season, the improved averages had about 3.5 times less total squared error.

![[empirical-bayes-shrinkage.png|600]]

(12 dots for 18 players, because some tied.)

## Common mistakes

- **Swapping the conditionals.** In the picture of 10,000 people, $P(\text{positive} \mid \text{sick})$ is 90%, but $P(\text{sick} \mid \text{positive})$ is 15%.
- **Using a prior of exactly 0 or 1.** No evidence can move it: 0 times anything is 0, for A or "not A".
- **Counting the same evidence twice.** A second positive test multiplies the odds by 18 again only if its errors are independent of the first test's.
- **Shrinking unlike things together.** In empirical Bayes, the group should be a fair comparison for each member.
- **Forgetting that shrinking is a trade.** It lowers total error, but truly exceptional people are pulled down too.
- **Shrinking with few people.** $\tau^2$ is then itself a poor guess.

## Sources

- [Efron and Morris, Stein's Paradox in Statistics (1977)](https://www.gwern.net/doc/statistics/bayes/1977-efron.pdf)
- [Efron and Morris, Data Analysis Using Stein's Estimator (1975)](https://www.medicine.mcgill.ca/epidemiology/hanley/bios602/MultilevelData/EfronMorrisJASA1975.pdf), Table 1, for the batting averages
- [Haugh and Wang, skill models for professional darts players](https://arxiv.org/abs/2302.10750v3), used in [[Dartboard Layout Comparison]]
