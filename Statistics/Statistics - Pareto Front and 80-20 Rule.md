---
tags: [statistics, optimization, decisions]
updated: 2026-12-27
---
# Statistics - Pareto Front and 80-20 Rule

These two different ideas are both named after the economist Vilfredo Pareto.

| | Pareto front | 80-20 rule (Pareto principle) |
|---|---|---|
| Question | Which options are worth considering? | Where is most of the effect? |
| Needs | two or more goals that trade off | one quantity, such as sales or defects |
| Kind of claim | exact, once the goals are set | a rough pattern that may not hold |

## Pareto front

Option A **dominates** option B when A is at least as good on every goal and better on at least one. Remove every dominated option to get the front. On the front, improving one goal always costs you another.

### Worked example: three dartboards

Scores from [[Dartboard Layout Comparison]]. Points lost should be high, because a good board punishes misses. Target turn, how far around the board players move their aim between finishing shots, should be low.

| Board | Points lost per near miss | Target turn | On the front? |
|---|---|---|---|
| New | **51.53** | 55° | yes, best on points |
| Matt's | 50.72 | **49°** | yes, best on turn |
| Standard | 49.09 | 51° | no, Matt's beats it on both |

Choosing between New and Matt's is up to you.

**The goals decide the answer:**

- **Swap target turn for balance**, how much of the total miss penalty falls in the board's toughest half (50% is perfectly even, lower is better). New (55.5%) beats Standard (59.6%) and Matt's (60.5%). It also wins on points, so it is the whole front.
- **Use all nine scores in that note.** Each board is the outright best at something, so all three stay. With enough goals, the front stops ruling anything out.

## 80-20 rule

Roughly 80% of the effect often comes from 20% of the causes. Pareto noticed it in land: 20% of the people owned about 80% of Italy's.

To use it, sort causes from largest to smallest and work down until each new one adds little.

### Worked example: does it hold for my data?

If all were equal, the top 20% would account for 20%. The rule says 80%.

| Data | Top 20% | Accounts for | 80-20? |
|---|---|---|---|
| Artists in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) | 189 of 946 | 60% of 2,300 songs | weaker |
| Songs in Music League, [GTML Season 2](https://drive.google.com/file/d/1tHUbzanC8e5uE5P3aueYbLVccmWGkLhV/view) | 41 of 206 | 37% of points | no |

In Spotispy, 599 of the 946 artists appear only once, so few dominate. You could drop 460 of those artists and keep 80% of the songs, which leaves 486, or 51% of the artists. In Music League, votes cap how many points a song can win, so points can't pile up.

## Common mistakes

- **Calling every point on the front equally good.** One may still suit you better.
- **Forgetting the options you didn't list.** The front is only the best of what you compared.
- **Assuming 80-20 without checking.** The numbers needn't add up to 100 either: 5% of causes could give 90% of the effect.
- **Ignoring the other 80% of causes.** Small ones can still be essential or cheap to fix.

## Test yourself

You want a cheap laptop with long battery life. A costs \$900 and lasts 10 hours, B \$1,100 and 9 hours, C \$1,300 and 14 hours. Which are on the front?

> [!success]- Answer
> A and C. A is cheaper than B and lasts longer, so it dominates B. C costs the most but lasts longest.

## Sources

- [Pareto principle](https://en.wikipedia.org/wiki/Pareto_principle)
- [Pareto front](https://en.wikipedia.org/wiki/Pareto_front)

Part of [[Statistics - Overview]].
