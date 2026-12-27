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

Option A **dominates** option B when A is at least as good on every goal and better on at least one. Remove every dominated option, and what is left is the front. On the front, improving one goal always costs you another.

### Worked example: three dartboards

Scores from [[Dartboard Layout Comparison]]. A good board punishes misses, so points lost should be high. Target turn, the angle from one checkout target to the next, should be low so that players move their aim less.

| Board | Points lost per near miss | Target turn | On the front? |
|---|---|---|---|
| New | **51.53** | 55° | yes, best on points |
| Matt's | 50.72 | **49°** | yes, best on turn |
| Standard | 49.09 | 51° | no, Matt's beats it on both |

Standard is ruled out. Choosing between New and Matt's is up to you.

**The goals decide the answer:**

- **Swap target turn for balance**, the share of the penalty in the board's toughest half (New 55.5%, Standard 59.6%, Matt's 60.5%, lower is better). New wins both goals, so it is the whole front.
- **Use all nine scores in that note.** Each board beats each of the others on something, so all three are on the front. With enough goals, the front stops ruling anything out.

## 80-20 rule

Roughly 80% of the effect often comes from 20% of the causes. Pareto noticed it in land: about 80% of Italy's was owned by 20% of the people.

To use it, sort the causes from largest to smallest and work down until each new one adds little.

### Worked example: does it hold for my data?

| Data | Top 20% account for | 80-20? |
|---|---|---|
| Artists in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) (946 artists, 2,300 songs) | 60% of songs | weaker |
| Songs in Music League, [GTML Season 2](https://drive.google.com/file/d/1tHUbzanC8e5uE5P3aueYbLVccmWGkLhV/view) (206 songs) | 37% of points | no |

In Spotispy, 599 of the 946 artists appear only once, so it takes 51% of the artists to cover 80% of the songs. In Music League, the votes cap how many points a song can win, so points can't pile up.

## Common mistakes

- **Calling every point on the front equally good.** None dominates another, but one may suit you better.
- **Forgetting the options you didn't list.** The front is only the best of what you compared.
- **Assuming 80-20 without checking.** It is a pattern, not a law. The two numbers needn't add up to 100: 5% of the causes could give 90% of the effect.
- **Ignoring the other 80% of causes.** Small ones can still be essential or cheap to fix.

## Sources

- [Pareto principle](https://en.wikipedia.org/wiki/Pareto_principle)
- [Pareto front](https://en.wikipedia.org/wiki/Pareto_front)

Part of [[Statistics - Overview]].
