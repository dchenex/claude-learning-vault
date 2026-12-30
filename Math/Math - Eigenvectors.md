---
tags: [math]
updated: 2026-12-29
summary: The directions a matrix only stretches, how to find them, and why the determinant must be zero
written_by: ai
---
# Math - Eigenvectors

$$Av = \lambda v$$

**An eigenvector $v$ stays on its own line, and its eigenvalue $\lambda$ is how much it stretches.** A negative $\lambda$ reverses it. The zero vector doesn't count. The matrix from [[Math - Linear Algebra]] triples $(1, 1)$ and leaves $(1, -1)$ unchanged, but turns $(1, 0)$, which isn't an eigenvector:

$$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$$

![[linear-algebra-eigenvectors.png|650]]

## Finding them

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

## Why they matter

**Along an eigenvector, a matrix is just a number.** Apply $A$ ten times and $(1, 1)$ grows by $3^{10}$. So a repeated process can grow if any eigenvalue has size $|\lambda|$ above 1, and dies out if all are below 1.

A quarter turn leaves no direction in place, so it has no real eigenvectors. Its eigenvalues are $\pm i$, the same $i$ that means a quarter turn in [[Math - Unit Circle and Euler's Identity#Euler's identity|Euler's identity]].

## Sources

- [Interactive Linear Algebra](https://textbooks.math.gatech.edu/ila/), Margalit and Rabinoff, a free textbook
