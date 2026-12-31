---
tags: [statistics, probability, puzzles]
updated: 2026-12-31
summary: Why switching doors wins 2 times in 3, and how the answer depends on the host
---
# Statistics - Monty Hall Problem

Three doors hide one car and two goats. You pick a door. The host, who knows where the car is, always opens a different door with a goat (at random if he has two), then offers a switch. Should you switch?

**Yes. Switching wins 2/3 of the time, and staying wins 1/3.**

![[monty-hall-cases.png|600]]

## The short reason

Your first pick is wrong 2 times in 3. When it is wrong, the host has to open the only other goat, so the car is behind the door that is left, and switching wins.

With 100 doors and 98 goats shown, your first pick is wrong, and switching wins, 99 times in 100.

## Why it isn't 50/50

Say you picked door 1 and the host opened door 3. Two doors are left, but he was twice as likely to open door 3 if the car is behind door 2. Other host habits change the answer.

What you saw is door 3 opening on a goat, then an offer to switch. A is the chance of that if the car is behind door 1, and B if it is behind door 2. [[Statistics - Bayes' Theorem|Bayes' theorem]] turns them into the chance that switching wins.

| Host | A | B | Switching wins, $\frac{B}{A+B}$ |
|---|---|---|---|
| Always opens a goat door | $\tfrac12$ | $1$ | $\tfrac23$ |
| Opens door 2 or 3 at random, and shows a goat | $\tfrac12$ | $\tfrac12$ | $\tfrac12$ |
| Only offers a switch when you picked the car, then opens 2 or 3 at random | $\tfrac12$ | $0$ | $0$ |

## Sources

- [Monty Hall problem](https://en.wikipedia.org/wiki/Monty_Hall_problem)
