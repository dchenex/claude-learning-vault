---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-28
summary: Nyquist sampling and attention explained, with links to the notes on the card's other equations
written_by: ai
---
# Computation - Equations

Explains part of my [[Computation]] card (card 4, back).

## Computing equations

Two more are in other notes: [[Computation - Logic Gates#De Morgan's law|De Morgan's law]] and [[Computation - Timeline#Moore's law|Moore's law]].

### Entropy

$$H = -\sum p\log_2 p$$

The average surprise in a message, in bits, and the limit on compressing it without loss. Explained in [[Statistics - Entropy]].

### Nyquist sampling

$$f_s > 2f_{max}$$

To record a wave, the sample rate $f_s$ must be more than twice its highest frequency $f_{max}$. Hearing stops at about 20 kHz, so CDs sample at 44.1 kHz.

**Why twice:** you need to catch the up and the down of each cycle. Sample slower, and the samples also fit a lower wave, which gets recorded instead. A 7 kHz tone sampled at 10 kHz shows up as $10 - 7 = 3$ kHz.

### Bayes' theorem

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

Updates a belief $A$ after seeing evidence $B$. Explained in [[Statistics - Bayes' Theorem]].

### Attention

$$\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

The core of language models. Each word draws information from the words that matter to it. In "the cat sat because it was tired", "it" can draw mostly on "cat".

The model learns to give each word three lists of numbers, stored as rows of the grids $Q$, $K$ and $V$:

- $Q$ (query): what the word is looking for.
- $K$ (key): what the word can be matched on.
- $V$ (value): the information it hands over when matched.

The steps:

1. **Score.** $QK^T$ multiplies each query with each key, number by number, and adds up. A good match scores high. ($T$ means transpose: it swaps the rows and columns of $K$, so every query meets every key.)
2. **Shrink.** Divide by $\sqrt{d_k}$, where $d_k$ is how many numbers are in each key. Longer keys give bigger scores, which would push nearly all the weight onto one word. Small changes would then barely move the output, so training would have little to learn from. It is a square root because pluses and minuses partly cancel.
3. **Weigh.** [[Statistics - Softmax|Softmax]] raises $e$ to each score, then divides by the total, giving weights that add to 1. Scores of 2 and 0 become $e^2/(e^2 + e^0) = 0.88$ and 0.12.
4. **Blend.** Multiply each word's $V$ by its weight and add up.

## Test yourself

1. A 6 kHz tone is sampled at 10 kHz. What gets recorded?
2. In attention, a word's scores against two words are 1 and 0 after shrinking. What weights do they get?

*Answers:*

1. A 4 kHz tone, since $10 - 6 = 4$.
2. $e/(e + 1) = 0.73$ and 0.27.

## Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [44,100 Hz](https://en.wikipedia.org/wiki/44,100_Hz), Wikipedia
