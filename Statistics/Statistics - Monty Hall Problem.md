---
tags: [statistics, probability, puzzles]
updated: 2026-12-27
---
# Statistics - Monty Hall Problem

Three doors hide one car and two goats. You pick a door. The host, who knows where the car is, always opens a different door with a goat, then offers you a switch. If he has two goat doors to choose from, he picks one at random. Should you switch?

**Yes. Switching wins 2/3 of the time.**

## The short reason

Your first pick is wrong 2 times in 3. When it is wrong, the host has to open the only other goat, so the car is behind the door that is left. Switching wins every time your first pick was wrong.

With 100 doors, the host opens 98 goats. Either you were right at 1 in 100, or the car is behind the one door he left shut.

## The same answer with Bayes' theorem

Say you picked door 1 and the host opened door 3. Put the car behind each door in turn and ask how likely he was to do that.

| If the car is behind | He can't open | He can open | Chance he opens door 3 |
|---|---|---|---|
| Door 1 | 1 (yours, car) | 2 or 3, at random | $\tfrac12$ |
| Door 2 | 1 (yours), 2 (car) | only 3 | $1$ |
| Door 3 | 1 (yours), 3 (car) | only 2 | $0$ |

The chances don't add up to 1 because each row is a separate "what if".

Every door started at $\tfrac13$. [[Statistics - Bayes' Theorem|Bayes' theorem]] says to multiply that by the chance above, then divide by the total:

| Car behind | Start × chance | Divided by the total, $\tfrac12$ |
|---|---|---|
| Door 1 (stay) | $\tfrac13 \times \tfrac12 = \tfrac16$ | $\tfrac13$ |
| Door 2 (switch) | $\tfrac13 \times 1 = \tfrac13$ | $\tfrac23$ |
| Door 3 | $\tfrac13 \times 0 = 0$ | $0$ |

## Why it isn't 50/50

Two doors are left, but the host was twice as likely to open door 3 if the car is behind door 2. Other host habits change those chances, and so the answer:

| Host | Chance of what you saw if car is behind 1 | If behind 2 | Switching wins |
|---|---|---|---|
| Knows, and always opens a goat door | $\tfrac12$ | $1$ | $\tfrac23$ |
| Opens door 2 or 3 at random, and it happens to be a goat | $\tfrac12$ | $\tfrac12$ | $\tfrac12$ |
| Only offers a switch when you picked the car | $\tfrac12$ | $0$ | $0$ |

## Test yourself

Suppose the host knows, but opens door 3 whenever the rules allow it. You pick door 1 and door 3 opens. Does switching still help?

**Answer:** no. Door 3 was certain to open whether the car is behind door 1 or 2, so they are equally likely. If he opens door 2 instead, the car must be behind door 3. Over all games, switching still wins $\tfrac23$.

## Sources

- [Monty Hall problem](https://en.wikipedia.org/wiki/Monty_Hall_problem)

Part of [[Statistics - Overview]].
