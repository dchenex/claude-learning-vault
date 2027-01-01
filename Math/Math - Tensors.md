---
tags: [math]
updated: 2027-01-01
summary: What tensors are, how to read index notation, and how their components change when the axes turn
written_by: ai
---
# Math - Tensors

**A tensor is a quantity written as numbers on a set of axes. Turn the axes and the numbers change by a fixed rule, but the quantity stays the same.** Numbers, vectors and many matrices in physics are all tensors. Its **rank** is how many indices it takes to pick out one component (one of its numbers):

| Rank | Written | Numbers in 3D | What it can do | Examples |
|---|---|--:|---|---|
| 0, scalar | $T$ | 1 | Give a size | Temperature, mass |
| 1, vector | $v_i$ | 3 | Give a size and direction | Force, velocity |
| 2 | $\sigma_{ij}$ | 9 | Turn a vector into a vector | Stress, strain, moment of inertia |
| 3 | $d_{ijk}$ | 27 | Turn a rank 2 into a vector | Piezoelectricity: stress in, electric polarization out |
| 4 | $C_{ijkl}$ | 81 | Turn a rank 2 into a rank 2 | Stiffness: strain in, stress out |

This rank isn't the [[Math - Linear Algebra#How many solutions|rank of a matrix]], so some books say "order" instead.

## Stress, a rank 2 tensor

**One number can't describe the stress at a point, because the force depends on which way you cut.** The stress tensor takes the direction a cut faces, $\mathbf{n}$ (an arrow of length 1), and gives the force per area on it, $\mathbf{t}$:

$$\mathbf{t} = \sigma\mathbf{n}$$

Cutting along three sets of faces is enough to know every other cut:

![[tensor-stress-components.png|700]]

**It is symmetric, $\sigma_{ij} = \sigma_{ji}$,** or a tiny cube would spin by itself. So only 6 of the 9 numbers can differ, and it doesn't matter that the picture puts the face first while $\sigma\mathbf{n}$ puts it second.

## Index notation

**An index that appears twice in a term is added up over all its values, with no $\sum$ written.** This is the Einstein summation convention:

$$t_i = \sigma_{ij}n_j \quad\text{means}\quad t_i = \sigma_{i1}n_1 + \sigma_{i2}n_2 + \sigma_{i3}n_3$$

**An index that appears once is free:** it stands for 1, 2 or 3, so this is three equations. Count the free indices and you have the rank of the result.

| Operation | Indices | Usual form | Rank |
|---|---|---|--:|
| Dot product | $a_ib_i$ | $\mathbf{a}\cdot\mathbf{b}$ | 0 |
| Trace (sum of the main diagonal) | $A_{ii}$ | $\text{tr}\,A$ | 0 |
| Double dot product | $A_{ij}B_{ij}$ | $A : B$ | 0 |
| Matrix × vector | $A_{ij}v_j$ | $A\mathbf{v}$ | 1 |
| Matrix × matrix | $A_{ij}B_{jk}$ | $AB$ | 2 |
| Outer product (every pair) | $a_ib_j$ | $\mathbf{a}\mathbf{b}^T$ | 2 |

The identity matrix is written $\delta_{ij}$, the **Kronecker delta**: 1 when $i = j$, otherwise 0.

## Turning the axes

**Each index gets one rotation matrix $R$.** This rule is what makes something a tensor:

$$v'_i = R_{ik}v_k \qquad \sigma'_{ij} = R_{ik}R_{jl}\sigma_{kl} \qquad C'_{ijkl} = R_{ip}R_{jq}R_{kr}R_{ls}C_{pqrs}$$

For rank 2 that is $\sigma' = R\sigma R^T$. The rows of $R$ are the new axes, written in the old ones. Turning the axes counterclockwise by $\theta$ in 2D:

$$R = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}$$

The minus sign is on the other side from the [[Math - Linear Algebra#Matrices worth recognizing|usual rotation matrix]], because the axes turn and the object stays put.

At 45°, pure shear becomes a pull one way and an equal push the other:

![[tensor-turned-axes.png|650]]

### What doesn't change

**Some combinations come out the same on any axes, so they describe the quantity itself.** For a symmetric rank 2 tensor:

| Same on any axes | For stress |
|---|---|
| [[Math - Eigenvectors and SVD#Eigenvectors\|Eigenvalues]] | The principal stresses. On axes along the eigenvectors there is no shear. |
| Trace, $\sigma_{ii}$ | Three times the average pull, $\sigma_m$ |
| [[Math - Linear Algebra#Determinant\|Determinant]] | The principal stresses multiplied together |
| Double dot with itself, $\sigma_{ij}\sigma_{ij}$ | The principal stresses squared and added |

Take the average out of stress and what is left, $s_{ij} = \sigma_{ij} - \sigma_m\delta_{ij}$, is the part that changes shape rather than volume, if the material is the same in every direction. Its size gives the [[Engineering - Structures#Von Mises stress|von Mises stress]], in full 3D:

$$\sigma_v = \sqrt{\tfrac32 s_{ij}s_{ij}}$$

## Stiffness, a rank 4 tensor

**Hooke's law for a material that is stiffer in some directions than others:**

$$\sigma_{ij} = C_{ijkl}\,\varepsilon_{kl}$$

$\varepsilon_{kl}$ is strain. Symmetry cuts down the 81 numbers in $C$:

| Material | Numbers needed |
|---|--:|
| Any, as stress and strain are symmetric | 36 |
| Any, as stretching stores energy | 21 |
| Three planes of symmetry at right angles (orthotropic), like wood | 9 |
| Same in every direction around one axis, like a unidirectional carbon fiber ply | 5 |
| Same in every direction (isotropic), like most metals | 2 |

**Check which shear strain is meant.** The tensor's $\varepsilon_{12}$ is half the engineering shear strain, $\gamma_{12} = 2\varepsilon_{12}$. The rule for turning axes only works on $\varepsilon_{12}$.

## Upper and lower indices

**When axes aren't at right angles, there are two ways to read a vector's components.** The height of the index says which:

![[tensor-upper-lower.png|700]]

The **metric** $g_{ij}$ holds the dot product of each pair of axis arrows, and turns upper into lower. Here the axes are 60° apart, with arrows of length 1:

$$v_i = g_{ij}v^j \qquad g = \begin{bmatrix} 1 & 0.5 \\ 0.5 & 1 \end{bmatrix}$$

**It also measures length,** which the components alone can't: $|\mathbf{v}|^2 = g_{ij}v^iv^j = v_iv^i$. Summed pairs are always one up and one down.

- **Axes at right angles, with arrows of length 1:** $g_{ij} = \delta_{ij}$, so upper and lower match. That is why the sections above use only lower ones.
- **Spacetime:** with no gravity, $g$ has $-1, 1, 1, 1$ on its diagonal, time first, measured as $ct$ with $c$ the speed of light (some books flip every sign). Gravity is $g$ changing from place to place in a way no choice of axes can remove, as in [[Physics - Relativity#Einstein field equations|Einstein's field equations]].

## In machine learning

**There, a tensor is any grid of numbers,** and its rank is the number of dimensions. A batch of color images has rank 4: image, color, height, width. No rule for turning axes is implied.

## Sources

- [An Introduction to Tensors for Students of Physics and Engineering](https://ntrs.nasa.gov/citations/20020083040), Kolecki, NASA: definition and rank
- [Cauchy stress tensor](https://en.wikipedia.org/wiki/Cauchy_stress_tensor), Wikipedia: components, symmetry, principal stresses and what doesn't change
- Stiffness: [elasticity tensor](https://en.wikipedia.org/wiki/Elasticity_tensor), Wikipedia, and [anisotropic elasticity](https://ecm-academics.plymouth.ac.uk/jsummerscales/MATS347/MATS347A2%20anisotropy.htm), University of Plymouth
- Examples: [unidirectional ply](https://en.wikipedia.org/wiki/Transverse_isotropy), Wikipedia, [wood](https://link.springer.com/content/pdf/10.1007/s10086-015-1468-9.pdf), Journal of Wood Science, and [piezoelectricity](https://application.wiley-vch.de/books/sample/3527351892_c01.pdf), Wiley
- [Relativity lecture 9](https://live.ocw.mit.edu/courses/8-033-introduction-to-relativity-and-spacetime-physics-fall-2024/mit8_033_f24_lec09.pdf), MIT: the metric, and upper and lower indices
