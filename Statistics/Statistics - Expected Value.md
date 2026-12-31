---
tags: [statistics, probability, decisions]
updated: 2026-12-31
summary: The average result of a choice over many repeats, and the pot odds needed to call a bet
---
# Statistics - Expected Value

Expected value is the average result over many repeats of a choice. Multiply each outcome $x_i$ by its chance $p_i$ and add them up.

$$E[X] = \sum p_i\,x_i$$

For a bet that wins $W$ with chance $p$ and otherwise loses $L$, that is $pW - (1-p)L$.

A **weighted average** uses weights $w_i$ in place of chances and divides by their total:

$$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$

## Pot odds: the chance you need to call

$$\text{equity needed} = \frac{\text{call}}{\text{pot} + \text{bet} + \text{call}}$$

Equity is your chance of winning. At exactly this chance the expected value is zero, so call when yours is higher.

Odds compare what you win with what you pay: pot plus bet, to call.

| Bet, as a share of the pot | Odds | Equity needed |
|---|---|---|
| 1/4 | 5 to 1 | 16.7% |
| 1/2 | 3 to 1 | 25.0% |
| Full pot | 2 to 1 | 33.3% |
| Twice the pot | 1.5 to 1 | 40.0% |

## Common mistakes

- **Expecting it to happen.** A die averages 3.5 and never rolls it.
- **Ignoring the spread.** A good average doesn't help if one bad result takes you out of the game.
- **Averaging averages.** Weight each group's average by its size.

## Sources

- [Pot odds](https://en.wikipedia.org/wiki/Pot_odds)
