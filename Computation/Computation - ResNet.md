---
tags: [computing, machine-learning]
updated: 2026-12-30
summary: The 2015 paper that made very deep neural networks trainable by having each block learn a change to its input, and how the transformer builds on it
written_by: ai
---
# Computation - ResNet

**ResNet made very deep neural networks trainable with one small change: each block of layers learns what to add to its input, instead of building its whole output from scratch.** It comes from "Deep Residual Learning for Image Recognition" by Kaiming He, Xiangyu Zhang, Shaoqing Ren and Jian Sun at Microsoft Research (2015). It builds on [[Computation - Machine Learning]].

| | |
|---|---|
| **Problem** | Past a certain depth, adding layers made networks worse, even on their own training data |
| **Idea** | Add each block's input to its output: $y = F(x) + x$ |
| **Result** | 152 layers, 8 times as deep as VGG, a leading network of the year before, and first place in the 2015 ImageNet contest |
| **Legacy** | Skip connections became standard in deep networks, including the [[#Attention Is All You Need\|transformer]] |

## The problem

**Deeper should never be worse.** Take a good 20-layer network and add 36 layers that pass their input through unchanged. The 56-layer result does exactly as well, so training should find something at least that good.

It didn't. On a small image set (CIFAR-10), a plain 56-layer network had higher error than a 20-layer one, on new images and on the training images too. The paper calls this **degradation**, and it has neither of the usual causes:

- **Not overfitting:** that would lower the training error, not raise it.
- **Probably not [[Computation - Machine Learning#Vanishing gradient|vanishing gradients]]:** the networks used normalization, and the authors checked that the gradients stayed healthy.

So a good answer existed, but training couldn't find it. Even "do nothing" is hard to learn for a stack of layers that starts from random weights and bends its input at every step.

## The idea

**Make "do nothing" the easy default.** If the best output for a block is $H(x)$, have its layers learn only the difference from the input, called the **residual**:

$$F(x) = H(x) - x \qquad\text{so the output is}\qquad y = F(x) + x$$

![[ml-residual-block.png|620]]

To do nothing, a block just pushes its weights toward 0, so $F(x) = 0$ and $y = x$. The authors' bet was that the best output is usually closer to the input than to 0, so a small correction is easier to learn than the whole output.

- **It costs almost nothing.** The skip is only an addition, with no weights. The exception is where a block changes the data's size: $x$ is then padded with zeros or multiplied by a small weight matrix.
- **It also gives [[Computation - Machine Learning#Skip connections|gradients a clear path back]].**

## The results

The clearest test trained the same networks with and without skips. This is how often the first guess was wrong on ImageNet, which sorts photos into 1,000 classes:

| Layers | Plain | With skips |
|---|---|---|
| 18 | 27.9% | 27.9% |
| 34 | 28.5% | **25.0%** |

Without skips, more depth hurts. With them, it helps.

- **Contest:** a group of ResNets voting together had the right class outside its top five guesses only 3.57% of the time.
- **Cost:** the 152-layer network needs 11.3 billion operations per image, fewer than the 19.6 billion of the 19-layer VGG.
- **Limit:** in this design, 1,202 layers did worse than 110 on CIFAR-10 (7.9% error against 6.4%), which the authors blamed on overfitting. Their 2016 follow-up moved the ReLU inside the block, and 1,001 layers then reached 4.6%.

**Depth stopped being the obstacle**, and later landmarks such as AlphaGo Zero, AlphaFold and the transformer all use skips. In a 2025 count by *Nature*, this was the most-cited paper of the 21st century.

## Attention Is All You Need

**This 2017 paper, by eight authors mostly at Google, introduced the transformer, the design behind today's language models.** Where ResNet let networks go deeper, this let them read a whole sentence at once.

**The problem:** the best translation systems were mostly recurrent networks, which read one word at a time. That can't be split across a chip's many processors, and a link between distant words has to survive every step in between.

**The idea:** drop recurrence, and let every word look directly at every other through [[Computation - Equations#Attention|attention]].

| For a sentence of $n$ words | Recurrent | Attention |
|---|---|---|
| Steps that must wait for each other, per layer | $n$ | 1 |
| Most steps for information to pass between two words | $n$ | 1 |
| Work per layer grows with | $n$ | $n^2$ |

The last row is the price: long texts get expensive. Attention also ignores word order, so the paper adds a pattern marking each word's position to its input. It reads all at once, but still writes its translation one word at a time.

**The tie to ResNet:** each word is stored as a list of numbers, and the model stacks layers of two kinds, attention (mixes information between words) and a small ordinary network (works on each word alone). Every one of them is wrapped in a skip connection, citing the ResNet paper:

$$\text{output} = \text{LayerNorm}(x + \text{Sublayer}(x))$$

Sublayer is either kind of layer, and LayerNorm rescales each word's list to a standard range. So each layer adds a change to every word's list instead of replacing it. A 2021 paper showed why the skips matter: in a deep stack of attention alone, all the words' lists quickly become nearly identical.

**The result:** it beat the best English-to-German translation score by 2 points (28.4 against 26.4 BLEU, which measures overlap with human translations), after 3.5 days of training on 8 graphics chips.

## Sources

- [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385), He and others, 2015
- [Identity Mappings in Deep Residual Networks](https://arxiv.org/abs/1603.05027), the 2016 follow-up
- [Residual neural network](https://en.wikipedia.org/wiki/Residual_neural_network), Wikipedia: later uses
- [*Nature*'s count of the most-cited papers](https://tech.slashdot.org/story/25/04/18/1056230), summarized by Slashdot, 2025
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762), Vaswani and others, 2017
- [Attention is not all you need](https://arxiv.org/abs/2103.03404), Dong and others, 2021: what happens without skips
