# Math 54 week 5 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-09-21-determinants-vector-spaces/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-09-21-determinants-vector-spaces/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 16 · Prerequisites | Use cofactors and the triangular formula. | PASS. The opening names both methods. |
| 56 · How row operations change the determinant | Relate a determinant to the simpler triangular determinant obtained by elimination. | FAIL. The operation counts precede the question of how the determinant changes. |
| 189 · Computing a determinant by row reduction | Track the sign from swaps while using replacements to clear columns. | FAIL. The general formula appears before the sign is visible. |
| 328 · Transposes, columns and products | Use transposition to transfer the row rules to columns. | FAIL. The proof by induction precedes a reason to use column operations. |
| 421 · Determinants as area and volume | Determine area change from the image of the unit square. | PASS. The opening identifies the two edges and the repeated parallelograms. |
| 591 · Cramer's rule and a formula for the inverse | Express one unknown directly in the entries and right side. | FAIL. The claim that elimination only handles one system and produces numbers is incorrect. |
| 750 · Vector spaces and subspaces | Apply the rules for linear combinations to other objects. | PASS. Polynomial and function examples precede the axioms. |
| 934 · Null space and column space | Separate possible right sides from differences of solutions. | PASS. A rank-one matrix exhibits both sets directly. |
| 1022 · An explicit description of the null space | Describe all solutions of the homogeneous equation by spanning vectors. | FAIL. The opening says no vector can be seen in the matrix, although a zero column immediately gives one. |
| 1078 · Kernel and range of a linear transformation | Identify the inputs sent to zero and the possible outputs for transformations of other vector spaces. | PASS. The differential equation is a concrete zero-output example. |
| 1142 · Textbook exercises | Practice the determinant rules and tests for subspaces. | FAIL. The list gives only source information and numbers. |
| 1145 · Exercises | Choose row operations to evaluate a determinant. | PASS. P1 supplies a four by four matrix. |

## Vocabulary and examples

Keep the geometric shear, the polynomial and differential equation examples, and kernel for a general transformation in the existing Lay 4.2 discussion. Use the course notation for the null space of a matrix. Preserve the arithmetic table as a comparison after the example.

## Replacement openings

### 56 · How row operations change the determinant

Row reduction gives a triangular matrix whose determinant we can read from the diagonal. What happens to the original determinant along the way? In $\left[\begin{smallmatrix}1&2\\3&4\end{smallmatrix}\right]$, subtracting three times row one from row two leaves $(0,-2)$ in row two. The product of the new diagonal entries equals the original determinant $-2$.

### 189 · Computing a determinant by row reduction

How do we recover the determinant after a row interchange? Swapping the rows of $\left[\begin{smallmatrix}0&2\\3&1\end{smallmatrix}\right]$ gives a triangular matrix with determinant $6$. The original determinant is $-6$. Each further interchange changes the sign again.

### 328 · Transposes, columns and products

Can we clear a row by changing columns? Transposing $\left[\begin{smallmatrix}1&2\\3&4\end{smallmatrix}\right]$ interchanges $2$ and $3$ and leaves $1\cdot4-2\cdot3$ unchanged. If transposition preserves the determinant in every size, every row rule gives a column rule.

### 591 · Cramer's rule and a formula for the inverse

Can we express one unknown directly in terms of the right side? In $2x_1+x_2=b_1$, $x_1+2x_2=b_2$, elimination gives $3x_1=2b_1-b_2$. The coefficient $3$ is the determinant of the coefficient matrix. Replacing its first column by the right side gives determinant $2b_1-b_2$.

### 1022 · An explicit description of the null space

How do we list vectors that span $\Nul A$? For $A=\begin{bmatrix}1&2\end{bmatrix}$ the equation $x_1+2x_2=0$ gives $\vv x=x_2(-2,1)$. In general, each free variable in the homogeneous system supplies a spanning vector.

### 1142 · Textbook exercises

How do row operations change a determinant? Which sets of vectors are closed under addition and scalar multiplication? The determinant problems concern square matrices, while null spaces and column spaces make sense for rectangular matrices too.
