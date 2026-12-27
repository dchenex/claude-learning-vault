---
tags: [statistics, probability, decisions]
updated: 2026-12-26
---
# Expected Value

The average result if you could repeat a choice many times. Multiply each outcome by its chance and add them up.

$$E[X] = \sum p_i\,x_i$$

A **weighted average** is the same sum, with weights in place of chances:

$$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$

## Worked example: calling a bet

You have a flush draw on the turn with one card to come. The pot is \$10, your opponent bets \$5, and calling costs \$5 to win \$15.

Nine of the 46 unseen cards complete the flush, so you win 19.6% of the time (assuming the flush wins, and with no more betting):

$$EV = 0.196(15) - 0.804(5) \approx -1.09$$

The call loses about a dollar on average. If the same bet were all-in on the flop, with two cards to come, the chance is 35.0% and the call is worth +\$1.99.

The break-even chance is what my [Texas Hold 'Em](https://docs.google.com/spreadsheets/d/1EPiwLm43jWfvLCO1xtxkTZ6kx4cUBcgfd2bdn3FGjbU/edit) sheet calls "equity needed":

$$\text{equity needed} = \frac{\text{call}}{\text{pot} + \text{bet} + \text{call}}$$

| Bet, as a share of the pot | Odds | Equity needed |
|---|---|---|
| 1/4 | 5 to 1 | 16.7% |
| 1/2 | 3 to 1 | 25.0% |
| Full pot | 2 to 1 | 33.3% |
| Twice the pot | 1.5 to 1 | 40.0% |

## Worked example: weighting darts

[[Dartboard Layout Comparison]] scores a board by the points lost on a near miss, weighted by how often pros aim at each target. Triple 20 gets 68.3% of the weight, so its neighbors matter about 49 times as much as triple 17's, which get 1.4%. Without the weights, a gap nobody aims near would count the same as the 1 and 5 beside the 20.

## Worked example: prisoner's dilemma

Years in prison for you, using the usual textbook numbers. Let $q$ be the chance the other person stays silent.

| You | They stay silent | They betray | Your expected years |
|---|---|---|---|
| Stay silent | 1 | 3 | $3 - 2q$ |
| Betray | 0 | 2 | $2 - 2q$ |

Betraying costs one year less whatever $q$ is, so each person betrays and both get 2 years instead of 1. What is best for each one is worse for the pair. If the game repeats, cooperation can pay, because the other person can respond later.

## Common mistakes

- **Expecting it to happen.** A die averages 3.5 and never rolls it.
- **Ignoring the spread.** Two bets can have the same expected value and very different risk.
- **Ignoring ruin.** A good average doesn't help if one bad result takes you out of the game.
- **Averaging averages.** Combine groups of different sizes with weights.

## Where I use it

- [[Dartboard Layout Comparison]], the pro-weighted scores
- [Texas Hold 'Em](https://docs.google.com/spreadsheets/d/1EPiwLm43jWfvLCO1xtxkTZ6kx4cUBcgfd2bdn3FGjbU/edit), "Pot Odds" tab
- [[Philosophy]] card, as the prisoner's dilemma

Part of [[Statistics - Overview]].
