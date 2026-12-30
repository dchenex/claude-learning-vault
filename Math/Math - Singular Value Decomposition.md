---
tags: [math]
updated: 2026-12-29
summary: The SVD, which splits any matrix into a rotation, a stretch and another rotation
written_by: ai
---
# Math - Singular Value Decomposition

$$A = U\Sigma V^T$$

**Every matrix is a rotation, a stretch along the axes, then another rotation.** Read it right to left:

1. $V^T$ turns.
2. $\Sigma$ stretches along the axes. It is diagonal and holds the stretches, called **singular values**, which are never negative.
3. $U$ turns again.

$U$ and $V$ are [[Math - Linear Algebra#Matrices worth recognizing|orthogonal]], so either may also reflect. Here is the matrix from [[Math - Linear Algebra]] taken apart, with singular values 3 and 1:

$$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \qquad \Sigma = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$$

![[linear-algebra-svd.png|600]]

## Link to eigenvectors

**The singular values are the square roots of the [[Math - Eigenvectors|eigenvalues]] of $A^TA$, and the columns of $V$ are its eigenvectors.** For this $A$ they are also its own eigenvalues, 3 and 1, because $A$ is symmetric and neither is negative.

Unlike eigenvectors, the SVD works for any matrix, even one that isn't square.

## What it is for

**Keeping only the largest singular values gives the closest matrix of lower [[Math - Linear Algebra#How many solutions|rank]].** That is how the SVD compresses images and finds the main trends in data (principal component analysis).

## Sources

- [Singular value decomposition](https://en.wikipedia.org/wiki/Singular_value_decomposition), Wikipedia
