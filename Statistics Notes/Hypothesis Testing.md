---
tags: [statistics, inference]
updated: 2026-12-26
---
# Hypothesis Testing

A way to ask whether a difference could easily be luck.

1. Assume there is no real difference (the **null hypothesis**).
2. Work out how often luck alone would give a difference at least as big as yours. That is the **p-value**.
3. If it is very small, luck is a poor explanation.

You never prove the idea you like. You try to knock down the boring one. That is close to Popper's falsifiability on the [[Philosophy]] card, where a claim is scientific if it is possible "to be refuted by experience".

## The basic score

For two averages:

$$t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}}$$

This is the difference divided by how much it would wobble by chance. Beyond about 2 in either direction is the usual sign that something is going on, for samples that aren't tiny.

## Worked example: do we like different tempos?

Average BPM in [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit), 100 songs each. I shuffled the songs between the two people 20,000 times and counted how often the gap came out at least as big.

| Me against | Gap in BPM | $t$ | p-value | Reading |
|---|---|---|---|---|
| Elijah | 0.1 | 0.03 | 0.98 | no sign of a difference |
| Jacky | 7.8 | 1.95 | 0.054 | borderline |
| Skyler | 17.5 | 3.85 | 0.0002 | very unlikely to be luck |

Jacky's result is a good warning about cutoffs. 0.054 and 0.046 are nearly the same evidence, though only one passes the usual 0.05 line.

## Testing many things at once

There are 253 pairs among the 23 people. Even if everyone had the same taste, about 12 pairs would look "significant" by luck. In fact 101 do, so many of the differences are real, but some of those 101 are probably flukes.

With 20 independent tests at the 0.05 level and nothing going on, the chance of at least one false alarm is $1 - 0.95^{20} = 64\%$. A simple fix is the Bonferroni correction: divide 0.05 by the number of tests.

## Two ways to be wrong

| | No real difference | Real difference |
|---|---|---|
| You say "real" | false positive | correct |
| You say "can't tell" | correct | false negative |

More data cuts false negatives. A stricter cutoff cuts false positives but causes more false negatives.

## Common mistakes

- **"p = 0.03 means a 3% chance it was luck."** The p-value assumes luck, so it can't be the chance of luck. Getting that needs a prior and [[Bayes' Theorem]].
- **"Not significant" means "no difference".** It may only mean too little data. See the Music League example in [[Empirical Bayes]].
- **Significant means important.** With enough songs, a gap of 0.5 BPM would pass.
- **Choosing the test after seeing the data.** [[Dartboard Layout Comparison]] has the same caution: the new board was searched for using some of the scores it is then judged on.

## Method and assumptions

- The test treats each person's 100 songs as a random sample of their taste. They are chosen songs, so read the results as a rough guide.
- One of the 2,300 songs has a BPM of 0, which is a data error. It is in the count of 101 but not in the three comparisons above.

## Sources

- [American Statistical Association, principles on p-values](https://www.stat.purdue.edu/news/2016/ASA_Pvalue1.html)

Part of [[Statistics - Overview]].
