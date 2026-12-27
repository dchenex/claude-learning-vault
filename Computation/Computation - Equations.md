---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: Entropy, De Morgan, Moore, Nyquist, Bayes and attention, each with an example.
written_by: ai
---
# Computation - Equations

Explains this section of my card: [[Computation#Computing equations|Computing equations]]. Part of [[Computation - Overview]].

**Entropy, $H = -\sum p\log_2 p$.** The average surprise in a message, in bits. It is also the hard limit on lossless compression, which is why zipping a zip file gains nothing. Worked examples are in [[Entropy]].

**De Morgan's law, $\neg(A \land B) = \neg A \lor \neg B$.** "Not (rich and famous)" means "not rich *or* not famous". The partner rule swaps them: $\neg(A \lor B) = \neg A \land \neg B$. Programmers use it to untangle conditions, and it is why NAND can build an OR.

**Moore's law, $N = N_0\,2^{t/2\,\text{yr}}$.** Transistors per chip double about every two years. It is an observation that became an industry target, not a law of nature. Check it: 2,300 transistors in 1971, 50 years of doubling, predicts 77 billion for 2021. The largest consumer chips that year had around 57 billion. Features are now a few dozen atoms across, so it is slowing.

**Nyquist sampling, $f_s > 2f_{max}$.** To record a wave you need more than two samples per cycle. Fewer, and it disguises itself as a lower frequency, called *aliasing*. That is why wheels seem to spin backwards on film. Hearing stops near 20 kHz, so CDs sample at 44.1 kHz. A 30 kHz tone recorded that way would appear as a false 14.1 kHz tone, so it is filtered out first.

**Bayes' theorem.** How to update a belief when evidence arrives. *Example:* a disease affects 1% of people. A test catches 90% of cases and gives 9% false alarms. If you test positive, the chance you have it is only $0.009/(0.009 + 0.0891) = 9\%$, because healthy people are so much more common. More in [[Bayes' Theorem]].

**Attention, $\text{softmax}(QK^T/\sqrt{d_k})V$.** The core of ChatGPT, Claude and other language models. Each word asks a question ($Q$), offers a label ($K$) and carries content ($V$).

1. $QK^T$ scores how well each question matches each label.
2. $\sqrt{d_k}$ scales the scores down. Without it, large scores make softmax nearly all-or-nothing and learning stalls.
3. [[Softmax]] turns the scores into weights that add to 1.
4. The weights blend the contents.

In "the cat sat because it was tired", the word "it" can look mostly at "cat". Every word looks at every other, so the work grows as $n^2$, which is one reason long documents are costly.

## Sources

- [Attention Is All You Need](https://arxiv.org/pdf/1706.03762), including the reason for $\sqrt{d_k}$
- [Apple M1 Max, 57 billion transistors](https://www.eenewseurope.com/en/apple-m1-max-boasts-57-billion-transistors-on-a-5nm-process/)
