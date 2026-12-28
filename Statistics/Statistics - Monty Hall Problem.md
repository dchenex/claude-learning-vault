---
tags: [statistics, probability, puzzles]
updated: 2026-12-28
summary: Why switching doors wins 2 times in 3, explained three ways
---
# Statistics - Monty Hall Problem

Three doors hide one car and two goats. You pick a door. The host, who knows where the car is, always opens a different door with a goat (at random if he has two), then offers a switch. Should you switch?

**Yes. Switching wins 2/3 of the time, and staying wins 1/3.**

## The short reason

Your first pick is wrong 2 times in 3. When it is wrong, the host has to open the only other goat, so the car is behind the door that is left, and switching wins.

With 100 doors and 98 goats shown, your first pick is wrong, and switching wins, 99 times in 100.

## The same answer with Bayes' theorem

Say you picked door 1 and the host opened door 3. How likely was that for each place the car could be?

| If the car is behind | He can't open | He can open | Chance he opens door 3 |
|---|---|---|---|
| Door 1 | 1 (yours, car) | 2 or 3, at random | $\tfrac12$ |
| Door 2 | 1 (yours), 2 (car) | only 3 | $1$ |
| Door 3 | 1 (yours), 3 (car) | only 2 | $0$ |

The chances don't add up to 1: each row is a separate "what if".

Every door started at $\tfrac13$. [[Statistics - Bayes' Theorem|Bayes' theorem]] says to multiply that by the chance above, then divide by the overall chance that he opens door 3, $\tfrac16+\tfrac13+0=\tfrac12$.

| Car behind | Start × chance | Divided by $\tfrac12$ |
|---|---|---|
| Door 1 (stay) | $\tfrac13 \times \tfrac12 = \tfrac16$ | $\tfrac13$ |
| Door 2 (switch) | $\tfrac13 \times 1 = \tfrac13$ | $\tfrac23$ |
| Door 3 | $\tfrac13 \times 0 = 0$ | $0$ |

## Why it isn't 50/50

Two doors are left, but the host was twice as likely to open door 3 if the car is behind door 2. Other host habits change the answer.

What you saw is door 3 opening on a goat, then an offer to switch. A is the chance of that if the car is behind door 1, and B if it is behind door 2.

| Host | A | B | Switching wins, $\frac{B}{A+B}$ |
|---|---|---|---|
| Always opens a goat door | $\tfrac12$ | $1$ | $\tfrac23$ |
| Opens door 2 or 3 at random, and shows a goat | $\tfrac12$ | $\tfrac12$ | $\tfrac12$ |
| Only offers a switch when you picked the car, then opens 2 or 3 at random | $\tfrac12$ | $0$ | $0$ |

## Test yourself

Suppose the host opens door 3 whenever the rules allow it. You pick door 1, and he does. Does switching help?

> [!success]- Answer
> No. Door 3 was certain to open with the car behind door 1 or 2, so they are equally likely.

## Sources

- [Monty Hall problem](https://en.wikipedia.org/wiki/Monty_Hall_problem)

Part of [[Statistics - Overview]].
