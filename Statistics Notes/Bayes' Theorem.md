---
tags: [statistics, probability]
updated: 2026-12-27
---
# Bayes' Theorem

A rule for updating a belief when new evidence arrives.

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

| Part | Name | Meaning |
|---|---|---|
| $P(A)$ | prior | how likely A was before the evidence |
| $P(B \mid A)$ | likelihood | how likely the evidence is if A is true |
| $P(B)$ | evidence | how likely the evidence is overall |
| $P(A \mid B)$ | posterior | how likely A is now |

The bottom is usually worked out by adding up both ways the evidence could happen:

$$P(B) = P(B \mid A)\,P(A) + P(B \mid \neg A)\,P(\neg A)$$

## Worked example: a positive test

A condition affects 1% of people. The test catches 90% of real cases and wrongly flags 5% of healthy people. (Made-up numbers.)

| Out of 10,000 people | Test positive | Test negative | Total |
|---|---|---|---|
| Have it | 90 | 10 | 100 |
| Don't have it | 495 | 9,405 | 9,900 |

$$P(\text{have it} \mid \text{positive}) = \frac{90}{90 + 495} = 15.4\%$$

A positive result raises the chance from 1% to about 15%, not to 90%. Most positives come from the much larger healthy group.

## The odds version

Easier to do in your head:

$$\text{new odds} = \text{old odds} \times \frac{P(B \mid A)}{P(B \mid \neg A)}$$

Here the old odds are 1 to 99 and the evidence is $\frac{0.90}{0.05} = 18$ times likelier if you have it. New odds are 18 to 99, which is 15.4% again.

**Sagan's razor** ("wild claims need wild proof") is this rule in words. A claim with tiny starting odds needs evidence with a very large ratio to become believable.

## Common mistakes

- **Swapping the two conditionals.** $P(\text{positive} \mid \text{sick})$ is 90%, but $P(\text{sick} \mid \text{positive})$ is 15%.
- **Ignoring the base rate.** The 1% matters as much as the test's accuracy.
- **Using a prior of exactly 0 or 1.** No evidence can ever move it.
- **Counting the same evidence twice.** Multiplying ratios only works if the pieces of evidence are independent, given A.

## Where I use it

- [[Computation]] card, under computing equations
- [[Philosophy]] card, as Sagan's razor
- [[Monty Hall Problem]], solved with this rule
- [[Empirical Bayes]], where the prior comes from the data itself

Part of [[Statistics - Overview]].
