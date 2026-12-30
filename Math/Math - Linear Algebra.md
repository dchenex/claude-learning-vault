---
tags: [math]
updated: 2026-12-30
summary: Matrices as movements of space, and what products, determinants, inverses and rank mean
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
| [[Math - Eigenvectors and SVD#Eigenvectors\|Eigenvectors]] | Which directions only stretch | $(1, 1)$ by 3, $(1, -1)$ by 1 |
| [[Math - Eigenvectors and SVD#Singular value decomposition\|SVD]] | Which turns and stretches it is made of | Turn 45° clockwise, stretch by 3 and 1, turn back |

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

## Sources

- [Linear transformations](https://www.3blue1brown.com/lessons/linear-transformations) and [The determinant](https://3blue1brown.com/lessons/determinant), 3Blue1Brown
- [Interactive Linear Algebra](https://textbooks.math.gatech.edu/ila/), Margalit and Rabinoff, a free textbook covering most of this
- [Orthogonal and symmetric matrices](https://mathbooks.unl.edu/LinearAlgebra/Section-Orthogonal-Matrices-and-Symmetric-Matrices.html), University of Nebraska–Lincoln
