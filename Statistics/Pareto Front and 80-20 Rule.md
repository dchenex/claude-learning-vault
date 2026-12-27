---
tags: [statistics, optimization, decisions]
updated: 2026-12-26
---
# Pareto Front and 80-20 Rule

Two different ideas that share a name. Both are named after Vilfredo Pareto, an Italian economist.

| | Pareto front | 80-20 rule (Pareto principle) |
|---|---|---|
| Question | Which options are worth considering? | Where is most of the effect? |
| About | trade-offs between goals | how unevenly things are spread |
| Needs | two or more goals | one quantity, such as sales or defects |
| Kind of claim | exact, once the goals are set | a rough pattern that may not hold |
| Use it to | throw out options that lose on everything | decide what to work on first |

## Pareto front

An option is on the front if nothing else beats it on one goal without losing on another. Option A **dominates** option B when A is at least as good on every goal and better on at least one. The front is everything left after removing the dominated options.

### Worked example: three dartboards

Scores from [[Dartboard Layout Comparison]]. For points lost, higher is better, since a miss should cost more. For target turn, lower is better.

| Board | Points lost per near miss | Target turn | On the front? |
|---|---|---|---|
| New | **51.53** | 55° | yes, best on points |
| Matt's | 50.72 | **49°** | yes, best on turn |
| Standard | 49.09 | 51° | no, Matt's beats it on both |

Choosing between New and Matt's is a judgment call about which goal matters more. The math can't settle that, but it does rule out Standard.

### The goals decide the answer

- **Swap target turn for balance** (New 55.5%, Standard 59.6%, Matt's 60.5%, lower is better). Now New beats both others on both goals and is the whole front.
- **Use all nine scores from that note.** All three boards are on the front, because each is best at something. Standard is saved by its club player finishing chance.

Adding goals usually grows the front, until nearly everything is on it and it stops helping.

### Common mistakes

- **Calling every point on the front equally good.** They are only impossible to rank without choosing a preference.
- **Adding goals together first.** A weighted total picks one point and hides the trade-off, and it can miss options in a dent in the front.
- **Forgetting the options you didn't list.** The front is only the best of what you compared.

## 80-20 rule

Roughly 80% of the effect often comes from 20% of the causes. In 1906 Pareto noted that about 80% of Italy's land was owned by 20% of the people. In 1941 Joseph Juran took the idea into quality control, and called it "the vital few and the useful many".

It is a pattern seen in many places, not a law. The two numbers don't have to add up to 100, because they measure different things. 90% of the effect could come from 5% of the causes.

It appears exactly when sizes follow a Pareto distribution with the right shape:

$$P(X > x) = \left(\frac{x_m}{x}\right)^{\alpha} \qquad \alpha = \log_4 5 \approx 1.16$$

### Worked example: does it hold for my data?

| Data | Top 20% account for | 80-20? |
|---|---|---|
| Artists in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) (946 artists, 2,300 songs) | 60% of songs | weaker |
| Songs in [GTML Season 2](https://drive.google.com/file/d/1tHUbzanC8e5uE5P3aueYbLVccmWGkLhV/view) (206 songs) | 37% of points | no |

For Spotispy it takes 51% of the artists to cover 80% of the songs, because 599 of the 946 artists appear only once. For Music League the votes cap how many points a song can win, so the points can't pile up.

### How to use it

1. List the causes and measure each one's effect.
2. Sort from largest to smallest.
3. Add up the running share.
4. Look for where the curve flattens. Work on what comes before it.

### Common mistakes

- **Assuming it without checking.** Sort the data first, as above.
- **Ignoring the other 80%.** Small causes can still be essential, or cheap to fix.
- **Dropping causes by size alone.** Rare problems can be the serious ones.

## Using them together

The 80-20 rule narrows down what to work on. The Pareto front then narrows down which solutions to consider.

## Method and assumptions

- Spotispy counts use the first artist credited on each song, over all 23 people.
- Music League uses total points per song from the "Song Totals" tab.

## Sources

- [Pareto principle](https://en.wikipedia.org/wiki/Pareto_principle)
- [Pareto front](https://en.wikipedia.org/wiki/Pareto_front)

Part of [[Statistics - Overview]].
