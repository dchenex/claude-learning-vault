---
tags: [computing, machine-learning]
updated: 2026-12-30
summary: How neural networks learn from examples, why deep ones stall when the gradient vanishes, and what fixes it
written_by: ai
---
# Computation - Machine Learning

**Machine learning finds a rule from examples instead of having someone write it.** You pick a function with adjustable numbers (**weights**), measure how wrong it is (the **loss**), and nudge the weights to make the loss smaller. A **neural network** is one very flexible choice of function.

| Kind | Learns from | Example |
|---|---|---|
| Supervised | Inputs with the right answers | Spam or not, tomorrow's temperature |
| Unsupervised | Inputs alone, looking for structure | Grouping similar songs |
| Reinforcement | Rewards for its own actions | Playing chess |

## Neural networks

**A neuron takes a weighted sum of its inputs, adds a constant (the bias), and bends the result with an activation function $\sigma$.** A layer does this for many neurons at once, and a deep network stacks layers:

$$a = \sigma(Wx + b)$$

![[ml-neural-network.png|560]]

**The bend is essential.** Without it, a stack of layers is a product of matrices, which is just one matrix. With it, enough neurons can approximate any continuous function on a bounded range.

| Activation | Formula | Slope | Used for |
|---|---|---|---|
| Sigmoid | $1/(1+e^{-z})$ | At most ¼, near 0 at both ends | Yes/no outputs, as a probability |
| ReLU | $\max(0, z)$ | 1 if $z > 0$, else 0 | Hidden layers |

To choose among several classes, the last layer uses [[Statistics - Softmax|softmax]].

## Training

Repeat over small batches of examples:

1. **Forward:** run the inputs through and compute the loss, such as squared error for numbers or cross-entropy for classes.
2. **Backward:** get the loss's slope for every weight in one pass, using the [[Math - Vector Calculus#Chain rule for several variables|chain rule]] from the output back (**backpropagation**).
3. **Step downhill (gradient descent):** $w \leftarrow w - \eta\,\dfrac{\partial L}{\partial w}$, where $\eta$ is the learning rate.

*Example:* the model is $\hat y = wx$, with $w = 3$, and one example says $x = 2$ should give $y = 10$.

- **Forward:** $\hat y = 6$, so $L = (6 - 10)^2 = 16$.
- **Backward:** $\dfrac{\partial L}{\partial w} = 2(\hat y - y)\,x = 2(-4)(2) = -16$.
- **Step:** with $\eta = 0.1$, $w = 3 + 1.6 = 4.6$. Now $\hat y = 9.2$ and $L = 0.64$.

With $\eta = 0.3$, $w$ jumps to 7.8 and the loss rises to 31, then keeps growing. Too small a rate is merely slow.

**Low loss on the training examples isn't the goal.** A flexible model can memorize them, so choose settings such as the learning rate on a second set, and report the score on a third set used for nothing else. See [[Statistics - Linear Regression#Overfitting|overfitting]].

## Vanishing gradient

**Going back through each layer multiplies the gradient by that layer's weights and activation slope. If those factors are mostly below 1, the gradient shrinks exponentially, and the early layers barely learn.** If they are mostly above 1, it blows up instead (**exploding gradient**) and training becomes unstable.

Sigmoid makes this hard to avoid, because its slope is at most ¼. Ten layers of that leave at most $(1/4)^{10}$, about a millionth, unless large weights make up for it.

This is the gradient in untrained 20-layer networks, 64 neurons wide, all with carefully scaled starting weights (median of 50 runs):

![[ml-vanishing-gradient.png|620]]

| Fix | Why it works |
|---|---|
| ReLU | Its slope is exactly 1 for active neurons |
| Careful starting weights | Random weights scaled so signals keep their size from layer to layer |
| Normalization | Rescales the values between layers, which keeps them out of the flat ends |
| Skip connections | Give the gradient a path around each layer or block of layers |
| Gradient clipping | Caps the gradient's length; only for exploding |

### Skip connections

**Add the input of a layer, or a block of a few, to its output, so it only has to learn a change to $x$:**

$$y = x + g(x) \qquad \frac{dy}{dx} = 1 + g'(x)$$

Even when $g'(x)$ is close to 0, the 1 carries the gradient back. In the chart, this alone lifts layer 1 of the sigmoid network from under a trillionth of layer 20's gradient to about 2%.

**They also fix a second problem.** Even with gradients kept healthy by normalization, a plain 56-layer network had a higher *training* error than a 20-layer one, so this wasn't overfitting. Extra layers struggle to learn to do nothing. With a skip connection, that just means $g(x) = 0$. This let **ResNet** (2015) reach 152 layers.

## Common designs

| Design | Built-in assumption | Suits |
|---|---|---|
| Fully connected | None: every input meets every neuron | Small, fixed lists of inputs |
| Convolutional (CNN) | Nearby pixels matter together, and a pattern means the same anywhere | Images |
| Recurrent (RNN) | Order matters: carries a memory from step to step | Sequences. The gradient also vanishes over many steps |
| Transformer | Any item may matter to any other, through [[Computation - Equations#Attention\|attention]] | Language, and now much else |

For medium-sized tables of data (around 10,000 rows), large groups of decision trees tend to beat neural networks, and run faster.

## Sources

- [Kinds of machine learning](https://sebastianraschka.com/blog/2020/intro-to-dl-ch01.html), Sebastian Raschka
- [Training neural networks](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1194/readings/cs224n-2019-notes03-neuralnets.pdf), Stanford CS224n: learning rates and starting weights
- [Activation functions and the vanishing gradient](https://bnaskrecki.faculty.wmi.amu.edu.pl/nnets/_build/html/part5_backpropagation/ch17_activation_functions.html), Bartosz Naskręcki
- [Deep Residual Learning](https://ar5iv.labs.arxiv.org/html/1512.03385v1), He and others, 2015: skip connections and the 56-layer comparison
- [On the difficulty of training recurrent neural networks](https://arxiv.org/abs/1211.5063), Pascanu and others: gradient clipping
- [Trees vs deep learning on tables](https://arxiv.org/abs/2207.08815), Grinsztajn and others, 2022
- The gradient chart is our own simulation
