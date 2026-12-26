---
tags: [statistics, estimation]
updated: 2026-12-26
---
# Empirical Bayes

A way to improve many noisy averages at once by pulling each one toward the group average. The less data behind an average, the harder it gets pulled.

It is [[Bayes' Theorem]] with one twist: the prior is estimated from the group's own data instead of being chosen beforehand.

## The equation

For person $i$ with average $\bar{x}_i$ from $n_i$ results, and group average $\mu$:

$$\hat\theta_i = \mu + w_i(\bar{x}_i - \mu) \qquad w_i = \frac{\tau^2}{\tau^2 + \sigma^2/n_i}$$

- $\tau^2$: how much people really differ from each other
- $\sigma^2$: how much one person's results vary
- $w_i$: how much to trust that person's own average, from 0 to 1

Lots of data or big real differences push $w$ toward 1. Little data or mostly noise push it toward 0.

## Classic example: batting averages

Efron and Morris took 18 players' first 45 at-bats of the 1970 season and shrank each average toward the group's .265:

$$z = .265 + .212\,(y - .265)$$

Roberto Clemente's .400 became .294. Against the rest of the season, the shrunken averages had about 3.5 times less total squared error than the raw ones, and were closer for 16 of the 18 players.

## Worked example: Music League Season 2

Who is the best song picker in [GTML Season 2](https://drive.google.com/file/d/1tHUbzanC8e5uE5P3aueYbLVccmWGkLhV/view)? By raw average points per song:

| Player | Songs | Average |
|---|---|---|
| Kevin Y | 10 | 12.10 |
| Lindy | 11 | 11.55 |
| Tran | 12 | 11.08 |
| Me | 12 | 8.33 |
| Skyler | 8 | 6.63 |

Working out the two variances over all 206 songs:

- One player's songs vary a lot: $\sigma \approx 5.2$ points
- The spread between players' averages is no bigger than that alone would cause, so the estimate of $\tau^2$ is 0

With $\tau^2 = 0$, every $w$ is 0 and everyone shrinks to the league average of **9.22**. As a second check, I shuffled the points among the songs within each round 10,000 times. The gaps between players came out at least this large in 65% of the shuffles.

So the season's standings fit pure luck. That doesn't prove everyone is equally good. It means about 12 songs each is too few to tell.

## Where I use it

The darts paper behind [[Dartboard Layout Comparison]] uses this method. Pros throw thousands of darts at triple 20 and few at some other targets, so the authors say "we do not have enough data for some player / target-region combinations". They borrow strength from all 16 players to fill the gaps.

## Common mistakes

- **Shrinking unlike things together.** The group should be a fair comparison for each member.
- **Forgetting it's a trade.** It lowers total error, but a truly exceptional person is pulled down too.
- **Using it with few groups.** With only a handful, $\tau^2$ is itself a poor guess.
- **Reading a zero as proof.** An estimate of $\tau^2 = 0$ means no difference was detected.

## Method and assumptions

- Season 2 variances come from a one-way analysis of variance on the "Song Totals" tab. The between-player estimate was slightly negative ($-0.30$) and was set to 0.
- The four players with only 1 or 2 songs are included in the calculation.

## Sources

- [Haugh and Wang, skill models for professional darts players](https://arxiv.org/abs/2302.10750v3)
- [Efron and Morris, Stein's Paradox in Statistics (1977)](https://www.gwern.net/doc/statistics/bayes/1977-efron.pdf)

Related: [[Hypothesis Testing]]. Part of [[Statistics - Overview]].
