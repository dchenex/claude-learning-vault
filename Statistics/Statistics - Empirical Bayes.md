---
tags: [statistics, estimation]
updated: 2026-12-28
summary: Improving many noisy averages by pulling each one toward the group average
---
# Statistics - Empirical Bayes

A way to improve many noisy averages at once by pulling each one toward the group average. The less data behind an average, the harder it gets pulled.

It is [[Statistics - Bayes' Theorem|Bayes' theorem]] with the prior estimated from the group's own data, not chosen beforehand.

## The equation

For person $i$ with average $\bar{x}_i$ from $n_i$ results, and group average $\mu$, the improved estimate is:

$$\hat\theta_i = \mu + w_i(\bar{x}_i - \mu) \qquad w_i = \frac{\tau^2}{\tau^2 + \sigma^2/n_i}$$

- $\sigma^2$: the variance of one person's results (average squared distance from the mean)
- $\sigma^2/n_i$: the variance luck gives their average
- $\tau^2$: the variance of people's true averages (real differences)
- $w_i$: how much to trust that person's own average, from 0 to 1. It is the share of the variance that is real, not luck.

**Where $\tau^2$ comes from.** Averages differ through real differences plus luck. Measure their variance and subtract luck's part, $\sigma^2/n$, to get $\tau^2$ (0 if negative).

## Classic example: batting averages

Efron and Morris took 18 players' first 45 at-bats of 1970. The group average was .265. (Steps use unrounded values.)

1. **Luck:** for a yes/no result with chance $p$, the variance is $p(1-p)$. So $\sigma^2 \approx .265 \times .735 = .195$, and $\sigma^2/45 = .00433$.
2. **Variance of the 18 averages:** $.00550$. That is their summed squared distances from .265, .08244, divided by $18 - 3 = 15$. One is lost because the group average comes from the same data, and two more because $w$ would otherwise come out too low on average.
3. **Real differences:** $\tau^2 \approx .00550 - .00433 \approx .00116$.
4. **Trust:** $w = \frac{.00116}{.00116+.00433} \approx .212$.

Roberto Clemente's .400 became $.265 + .212\,(.400-.265) = .294$.

Against the rest of the season, the improved averages had about 3.5 times less total squared error, and were closer for 16 of 18 players.

For an imaginary .400 over 450 at-bats, only $n$ changes:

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

The calculation used the season's 206 songs, not just these players'.

- **Luck:** one player's songs typically land $\sigma \approx 5.2$ points from their average. Over 12 songs, luck alone gives an average a variance of about $5.2^2/12 \approx 2.3$.
- **Real differences:** the averages' measured variance is about 2.0. Subtracting luck's 2.3 leaves $-0.30$: less spread than luck predicts, so $\tau^2 = 0$.

Every $w$ is then 0, and everyone shrinks to the league average of **9.22**.

The standings fit pure luck. That doesn't prove everyone is equally good, only that about 12 songs each is too few to tell.

## Common mistakes

- **Shrinking unlike things together.** The group should be a fair comparison for each member.
- **Forgetting it's a trade.** It lowers total error, but truly exceptional people are pulled down too.
- **Using it on few people.** $\tau^2$ is then itself a poor guess.

## Test yourself

In the batting example, how many at-bats give a player's own average weight $\tfrac12$?

> [!success]- Answer
> About 168. At $w = \tfrac12$, $\sigma^2/n = \tau^2$ and $n = \sigma^2/\tau^2 = .195/.00116 \approx 168$.

## Sources

- [Efron and Morris, Stein's Paradox in Statistics (1977)](https://www.gwern.net/doc/statistics/bayes/1977-efron.pdf)
- [Haugh and Wang, skill models for professional darts players](https://arxiv.org/abs/2302.10750v3), used in [[Dartboard Layout Comparison]]

Part of [[Statistics - Overview]].
