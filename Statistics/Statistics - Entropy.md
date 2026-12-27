---
tags: [statistics, information-theory]
updated: 2026-12-27
---
# Statistics - Entropy

Entropy measures how unpredictable something is, in bits. One bit is the answer to one 50/50 yes/no question.

$$H = -\sum p\log_2 p$$

An outcome with probability $p$ carries $-\log_2 p$ bits of surprise. Each time $p$ halves, pinning it down takes one more question, so one more bit: $\tfrac12$ is 1 bit, $\tfrac14$ is 2, $\tfrac18$ is 3. Entropy is the average surprise, which makes it an [[Statistics - Expected Value|expected value]].

It is also the limit on lossless compression: no code can average fewer bits per outcome.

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

Five equally popular targets would give 2.32 bits. To read 1.41 bits, undo the log: a pro's aim is as unpredictable as an even choice among $2^{1.41} \approx 2.7$ targets.

**My music.** In [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) my 90 parent-genre tags (Pop 29, Rock 19, Electronic 17, R&B 14, Hip Hop 6, Easy Listening 2, Jazz 2, Classical 1) give 2.45 bits, as varied as $2^{2.45} \approx 5.5$ evenly used genres. The maximum for eight genres is 3 bits. The 54 songs with no parent genre are left out.

## Link to thermodynamics

The second law ($\Delta S \ge 0$, on the [[Engineering]] card) says the entropy of an isolated system never falls. That entropy is the same sum in different units:

$$S = -k\sum p\ln p$$

Here $p$ is the probability of each microscopic arrangement of the atoms, and $k$ is Boltzmann's constant. The more arrangements that look the same from outside, the less you know about which one you have, so entropy is higher.

## Common mistakes

- **Reading it as "disorder".** Unpredictability is closer.
- **Mixing units.** $\log_2$ gives bits and $\ln$ gives nats ($1\ \text{nat} = 1.44\ \text{bits}$).
- **Trusting it on small samples.** Rare outcomes you never saw are missing, so the estimate tends to come out low.
- **Ignoring context.** The formula treats each outcome on its own. In English, u almost always follows q, so text is more predictable than its letter counts suggest.

## Sources

- [Entropy (information theory)](https://en.wikipedia.org/wiki/Entropy_(information_theory))

Part of [[Statistics - Overview]].
