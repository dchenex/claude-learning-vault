---
tags: [statistics, probability, decisions]
updated: 2026-12-28
summary: The average result of a choice over many repeats, with poker examples
---
# Statistics - Expected Value

Expected value is the average result over many repeats of a choice. Multiply each outcome $x_i$ by its chance $p_i$ and add them up.

$$E[X] = \sum p_i\,x_i$$

A **weighted average** uses weights $w_i$ in place of chances and divides by their total:

$$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$

## Worked example: calling a bet

Counting the table, you have four cards of one suit and need a fifth for a flush, with one card to come. The pot is \$10, your opponent bets \$5, and calling costs \$5 to win \$15.

You have seen 6 of the 52 cards (your 2 and 4 on the table). Of the 46 left, 9 complete the flush (13 in the suit minus your 4), so you win $\tfrac{9}{46}=19.6\%$ of the time, assuming the flush wins and betting ends:

$$EV = \tfrac{9}{46}(15) - \tfrac{37}{46}(5) \approx -1.09$$

The call loses about a dollar on average.

**With two cards to come**, only 3 are on the table, so 47 are unseen and 38 of them miss. You win unless both cards miss: $1-\tfrac{38}{47}\times\tfrac{37}{46}=35.0\%$. If the \$5 is all-in, so it buys both cards, the call is worth $0.350(15)-0.650(5) \approx +2$ dollars.

## Pot odds: the chance you need to call

$$\text{equity needed} = \frac{\text{call}}{\text{pot} + \text{bet} + \text{call}}$$

At this chance of winning, the expected value is zero, so call when yours is higher. Here it is $\frac{5}{10+5+5}=25\%$, so 19.6% is a fold and 35.0% is a call. "Equity needed" is the name in my [Texas Hold 'Em](https://docs.google.com/spreadsheets/d/1EPiwLm43jWfvLCO1xtxkTZ6kx4cUBcgfd2bdn3FGjbU/edit) sheet.

Odds compare what you win with what you pay, here \$15 to \$5, or 3 to 1.

| Bet, as a share of the pot | Odds | Equity needed |
|---|---|---|
| 1/4 | 5 to 1 | 16.7% |
| 1/2 | 3 to 1 | 25.0% |
| Full pot | 2 to 1 | 33.3% |
| Twice the pot | 1.5 to 1 | 40.0% |

## Worked example: weighting darts

[[Dartboard Layout Comparison]] scores a board by the points lost on near misses. Each target's weight is its share of pro aims, such as 68.3% for triple 20. Here are two of its five targets on the standard board, counting only sideways misses into the neighboring triples:

| Aim | Points lost on each side | Average | Weight | Average × weight |
|---|---|---|---|---|
| Triple 20 (60) | triple 1: $60-3=57$, triple 5: $60-15=45$ | 51 | 0.683 | 34.8 |
| Triple 17 (51) | triple 2: $51-6=45$, triple 3: $51-9=42$ | 43.5 | 0.014 | 0.6 |

A triple 17 miss costs 85% as much but adds under 2% as much, because pros rarely aim there.

## Worked example: prisoner's dilemma

In the [[Philosophy - Thought Experiments|prisoner's dilemma]], staying quiet costs you 1 year if the other person does too and 10 if they betray you. Betraying costs 0 or 5. Let $q$ be the chance that they stay quiet.

| You | Your expected years |
|---|---|
| Stay quiet | $1q+10(1-q)=10-9q$ |
| Betray | $0q+5(1-q)=5-5q$ |

Betraying saves you $5-4q$ years, at least 1 whatever $q$ is. So both betray and get 5 years instead of 1.

## Common mistakes

- **Expecting it to happen.** A die averages 3.5 and never rolls it.
- **Ignoring the spread.** A good average doesn't help if one bad result takes you out of the game.
- **Averaging averages.** Weight each group's average by its size.

## Test yourself

The pot is \$30, your opponent bets \$10, and you win 25% of the time. Should you call?

> [!success]- Answer
> Yes. You need $\frac{10}{30+10+10}=20\%$. The call is worth $0.25(40)-0.75(10)=2.50$ dollars on average.

Part of [[Statistics - Overview]].
