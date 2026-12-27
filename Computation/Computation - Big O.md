---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: How work grows with size, plus the halting problem and P vs NP.
written_by: ai
---
# Computation - Big O

Explains this section of my card: [[Computation#Big O|Big O]]. Part of [[Computation - Overview]].

Big O describes how work *grows*, not how long it takes. It ignores constant factors, because at large sizes the growth rate wins.

At a billion steps per second, for a million items:

| Growth | Time | Why it has this shape |
|---|---|---|
| $1$ | instant | Goes straight to the spot |
| $\log n$ | 20 steps | Halves what's left each time |
| $n$ | 1 ms | Looks at each item once |
| $n\log n$ | 0.02 s | Splits in halves, with one pass per level |
| $n^2$ | 17 minutes | Compares each item with every other |
| $2^n$ | 37 years for just **60** items | Each new item doubles the work |

**The examples**

- **Every subset:** each item is in or out, so $2^n$ choices.
- **Bubble, insertion, selection sort:** nested loops. Insertion sort is still the best choice for short or nearly sorted lists.
- **Merge, quick, heap sort:** about as fast as sorting by comparison can be. That limit is proven.
- **Counting, radix sort:** beat the limit by not comparing. They need keys such as whole numbers in a known range.
- **Binary search:** like finding a word in a paper dictionary. The list must already be sorted.
- **Hash lookup:** computes where the item is stored.

The card says "typical" for a reason. Quick sort can fall to $n^2$ on unlucky input, and hash lookup to $n$ when many items land in one slot.

**Halting problem: will it ever stop?** No program can answer this for every program. Suppose one could, called H. Write a program that asks H about itself and does the opposite: if H says "stops", it loops forever. Either way H is wrong. It is the liar paradox in code (see [[Philosophy - Thought Experiments]]). So no perfect bug-finder can exist.

**P vs NP: easy check, easy solve?** A finished sudoku is quick to check but slow to solve. P is the set of problems that are quick to solve, and NP those quick to *check*. Are they the same? Most experts think not, but nobody has proved it, and there is a \$1 million prize. If they were equal, and the method practical, most public key encryption would fail.
