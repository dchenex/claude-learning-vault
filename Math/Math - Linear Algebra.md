---
tags: [math]
updated: 2026-12-30
summary: Matrices as movements of space, and what products, determinants, inverses, rank, eigenvectors and the SVD mean
written_by: ai
---
# Math - Linear Algebra

**A matrix is a function that moves every point of space, keeping grid lines straight, parallel and evenly spaced, and the origin fixed.** Its columns say where the axes land.

$$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$$

This $A$ sends $(1, 0)$ to its first column, $(2, 1)$, and $(0, 1)$ to its second, $(1, 2)$. Every other point follows from those two: $(2, 3)$ is 2 of the first and 3 of the second, so it lands on $2(2, 1) + 3(1, 2) = (7, 8)$.

The picture multiplies every point of the F by $A$. It gets bigger and slanted:

![[linear-algebra-transformation.png|650]]

| Idea | What it tells you | For $A$ above |
|---|---|---|
| [[#Determinant]] | How much areas grow | 3 |
| [[#Inverse]] | How to undo the movement | $\frac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ |
| [[#How many solutions\|Rank]] | How many dimensions survive | 2 |
| [[#Eigenvectors]] | Which directions only stretch | $(1, 1)$ by 3, $(1, -1)$ by 1 |

## Multiplying matrices

**Matrix × vector mixes the columns,** as with the F's corner. The vector says how much of each to take:

$$\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 \\ 1 \end{bmatrix} = 2\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 1\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 4 \end{bmatrix}$$

**Matrix × matrix does one movement after another, right to left.** $AB$ means $B$ first, then $A$. Order matters: turn $(1, 0)$ a quarter turn counterclockwise, then double widths, and you get $(0, 1)$. Double first, then turn, and you get $(0, 2)$.

## Dot product

$$a \cdot b = a_1b_1 + a_2b_2 + \dots = |a||b|\cos\theta$$

**It measures how far two vectors point the same way.** $|a|$ is the length of $a$ and $\theta$ the angle between them. Zero means a right angle. [[Computation - Equations#Attention|Attention]] uses it to score how well words match.

**It is also how you multiply matrices by hand:** the entry in row $i$, column $j$ of $AB$ is the dot product of row $i$ of $A$ with column $j$ of $B$. So $A$ needs as many columns as $B$ has rows.

## Matrices worth recognizing

The **transpose** $A^T$ is $A$ with its rows and columns swapped.

| Matrix | What defines it | What it does |
|---|---|---|
| Identity, $I$ | 1s on the main diagonal, 0s elsewhere | Moves nothing |
| Diagonal | 0s off the main diagonal | Stretches along the axes |
| Rotation | $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ | Turns counterclockwise by $\theta$ |
| Orthogonal | $Q^TQ = I$ | Rotates or reflects, keeping lengths and angles |
| Symmetric | $A^T = A$ | Stretches along directions at right angles to each other |

## Determinant

$$\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc$$

**The factor by which areas grow, or volumes in 3D.** For $A$ it is $2 \times 2 - 1 \times 1 = 3$. Negative means space was also flipped, like a mirror image. Zero means it was squashed flat, and no movement can undo that.

![[linear-algebra-determinant.png|600]]

## Inverse

**The inverse $A^{-1}$ undoes $A$, so $A^{-1}A = I$.** It exists only when the determinant isn't 0. For a 2 × 2 matrix:

$$\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad-bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \qquad A^{-1} = \frac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$$

## Solving equations

**A set of linear equations asks which $x$ lands on $b$:**

$$\begin{aligned} 2x_1 + x_2 &= 5 \\ x_1 + 2x_2 &= 4 \end{aligned} \quad\text{is}\quad Ax = b, \quad\text{so}\quad x = A^{-1}b = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$$

For anything larger, computers use elimination instead: subtract multiples of one equation from the others until each unknown can be read off. It is faster and more accurate than finding the inverse.

### How many solutions

The points a matrix can reach are its **column space**, and the number of dimensions they fill is its **rank**. $A$ reaches the whole plane, so its rank is 2. For a square matrix:

| Determinant | Is $b$ in the column space? | Solutions |
|---|---|---|
| Not 0 (full rank) | Always | Exactly one |
| 0 | Yes | Infinitely many |
| 0 | No | None |

### Least squares

**More equations than unknowns** usually means no exact solution, as when fitting a line to many points. The closest $x$, with the smallest squared error, solves

$$A^TAx = A^Tb$$

This is the method behind [[Statistics - Linear Regression]]. It has one answer as long as no column of $A$ is a mix of the others.

## Eigenvectors

$$Av = \lambda v$$

**An eigenvector $v$ stays on its own line, and its eigenvalue $\lambda$ is how much it stretches.** A negative $\lambda$ reverses it. The zero vector doesn't count. Here $A$ triples $(1, 1)$ and leaves $(1, -1)$ unchanged, but turns $(1, 0)$, which isn't an eigenvector:

![[linear-algebra-eigenvectors.png|650]]

**To find them, look for the $\lambda$ that makes $\det(A - \lambda I) = 0$.** Here is why:

1. On an eigenvector, $A$ does the same as multiplying by $\lambda$. Subtract the two and nothing is left: $(A - \lambda I)v = 0$. $\lambda I$ is the matrix that just multiplies by $\lambda$.
2. So $A - \lambda I$ sends $v$ to 0, and with it every multiple of $v$. A whole line collapses to a point.
3. A plane that loses a direction is squashed onto a line, or onto a point if it loses both. Neither has any area.
4. The determinant is the factor areas grow by, so it must be 0.

For $\lambda = 3$, $A - 3I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$ does exactly that:

![[linear-algebra-zero-determinant.png|600]]

For most values of $\lambda$ the unit square keeps some area, so only 0 reaches 0 and there is no eigenvector. Setting the determinant to 0 picks out the values that work:

$$\det\begin{bmatrix} 2-\lambda & 1 \\ 1 & 2-\lambda \end{bmatrix} = (2-\lambda)^2 - 1 = 0 \quad\Rightarrow\quad \lambda = 3 \text{ or } 1$$

Putting each back in gives $v = (1, 1)$ and $(1, -1)$, the two directions drawn at the start of this section.

**Check:** eigenvalues multiply to the determinant ($3 \times 1 = 3$) and add up to the trace, the sum of the main diagonal ($2 + 2 = 4$).

**Why they matter:** along an eigenvector, a matrix is just a number. Apply $A$ ten times and $(1, 1)$ grows by $3^{10}$. So a repeated process can grow if any eigenvalue has size $|\lambda|$ above 1, and dies out if all are below 1.

A quarter turn leaves no direction in place, so it has no real eigenvectors. Its eigenvalues are $\pm i$, the same $i$ that means a quarter turn in [[Math - Unit Circle and Euler's Identity#Euler's identity|Euler's identity]].

## Singular value decomposition (SVD)

$$A = U\Sigma V^T$$

**Every matrix is a rotation, a stretch along the axes, then another rotation.** $U$ and $V$ are orthogonal, so either may also reflect. $\Sigma$ is diagonal and holds the stretches, called singular values, which are never negative. Unlike eigenvectors, this works for any matrix, even one that isn't square.

Keeping only the largest singular values gives the closest matrix of lower rank. That is how the SVD compresses images and finds the main trends in data (principal component analysis).

## Sources

- [Linear transformations](https://www.3blue1brown.com/lessons/linear-transformations) and [The determinant](https://3blue1brown.com/lessons/determinant), 3Blue1Brown
- [Interactive Linear Algebra](https://textbooks.math.gatech.edu/ila/), Margalit and Rabinoff, a free textbook covering most of this
- [Singular value decomposition](https://en.wikipedia.org/wiki/Singular_value_decomposition), Wikipedia
- [Orthogonal and symmetric matrices](https://mathbooks.unl.edu/LinearAlgebra/Section-Orthogonal-Matrices-and-Symmetric-Matrices.html), University of Nebraska–Lincoln
