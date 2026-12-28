---
tags: [statistics, optimization, decisions]
updated: 2026-12-28
summary: How to find the options worth considering when goals trade off
---
# Statistics - Pareto Front

The Pareto front is the set of options worth considering when you have two or more goals that trade off. Once you set the goals, the front is exact.

Option A **dominates** option B when A is at least as good on every goal and better on at least one. Remove every dominated option to get the front. On the front, improving one goal always costs you another.

## Worked example: three dartboards

Scores from [[Dartboard Layout Comparison]]. Points lost should be high, because a good board punishes misses. Target turn, how far around the board players move their aim between finishing shots, should be low.

| Board | Points lost per near miss | Target turn | On the front? |
|---|---|---|---|
| New | **51.53** | 55° | yes, best on points |
| Matt's | 50.72 | **49°** | yes, best on turn |
| Standard | 49.09 | 51° | no, Matt's beats it on both |

Choosing between New and Matt's is up to you.

## The goals decide the answer

- **Swap target turn for balance**, how much of the total miss penalty falls in the board's toughest half (50% is perfectly even, lower is better). New (55.5%) beats Standard (59.6%) and Matt's (60.5%). It also wins on points, so it is the whole front.
- **Use all nine scores in that note.** Each board is the outright best at something, so all three stay. With enough goals, the front stops ruling anything out.

## Common mistakes

- **Calling every point on the front equally good.** One may still suit you better.
- **Forgetting the options you didn't list.** The front is only the best of what you compared.

## Test yourself

You want a cheap laptop with long battery life. A costs \$900 and lasts 10 hours, B \$1,100 and 9 hours, C \$1,300 and 14 hours. Which are on the front?

> [!success]- Answer
> A and C. A is cheaper than B and lasts longer, so it dominates B. C costs the most but lasts longest.

## Sources

- [Pareto front](https://en.wikipedia.org/wiki/Pareto_front)

The [[Statistics - 80-20 Rule|80-20 rule]] is a different idea named after the same economist, Vilfredo Pareto. Part of [[Statistics - Overview]].
