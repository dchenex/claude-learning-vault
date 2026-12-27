---
tags: [statistics, information-theory]
updated: 2026-12-27
---
# Entropy

How unpredictable something is, measured in bits. It is the average number of yes/no questions you would need, asking as cleverly as possible.

$$H = -\sum p\log_2 p$$

Each outcome carries $-\log_2 p$ bits of surprise, and entropy is the average surprise. That makes it an [[Expected Value]].

| Situation | Entropy |
|---|---|
| Certain outcome | 0 bits |
| Coin that lands heads 90% of the time | 0.47 bits |
| Fair coin | 1 bit |
| Fair die | 2.58 bits |
| $n$ equally likely outcomes | $\log_2 n$ bits, the maximum |

## Worked example: where pros aim

From [[Dartboard Layout Comparison]], treating all the doubles as one target:

| Target | $p$ | $-p\log_2 p$ |
|---|---|---|
| Triple 20 | 0.683 | 0.376 |
| Triple 19 | 0.161 | 0.424 |
| Doubles | 0.097 | 0.326 |
| Triple 18 | 0.045 | 0.201 |
| Triple 17 | 0.014 | 0.086 |
| **Total** | **1.000** | **1.41 bits** |

Five equally popular targets would give 2.32 bits. At 1.41, a pro's aim is about as unpredictable as choosing evenly among $2^{1.41} \approx 2.7$ targets.

## Worked example: how varied is my music?

In [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) my songs carry 90 parent-genre tags across eight genres: Pop 29, Rock 19, Electronic 17, R&B 14, Hip Hop 6, Easy Listening 2, Jazz 2, Classical 1. That is 2.45 bits out of a possible 3, or the variety of about 5.5 evenly used genres. My 54 songs with no parent genre are left out, so this is only a rough picture.

## Link to thermodynamics

The entropy in the second law ($\Delta S \ge 0$, on the [[Engineering]] card) has the same form, with natural logs and Boltzmann's constant:

$$S = -k\sum p\ln p$$

It counts how many microscopic arrangements fit what you can see. More possible arrangements means more missing information.

## Common mistakes

- **Reading it as "disorder".** Unpredictability is closer.
- **Mixing units.** $\log_2$ gives bits and $\ln$ gives nats ($1\ \text{nat} = 1.44\ \text{bits}$).
- **Trusting it on small samples.** Rare outcomes you never saw are missing, so the estimate tends to come out low.
- **Forgetting context.** Single letters are less predictable than letters in a sentence. English drops to about 0.6 to 1.3 bits per letter once context is used.

## Where I use it

- [[Computation]] card, under computing equations
- [[Engineering]] card, as the second law
- [[Softmax]] outputs, where entropy says how confident the model is

## Sources

- [Entropy (information theory)](https://en.wikipedia.org/wiki/Entropy_(information_theory)): Claude Shannon's 1948 paper and the figures for English

Part of [[Statistics - Overview]].
