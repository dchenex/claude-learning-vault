---
tags: [statistics, estimation]
updated: 2026-12-27
---
# Statistics - Empirical Bayes

A way to improve many noisy averages at once by pulling each one toward the group average. The less data behind an average, the harder it gets pulled.

It is [[Statistics - Bayes' Theorem|Bayes' theorem]] with one twist: the prior is estimated from the group's own data instead of being chosen beforehand.

## The equation

For person $i$ with average $\bar{x}_i$ from $n_i$ results, and group average $\mu$, the improved estimate is:

$$\hat\theta_i = \mu + w_i(\bar{x}_i - \mu) \qquad w_i = \frac{\tau^2}{\tau^2 + \sigma^2/n_i}$$

- $\sigma^2$: how much one person's results vary
- $\tau^2$: how much people really differ from each other
- $w_i$: how much to trust that person's own average, from 0 to 1

**Where $\tau^2$ comes from.** Averages differ for two reasons: real differences and luck. Luck alone gives them a variance of about $\sigma^2/n$. So measure the variance of the averages and subtract that. What is left is $\tau^2$, or 0 if the result is negative.

## Classic example: batting averages

Efron and Morris took 18 players' first 45 at-bats of the 1970 season. The group average was .265 and $w$ came out at .212, so Roberto Clemente's .400 became:

$$.265 + .212\,(.400 - .265) = .294$$

Against the rest of the season, the shrunken averages had about 3.5 times less total squared error than the raw ones, and were closer for 16 of 18 players.

Now imagine another player who hit .400 over 450 at-bats. Here $\sigma^2 \approx .195$, and $w = .212$ corresponds to $\tau^2 \approx .00116$:

| At-bats | $\sigma^2/n$ | $w$ | Raw | Improved |
|---|---|---|---|---|
| 45 | .00433 | .21 | .400 | .294 |
| 450 | .00043 | .73 | .400 | .363 |

## Worked example: Music League Season 2

Who is the best song picker in [GTML Season 2](https://drive.google.com/file/d/1tHUbzanC8e5uE5P3aueYbLVccmWGkLhV/view)? Five players, by raw average points per song:

| Player | Songs | Average |
|---|---|---|
| Kevin Y | 10 | 12.10 |
| Lindy | 11 | 11.55 |
| Tran | 12 | 11.08 |
| Me | 12 | 8.33 |
| Skyler | 8 | 6.63 |

One player's songs vary a lot: $\sigma \approx 5.2$ points over all 206 songs. With about 12 songs each, luck alone gives averages a variance of about $5.2^2/12 \approx 2.3$. Subtracting luck from the variance of all the players' averages left $-0.30$, so $\tau^2 = 0$. Every $w$ is then 0, and everyone shrinks to the league average of **9.22**.

The standings fit pure luck. That doesn't prove everyone is equally good, only that about 12 songs each is too few to tell.

## Common mistakes

- **Shrinking unlike things together.** The group should be a fair comparison for each member.
- **Forgetting it's a trade.** It lowers total error, but a truly exceptional person is pulled down too.
- **Using it on only a few people.** $\tau^2$ is then itself a poor guess.

## Sources

- [Efron and Morris, Stein's Paradox in Statistics (1977)](https://www.gwern.net/doc/statistics/bayes/1977-efron.pdf)
- [Haugh and Wang, skill models for professional darts players](https://arxiv.org/abs/2302.10750v3), used in [[Dartboard Layout Comparison]]

Part of [[Statistics - Overview]].
