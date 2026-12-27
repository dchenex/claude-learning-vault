---
tags: [statistics, probability]
updated: 2026-12-27
---
# Statistics - Bayes' Theorem

A rule for updating a belief when new evidence arrives.

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

| Part | Name | Meaning |
|---|---|---|
| $P(A)$ | prior | how likely A was before the evidence |
| $P(B \mid A)$ | likelihood | how likely the evidence is if A is true |
| $P(B)$ | evidence | how likely the evidence is overall |
| $P(A \mid B)$ | posterior | how likely A is now |

$P(B)$ adds up both ways the evidence could happen ($\neg A$ means "not A"):

$$P(B) = P(B \mid A)\,P(A) + P(B \mid \neg A)\,P(\neg A)$$

## Worked example: a positive test

A condition affects 1% of people. The test catches 90% of sick people and wrongly flags 5% of healthy people. (Made-up numbers.)

$$P(\text{sick} \mid \text{positive}) = \frac{0.90 \times 0.01}{0.90 \times 0.01 + 0.05 \times 0.99} = 15.4\%$$

Counting people shows why it is not 90%:

| Out of 10,000 people | Test positive | Test negative | Total |
|---|---|---|---|
| Sick | 90 | 10 | 100 |
| Healthy | 495 | 9,405 | 9,900 |

Only 90 of the 585 positives are sick, because the healthy group is much larger. The test still raised the chance from 1% to 15%.

## The odds version

Easier to do in your head:

$$\text{new odds} = \text{old odds} \times \frac{P(B \mid A)}{P(B \mid \neg A)}$$

The old odds are 1 to 99, and a positive test is $\frac{0.90}{0.05} = 18$ times likelier if you are sick. The new odds are 18 to 99, a chance of $\frac{18}{18 + 99} = 15.4\%$ again.

**Sagan's razor**, that extraordinary claims need extraordinary evidence, follows: a claim with tiny starting odds needs a very large ratio to become believable.

## Common mistakes

- **Swapping the conditionals.** $P(\text{positive} \mid \text{sick})$ is 90%, but $P(\text{sick} \mid \text{positive})$ is 15%.
- **Using a prior of exactly 0 or 1.** No evidence can ever move it.
- **Counting the same evidence twice.** A second positive test multiplies the odds by 18 again only if its errors are independent of the first test's. If the same thing fools both, it adds little.

Used in [[Statistics - Monty Hall Problem]] and [[Statistics - Empirical Bayes]]. Part of [[Statistics - Overview]].
