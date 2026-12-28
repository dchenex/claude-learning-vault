---
tags: [statistics, information-theory]
updated: 2026-12-28
summary: How to measure unpredictability in bits, with an example from where darts pros aim
---
# Statistics - Entropy

Entropy measures how unpredictable something is, in bits. One bit is the answer to one 50/50 yes/no question.

$$H = -\sum p\log_2 p$$

An outcome with probability $p$ carries $-\log_2 p$ bits of surprise. Each time $p$ halves, pinning it down takes one more question, so one more bit: $\tfrac12$ is 1 bit, $\tfrac14$ is 2, $\tfrac18$ is 3. (On a calculator, $\log_2 p = \ln p / \ln 2$.) Entropy is the average surprise, which makes it an [[Statistics - Expected Value|expected value]].

| Situation | Entropy |
|---|---|
| Certain outcome | 0 bits |
| Coin that lands heads 90% of the time | $0.9(0.152)+0.1(3.322)=0.47$ bits |
| Fair coin | 1 bit |
| Fair die | $\log_2 6 = 2.58$ bits |
| $n$ equally likely outcomes | $\log_2 n$ bits, the maximum, because any favorite makes guessing easier |

Entropy is also the limit on lossless compression: no code can average fewer bits per outcome.

## Worked example: where pros aim

From [[Dartboard Layout Comparison]], with all doubles and the bullseye as one target. Multiply each share by its surprise, then add:

| Target | Share of aims, $p$ | Surprise, $-\log_2 p$ | $p \times$ surprise |
|---|---|---|---|
| Triple 20 | 0.683 | 0.550 | 0.376 |
| Triple 19 | 0.161 | 2.635 | 0.424 |
| Doubles | 0.097 | 3.366 | 0.326 |
| Triple 18 | 0.045 | 4.474 | 0.201 |
| Triple 17 | 0.014 | 6.158 | 0.086 |
| **Total** | **1.000** | | **1.41 bits** |

To read 1.41 bits, undo the log: a pro's aim is as unpredictable as an even choice among $2^{1.41} \approx 2.7$ targets. Five equally popular targets would give $\log_2 5 = 2.32$ bits.

## Worked example: my music

In [Spotispy 2025](https://docs.google.com/spreadsheets/d/1XAmPCP-b8EU_WXSzMYics9-zo_10SNrzRYC5wKjSQeI/edit) my songs have 90 parent-genre tags: Pop 29, Rock 19, Electronic 17, R&B 14, Hip Hop 6, Easy Listening 2, Jazz 2, Classical 1. Pop has $p=\tfrac{29}{90}=0.322$, so it adds $0.322\times1.634=0.526$ bits. All eight add up to 2.45 bits, as varied as $2^{2.45} \approx 5.5$ evenly used genres. The 54 songs with no parent genre are left out.

## Link to thermodynamics

Entropy in physics, $S$, is the same sum with the natural log, $\ln$, where $p$ is the chance of each possible arrangement of a system's atoms:

$$S = -k\sum p\ln p$$

Boltzmann's constant, $k=1.38\times10^{-23}$ joules per kelvin, converts to physical units. When all $\Omega$ arrangements are equally likely, this becomes $S = k\ln\Omega$. [[Engineering - Thermodynamics]] explains why it never falls in an isolated system.

## Common mistakes

- **Reading it as "disorder".** Unpredictability is closer.
- **Mixing units.** $\log_2$ gives bits and $\ln$ gives nats ($1\ \text{nat} = 1.44\ \text{bits}$).
- **Trusting it on small samples.** Rare outcomes you never saw are missing, so the estimate tends to come out low.
- **Ignoring context.** The formula treats each outcome on its own, but in English, u almost always follows q.

## Test yourself

It rains on 1 day in 4. What is the entropy of "rain or no rain"?

> [!success]- Answer
> Rain carries 2 bits and a dry day $-\log_2 0.75=0.415$, so $H=0.25(2)+0.75(0.415)=0.81$ bits. It is under 1 because "no rain" is usually right.

## Sources

- [Entropy (information theory)](https://en.wikipedia.org/wiki/Entropy_(information_theory))

Part of [[Statistics - Overview]].
