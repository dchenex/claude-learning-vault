---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-28
summary: How the work a method needs grows with input size, plus two limits, the halting problem and P vs NP
written_by: ai
---
# Computation - Big O and Computing Limits

Explains part of my [[Computation]] card (card 4, back).

## Big O

Big O says how work grows with input size $n$. It ignores constant factors.

| Growth | Example | Time for a million items | Why |
|---|---|---|---|
| $2^n$ | Every subset | Hopeless: **60** items take 37 years | Each item is in or out, so one more doubles the count |
| $n^2$ | Bubble, insertion, selection sort | 17 min | Compare up to every pair |
| $n\log n$ | Merge, quick, heap sort | 0.02 s | Merge sort doubles the length of its sorted pieces each round: $\log n$ rounds of $n$ items |
| $n$ | Counting, radix sort | 0.001 s | Tally values or go digit by digit. Only for values with a small range or few digits, like ages. |
| $\log n$ | Binary search | 0.00000002 s | Each step halves what is left of a sorted list |
| $1$ | Hash lookup | 0.000000001 s | A formula turns the item's name into its storage place |

**Times** are for typical input at a billion steps a second. So $n^2$ is $(10^6)^2 = 10^{12}$ steps, or 1,000 s (17 min). For 60 items, $2^{60} \approx 1.153 \times 10^{18}$ steps, or $1.153 \times 10^9$ s. A year is $3.156 \times 10^7$ s, so that is about 37 years.

**$\log n$** is how many times you can halve $n$ before reaching 1. For a million it is about 20, since $2^{20} \approx 1$ million. So $n\log n$ is 20 million steps.

### Halting problem

Can one program tell, for every program, whether it will ever stop? No.

Suppose such a checker existed. Write a program that asks it "will I stop?", then does the opposite: told "it stops", it loops forever; told "it loops", it stops. The checker is wrong either way, so it can't exist.

### P vs NP

If an answer is quick to check, must it also be quick to find? Most experts think not, but nobody has proved it.

- **P:** problems that are quick to solve. The time grows like a power of $n$, such as $n^2$, not like $2^n$.
- **NP:** problems whose answers are quick to check, such as a large sudoku.

If they were the same, much [[Computation - Encryption|encryption]] could fail: checking a guessed key is quick, so finding the right one could be too.

## Test yourself

A task takes 1 second for 1,000 items. How long for 10,000 if it grows as $n$? As $n^2$?

*Answer:* 10 seconds, 100 seconds. Ten times the items means $10^2 = 100$ times the work for $n^2$.

## Sources

- [Sort performance](https://textbooks.cs.ksu.edu/cc310/06-search-sort/21-sort-performance/), Kansas State University
- [P vs NP](https://www.claymath.org/millennium/p-vs-np/), Clay Mathematics Institute
- [Computability](https://plato.stanford.edu/entries/computability/), Stanford Encyclopedia of Philosophy
