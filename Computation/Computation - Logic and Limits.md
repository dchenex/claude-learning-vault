---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: What computers can do, how fast, and what they can't
written_by: ai
---
# Computation - Logic and Limits

Explains my [[Computation]] card (card 4, back). See also [[Computation - Encryption and QR Codes]] and [[Computation - Timeline]].

## Logic gates

A gate takes in 0s and 1s and gives out a single 0 or 1.

| Gate | Output is 1 when | Formula |
|---|---|---|
| AND | Both are 1 | $A \land B$ |
| OR | At least one is 1 | $A \lor B$ |
| NOT | The input is 0 | $\neg A$ |
| NAND | Not both are 1 | $\neg(A \land B)$ |

The small circle on a symbol means "flip the output".

**Why NAND is there:** every other gate can be built from it. Feed it the same input twice and you get NOT:

$$\neg A = A \text{ NAND } A$$

Put that NOT after a NAND and you have AND. Put one on each input and you have OR.

**How gates add.** In binary, $1 + 1 = 10$. The left digit (the carry) is $A \land B$. The right digit is 1 when exactly one input is 1. Chain this and you can add any numbers.

## Computing equations

**Entropy.** The average surprise in a message, in bits, where $p$ is the probability of each outcome. A fair coin gives 1 bit, a certain outcome 0. It is the limit on how far data can be compressed. See [[Statistics - Entropy]].

$$H = -\sum p\log_2 p$$

**De Morgan's law.** "Not both" means "at least one isn't". "Not rich and famous" means not rich, or not famous.

$$\neg(A \land B) = \neg A \lor \neg B$$

**Moore's law.** The transistors on a chip, $N$, double about every two years from a starting count $N_0$. It is a trend, not a law of nature, and it is slowing. After $t = 10$ years, that is $2^5 = 32$ times.

$$N = N_0\,2^{t/2\,\text{yr}}$$

**Nyquist sampling.** To record a wave, the sample rate $f_s$ must be over twice its highest frequency $f_{max}$, or it shows up as a false lower frequency. That is why wheels seem to spin backwards on film. Hearing stops at 20 kHz, so CDs sample at 44.1 kHz.

$$f_s > 2f_{max}$$

**Bayes' theorem.** Updates a belief $A$ after seeing evidence $B$. Read $P(A \mid B)$ as the probability of $A$ given $B$. See [[Statistics - Bayes' Theorem]].

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

*Example:* 1% of people have a disease ($A$). The test ($B$) catches 90% of them, but also flags 9% of healthy people. If you test positive:

$$P(A \mid B) = \frac{0.9 \times 0.01}{0.9 \times 0.01 + 0.09 \times 0.99} = 9\%$$

It is that low because healthy people are so much more common.

**Attention.** The core of language models. Each word sends a query $Q$, which is compared with every word's key $K$. [[Statistics - Softmax]] turns the scores into weights that add to 1, and the output is that blend of the words' contents $V$. In "the cat sat because it was tired", "it" can draw mostly on "cat". Dividing by $\sqrt{d_k}$, where $d_k$ is the length of each key, keeps scores from getting too large to learn from.

$$\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

## Big O

Big O says how work grows with input size $n$, ignoring constant factors. At a billion steps a second:

| Growth | A million items | Why |
|---|---|---|
| $1$ | Instant | Hash lookup calculates where the item is stored |
| $\log n$ | 20 steps | Binary search halves a sorted list each time |
| $n$ | 1 ms | Counting and radix sort never compare items, but need keys like whole numbers |
| $n\log n$ | 0.02 s | Merge, quick and heap sort: about $\log n$ rounds, each touching all $n$ |
| $n^2$ | 17 min | Bubble, insertion and selection sort compare most pairs |
| $2^n$ | 37 years for just 60 items | Every subset: each item doubles the choices |

These are typical cases. Quick sort can fall to $n^2$ on unlucky input.

**Halting problem.** Can a program tell whether any program will stop? No. If one could, you could write a program that asks it about itself and then does the opposite. Either answer would be wrong.

**P vs NP.** A finished sudoku is quick to check but seems slow to solve. P is the problems that are quick to solve, NP those whose answers are quick to check. ("Quick" means time that grows like a power of $n$, not $2^n$.) Are they the same? Most experts think not, but nobody has proved it. If they were, much of today's encryption could fail.

## Test yourself

1. Rewrite "not (raining or cold)" without brackets.
2. A task takes 1 second for 1,000 items. How long for 10,000 if it grows as $n$? As $n^2$?
3. What sample rate captures a 5 kHz tone?

## Answers

1. Not raining and not cold
2. 10 seconds, 100 seconds
3. Anything above 10 kHz

## Sources

- [Attention Is All You Need](https://arxiv.org/pdf/1706.03762)
