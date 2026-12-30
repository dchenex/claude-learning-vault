---
tags: [math]
updated: 2026-12-29
summary: The directions a matrix only stretches, how to find them, and how the SVD extends the idea to any matrix
written_by: ai
---
# Math - Eigenvectors and SVD

**Both break a matrix down into plain stretches.** Eigenvectors are the directions it only stretches. The singular value decomposition (SVD) does the same job for any matrix by adding a rotation before and after. The examples use the matrix from [[Math - Linear Algebra]]:

$$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$$

## Eigenvectors

$$Av = \lambda v$$

**An eigenvector $v$ stays on its own line, and its eigenvalue $\lambda$ is how much it stretches.** A negative $\lambda$ reverses it. The zero vector doesn't count. Here $A$ triples $(1, 1)$ and leaves $(1, -1)$ unchanged, but turns $(1, 0)$, which isn't an eigenvector:

![[linear-algebra-eigenvectors.png|650]]

### Finding them

**Look for the $\lambda$ that makes $\det(A - \lambda I) = 0$.** Here is why:

1. On an eigenvector, $A$ does the same as multiplying by $\lambda$. Subtract the two and nothing is left: $(A - \lambda I)v = 0$. $I$ is the identity, so $\lambda I$ just multiplies by $\lambda$.
2. So $A - \lambda I$ sends $v$ to 0, and with it every multiple of $v$. A whole line collapses to a point.
3. A plane that loses a direction is squashed onto a line, or onto a point if it loses both. Neither has any area.
4. The [[Math - Linear Algebra#Determinant|determinant]] is the factor areas grow by, so it must be 0.

For $\lambda = 3$, $A - 3I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$ does exactly that:

![[linear-algebra-zero-determinant.png|600]]

For most values of $\lambda$ the unit square keeps some area, so only 0 reaches 0 and there is no eigenvector. Setting the determinant to 0 picks out the values that work:

$$\det\begin{bmatrix} 2-\lambda & 1 \\ 1 & 2-\lambda \end{bmatrix} = (2-\lambda)^2 - 1 = 0 \quad\Rightarrow\quad \lambda = 3 \text{ or } 1$$

Putting each back in gives $v = (1, 1)$ and $(1, -1)$, the two directions in the first picture.

**Check:** eigenvalues multiply to the determinant ($3 \times 1 = 3$) and add up to the trace, the sum of the main diagonal ($2 + 2 = 4$).

### Why they matter

**Along an eigenvector, a matrix is just a number.** Apply $A$ ten times and $(1, 1)$ grows by $3^{10}$. So a repeated process can grow if any eigenvalue has size $|\lambda|$ above 1, and dies out if all are below 1.

A quarter turn leaves no direction in place, so it has no real eigenvectors. Its eigenvalues are $\pm i$, the same $i$ that means a quarter turn in [[Math - Unit Circle and Euler's Identity#Euler's identity|Euler's identity]].

## Singular value decomposition

$$A = U\Sigma V^T$$

**Every matrix is a rotation, a stretch along the axes, then another rotation.** Read it right to left:

1. $V^T$ turns.
2. $\Sigma$ stretches along the axes. It is diagonal and holds the stretches, called **singular values**, which are never negative.
3. $U$ turns again.

$U$ and $V$ are [[Math - Linear Algebra#Matrices worth recognizing|orthogonal]], so either may also reflect. Here is the same $A$ taken apart, with singular values 3 and 1:

$$\Sigma = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$$

![[linear-algebra-svd.png|600]]

### Link to eigenvectors

**The singular values are the square roots of the eigenvalues of $A^TA$, and the columns of $V$ are its eigenvectors.** For this $A$ they are also its own eigenvalues, 3 and 1, because $A$ is symmetric and neither is negative.

Unlike eigenvectors, the SVD works for any matrix, even one that isn't square.

### What it is for

**Keeping only the largest singular values gives the closest matrix of lower [[Math - Linear Algebra#How many solutions|rank]].** That is how the SVD compresses images and finds the main trends in data (principal component analysis).

## Sources

- [Interactive Linear Algebra](https://textbooks.math.gatech.edu/ila/), Margalit and Rabinoff, a free textbook, for eigenvectors
- [Singular value decomposition](https://en.wikipedia.org/wiki/Singular_value_decomposition), Wikipedia
