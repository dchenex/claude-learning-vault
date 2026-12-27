---
tags: [statistics, probability, decisions]
updated: 2026-12-27
---
# Statistics - Expected Value

Expected value is the average result over many repeats of a choice. Multiply each outcome by its chance and add them up.

$$E[X] = \sum p_i\,x_i$$

A **weighted average** uses weights in place of chances and divides by their total:

$$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$

## Worked example: calling a bet

You have a flush draw on the turn with one card to come. The pot is \$10, your opponent bets \$5, and calling costs \$5 to win \$15.

Nine of the 46 unseen cards complete the flush, so you win 19.6% of the time (assuming the flush wins and betting ends):

$$EV = \tfrac{9}{46}(15) - \tfrac{37}{46}(5) \approx -1.09$$

The call loses about a dollar on average. If the bet were all-in on the flop, with two cards to come, the chance would be 35.0% ($1 - \tfrac{38}{47} \times \tfrac{37}{46}$) and the call would be worth +\$1.99.

**The shortcut.** Set $p\,(\text{pot} + \text{bet}) - (1 - p)\,\text{call} = 0$ and solve for $p$. This is the break-even chance of winning, which my [Texas Hold 'Em](https://docs.google.com/spreadsheets/d/1EPiwLm43jWfvLCO1xtxkTZ6kx4cUBcgfd2bdn3FGjbU/edit) sheet calls "equity needed":

$$\text{equity needed} = \frac{\text{call}}{\text{pot} + \text{bet} + \text{call}} = \frac{5}{10 + 5 + 5} = 25\%$$

So 19.6% is a fold and 35.0% is a call. For other bet sizes (odds are what you win against what you pay):

| Bet, as a share of the pot | Odds | Equity needed |
|---|---|---|
| 1/4 | 5 to 1 | 16.7% |
| 1/2 | 3 to 1 | 25.0% |
| Full pot | 2 to 1 | 33.3% |
| Twice the pot | 1.5 to 1 | 40.0% |

## Worked example: weighting darts

[[Dartboard Layout Comparison]] scores a board by the points lost on near misses, weighted by where pros aim. For two of its five targets on the standard board, counting only sideways misses:

| Aim | Lands in | Average loss | Weight | Adds to score |
|---|---|---|---|---|
| Triple 20 | triple 1 or 5 | $(57 + 45)/2 = 51$ | 0.683 | 34.8 |
| Triple 17 | triple 2 or 3 | $(45 + 42)/2 = 43.5$ | 0.014 | 0.6 |

A triple 17 miss costs 85% as much but adds under 2% as much to the score, because pros rarely aim there.

## Worked example: prisoner's dilemma

These are your years in prison, so lower is better. Let $q$ be the chance the other person stays silent.

| You | They stay silent | They betray | Your expected years |
|---|---|---|---|
| Stay silent | 1 | 3 | $1q + 3(1 - q) = 3 - 2q$ |
| Betray | 0 | 2 | $0q + 2(1 - q) = 2 - 2q$ |

Betraying saves you a year whatever $q$ is, so both betray and get 2 years instead of 1.

## Common mistakes

- **Expecting it to happen.** A die averages 3.5 and never rolls it.
- **Ignoring the spread.** A good average doesn't help if one bad result takes you out of the game.
- **Averaging averages.** Weight each group's average by its size.

Part of [[Statistics - Overview]].
