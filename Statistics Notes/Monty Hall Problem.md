---
tags: [statistics, probability, puzzles]
updated: 2026-12-26
---
# Monty Hall Problem

There are three doors, with a car behind one and goats behind the others. You pick a door. The host, who knows where the car is, opens a different door to show a goat and offers you a switch. Should you take it?

**Yes. Switching wins 2/3 of the time and staying wins 1/3.**

## Why

Your first pick is right 1 time in 3, and opening a goat door doesn't change that, because the host can always do it. The other 2/3 has to sit behind the one door left.

| Car is behind | You pick | Host opens | Stay | Switch |
|---|---|---|---|---|
| Door 1 | Door 1 | 2 or 3 | wins | loses |
| Door 2 | Door 1 | 3 | loses | wins |
| Door 3 | Door 1 | 2 | loses | wins |

It is easier to feel with 100 doors. You pick one and the host opens 98 goats. The one door the host skipped is very suspicious.

## With Bayes' theorem

You pick door 1 and the host opens door 3.

| Car behind | Prior | Chance host opens door 3 | Product | Posterior |
|---|---|---|---|---|
| Door 1 | 1/3 | 1/2 | 1/6 | **1/3** |
| Door 2 | 1/3 | 1 | 1/3 | **2/3** |
| Door 3 | 1/3 | 0 | 0 | 0 |

See [[Bayes' Theorem]].

## The rules matter

The answer depends on how the host chooses, not only on what you see.

| Host's behavior | Switching wins |
|---|---|
| Knows, and always opens a goat door | 2/3 |
| Opens another door at random, and it happens to be a goat | 1/2 |
| Only offers a switch when you picked the car | 0 |

In the random case the goat is real evidence. It was more likely to appear if you already had the car, which exactly cancels the advantage.

## Check by simulation

Simulated with 400,000 games each: switching won 66.5% with a host who knows. With a random host, it won 49.9% of the games where a goat appeared.

## Common mistakes

- **"Two doors are left, so it's 50/50."** Two options are not always equally likely.
- **Leaving out the host's rule.** Without it, the puzzle has no single answer.

## History

Steve Selvin posed it in a 1975 letter to *The American Statistician*. It became famous in 1990 when Marilyn vos Savant answered it in *Parade*. About 10,000 readers wrote in, nearly 1,000 of them with PhDs, and most said she was wrong. She was right.

## Where I use it

- [[Philosophy]] card, under thought experiments: "switch or stay?"

## Sources

- [Monty Hall problem](https://en.wikipedia.org/wiki/Monty_Hall_problem)

Part of [[Statistics - Overview]].
