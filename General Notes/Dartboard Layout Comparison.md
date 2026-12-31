---
tags: [darts, math, optimization, frozen]
updated: 2026-12-31
summary: A new dartboard layout beats the standard one and Matt Parker's on most scores, but barely changes finishing
---
# Dartboard Layout Comparison

**A dartboard's number order can be improved, but it barely changes the chance of finishing.** A new layout is best or tied for best on 7 of 9 scores. This note compares the standard board, Matt Parker's redesign (the "Parker board") and that new layout, found by exact search. It started from Matt Parker's Stand-up Maths video.

Interactive version: [Dartboard penalty explorer](https://claude.ai/artifact/5gYrdVEf94y6vUgE2kZdzz) (private to my Claude account)

## The three boards

Clockwise from the top:

- **Standard:** 20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5
- **New:** 20, 1, 18, 5, 14, 9, 12, 7, 16, 3, 19, 4, 17, 6, 13, 8, 11, 10, 15, 2
- **Matt Parker's:** 20, 1, 16, 7, 14, 5, 15, 6, 17, 2, 19, 4, 18, 9, 13, 10, 11, 8, 12, 3

![[dartboard-penalties.png]]

The spokes show how much each pair of neighbors adds to the points lost per near miss. The boxes show what a dart aimed at triple 20 loses if it lands nearby.

## Scores

| Score | Better | Standard | New | Matt's |
|---|---|---|---|---|
| Points lost per near miss | Higher | 49.09 | **51.53** | 50.72 |
| Sideways penalty (max 200) | Higher | 198 | **200** | **200** |
| Diagonal penalty (max 2,708) | Higher | 2,662 | **2,696** | 2,664 |
| Balance (share in toughest half) | Lower | 59.6% | **55.5%** | 60.5% |
| Odd/even switches | Higher | 70% | **90%** | 80% |
| Checkout travel | Lower | 235 mm | **206 mm** | 242 mm |
| Target turn on checkouts | Lower | 51° | 55° | **49°** |
| Pro finishing chance | Higher | 78.2% | 78.2% | 78.2% |
| Club player finishing chance | Higher | **29.7%** | 29.4% | 29.4% |

The new board is best or tied for best on 7 of 9 (counting the three-way tie on pro finishing). The comparison favors it, because it was searched for using several of these scores (see [[Statistics - Linear Regression#Overfitting|overfitting]]). Matt was working to his own rules, including some not scored here.

## Checkout routes

![[dartboard-checkout-routes.png]]

The ten most common pro finishes, with thicker lines for more common ones. The number under each board is the average distance between targets.

## How the new board was chosen

It has the most points lost per near miss of any layout that meets all of these rules:

- 20 at the top and 19 at the bottom
- The full 200 sideways penalty
- 90% odd/even switches, the most a 200-penalty board can have
- At most 56% of the penalty in one half of the board

## Ideas worth keeping

- **Total penalty:** add up the differences between neighboring numbers. The maximum is 200, reached only when high numbers (11–20) and low numbers (1–10) alternate all the way round. That leaves 658,409,472,000 boards: the 10 high numbers fit their places in $10!$ ways and the low ones in $10!$, and dividing by the 20 ways to turn or flip a board leaves $(10!)^2/20$. ($10! = 10\times9\times\dots\times1$.)
- **Its weakness:** it ignores where the big gaps are and which numbers players aim at. That's why balance and pro weighting were added.
- **[[Statistics - Pareto Front|Pareto front]]:** the set of options where improving one goal means making another worse. The math finds the front, and choosing a point on it is a judgment call.
- **Layout and finishing:** a pro's misses nearly always stay inside the number they aimed at, so the layout barely changes their chance of finishing. It mostly changes how far they move between targets.

## Method and assumptions

- Near misses are weighted by where pros aim (a [[Statistics - Expected Value|weighted average]]): triple 20 68.3%, triple 19 16.1%, all doubles 9.7%, triple 18 4.5%, triple 17 1.4%.
- The doubles share includes the bullseye and is split evenly across the 20 doubles, because the source gives only one total.
- Diagonal misses count half as much as sideways ones.
- The diagonal penalty adds up, for every pair of neighbors $a$ and $b$, $2|3a-b| + 2|3b-a| + |2a-b| + |2b-a|$. That is a triple landing in either single next door, and a double landing in the one single next to it.
- Checkout scores use the ten most common pro finishes, about half of all legs: 40, 20, 32, 16, 36, 8, 24, 60, 10 and 25.
- Checkout routes are typical ones, such as 40 → 20 → 10, not logged throws.
- Finishing chance is simulated: the share of those ten finishes made within three darts, with the best choice of targets. The pro hits triple 20 with 41% of darts aimed at it, the club player with 9%.
- Shorter checkout travel is counted as easier.
- Target turn is how much the tilt of the target changes from one finishing shot to the next: 0° if both lie at the same angle, 90° at most.

## Sources

- [Skill models for professional darts players](https://www.researchgate.net/publication/368687944_An_Empirical_Bayes_Approach_for_Estimating_Skill_Models_for_Professional_Darts_Players): how often pros attempt each target (method explained in [[Statistics - Bayes' Theorem#Empirical Bayes]])
- [Darts Nightly checkout chart](https://dartsnightly.com/checkout-chart): finish counts from 664,688 pro legs since January 2023
