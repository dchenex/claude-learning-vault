---
tags: [statistics, decisions]
updated: 2026-12-28
summary: When a few causes produce most of the effect, and how to check whether your data does this
---
# Statistics - 80-20 Rule

Roughly 80% of the effect often comes from 20% of the causes. It is a rough pattern, not a law. The economist Vilfredo Pareto noticed it in land: 20% of the people owned about 80% of Italy's.

To use it, pick one quantity, such as sales or defects. Sort its causes from largest to smallest and work down until each new one adds little.

## Worked example: does it hold for my data?

If all were equal, the top 20% would account for 20%. The rule says 80%.

| Data | Top 20% | Accounts for | 80-20? |
|---|---|---|---|
| Artists in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) | 189 of 946 | 60% of 2,300 songs | weaker |
| Songs in Music League, [GTML Season 2](https://drive.google.com/file/d/1tHUbzanC8e5uE5P3aueYbLVccmWGkLhV/view) | 41 of 206 | 37% of points | no |

In Spotispy, 80% was out of reach. Every artist has at least one song, so the bottom 757 hold at least 757 of the 2,300 (33%), and the top 20% can't pass 67%. Of the 599 artists with just one song, you could drop 460 and keep 80% of the songs, which leaves 486, or 51% of the artists. In Music League, votes cap how many points a song can win, so points can't pile up.

## Common mistakes

- **Assuming 80-20 without checking.** The numbers needn't add up to 100 either: 5% of causes could give 90% of the effect.
- **Ignoring the other 80% of causes.** Small ones can still be essential or cheap to fix.

## Test yourself

Ten customers spend \$50, \$20, \$10, \$5, \$5, \$4, \$2, \$2, \$1 and \$1. Does the 80-20 rule hold?

> [!success]- Answer
> Not quite. The top 20% is two customers, who spend \$70 of the \$100. It takes three of them, or 30%, to reach 80%.

## Sources

- [Pareto principle](https://en.wikipedia.org/wiki/Pareto_principle)

The [[Statistics - Pareto Front|Pareto front]] is a different idea named after the same person. Part of [[Statistics - Overview]].
