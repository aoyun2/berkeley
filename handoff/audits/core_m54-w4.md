# Math 54 week 4 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-09-14-matrix-algebra-inverses/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-09-14-matrix-algebra-inverses/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 18 · Prerequisites | Use earlier row and mapping criteria. | PASS. Row equivalence appears first with its linked result. |
| 52 · Matrix operations | Represent two successive linear transformations by one matrix. | FAIL. The example follows an abstract linearity proof. |
| 367 · The inverse of a matrix | Find a matrix that undoes multiplication. | PASS. The reciprocal of 3 gives the scalar example. |
| 684 · The Invertible Matrix Theorem | For a square matrix, a pivot in every row means a pivot in every column. | FAIL. A survey of previous weeks precedes the reason the square case matters. |
| 850 · Introduction to determinants | Decide invertibility by a scalar test. | FAIL. The formula appears without a matrix or parameter computation. |
| 1185 · Textbook exercises | Match each problem to a matrix operation or invertibility test. | FAIL. The section opens with attribution alone. |
| 1195 · Exercises | Check multiplication order by computing both products. | PASS. P1 supplies two explicit matrices. |

## Vocabulary and examples

Use one-to-one and onto in place of bijection in the inverse example and its caption. Retain the shear and rotation. The repeated multiplication example belongs after the reason for composition.

## Replacement openings

### 52 · Matrix operations

Which matrix gives the result of applying two linear transformations in order? First interchange the coordinates of $(x_1,x_2)$, then double the first coordinate. The result is $(2x_2,x_1)$. Reversing the order gives $(x_2,2x_1)$, so the order of the factors matters.

### 684 · The Invertible Matrix Theorem

Can a linear transformation be onto without being one-to-one? The map $(x_1,x_2,x_3)\mapsto(x_1,x_2)$ has a pivot in both rows and a free variable. For a square matrix, a pivot in every row leaves no column free. The same pivot count decides existence, uniqueness and invertibility.

### 850 · Introduction to determinants

When does a change in one entry make a matrix singular? For $\left[\begin{smallmatrix}1&2\\3&t\end{smallmatrix}\right]$, subtracting three times the first row from the second leaves $(0,t-6)$. The matrix is invertible exactly when $t-6\ne0$. For a larger matrix, we want a single expression in the entries that identifies all the exceptional parameter values without separate reductions.

### 1185 · Textbook exercises

Which matrix represents two successive transformations? Which matrix undoes a given transformation? For square matrices, the pivot and determinant tests decide when the inverse exists.
