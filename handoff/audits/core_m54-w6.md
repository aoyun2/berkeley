# Math 54 week 6 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-09-28-bases-dimension-rank/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-09-28-bases-dimension-rank/audit.md). Checked the Berkeley second custom edition of Linear Algebra and Differential Equations, sections 4.3–4.5 (PDF pp. 236–263). Private lecture notes were unavailable. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 14 · Prerequisites | Recall the dependence test that permits a shorter spanning set. | PASS. W1 gives the linked test. |
| 45 · Bases | Represent a vector by one list of weights. | PASS. The vector $(5,2)$ illustrates the standard basis first. |
| 53 · Unique weights and linear independence | Rule out two lists of weights by subtracting them. | PASS. The two equations for $(5,2)$ precede the general argument. |
| 241 · Removing redundant vectors: the Spanning Set Theorem | Remove a redundant vector without changing the span. | PASS. A third vector equals the first plus twice the second. |
| 345 · Bases for the null space, column space and row space | Read three different bases from one reduction. | FAIL. The reference table supplies the rules before a reason to distinguish the two matrices. |
| 357 · The column space | Use pivot positions to identify independent original columns. | FAIL. Removing every dependent column at once could discard both copies of a repeated column. |
| 405 · The row space | Use reversibility to see why the row span is preserved. | FAIL. The opening says the column space always changes and gives only one inclusion for the rows. |
| 427 · The null space | Each free coordinate provides one independent direction. | FAIL. The general independence test precedes an example. |
| 512 · Dimension | Ask whether changing bases can change the number of coordinates. | FAIL. The heading has no opening before the subsection. |
| 514 · Every basis has the same size | Transfer dependence to lists of coordinates. | PASS. The plane, its two spanning vectors and the question about three vectors appear first. Keep the plane at the parent heading and the coordinate argument here. |
| 567 · Extending an independent set to a basis | Extend a list without introducing dependence. | FAIL. The general rule precedes a choice that succeeds and one that fails. |
| 668 · Rank and the Rank Theorem | Count pivot and free columns to relate output dimension and solution freedom. | FAIL. The opening discusses solvability without showing the count. |
| 820 · Textbook exercises | Practice bases and dimension. | PASS. The problem numbers are grouped by section. |
| 823 · Exercises | Compute the three bases and check the count. | PASS. P1 asks for the three spaces for one matrix. |

## Vocabulary and examples

No outside story was identified. Keep the distinctions between an original pivot column, a nonzero echelon row and a direction from the homogeneous equation. Use row space explicitly before its symbol.

## Replacement openings

### 345 · Bases for the null space, column space and row space

Which vectors can we read from an echelon form, and which must come from the original matrix? In $A=\begin{psmallmatrix}1&2\\1&2\end{psmallmatrix}$, subtracting the first row from the second gives a zero row. The first column changes from $(1,1)$ to $(1,0)$, but the equation $x_1+2x_2=0$ stays the same. The row space, the span of the rows, also stays the same.

### 357 · The column space

Which of two proportional columns can we drop? In the matrix above the second column is twice the first, so the first alone spans the column space. Row operations preserve the relation between columns even when the columns themselves change.

### 405 · The row space

Why may we keep the reduced rows? Replacing $\vv r_2$ by $\vv r_2-2\vv r_1$ gives a combination of the old rows. Adding $2\vv r_1$ recovers the old row from the new ones. The two row spans are equal.

### 427 · The null space

How does a free variable contribute a basis vector? In $x_1+2x_2=0$, setting $x_2=1$ gives $(-2,1)$. Every solution is $x_2(-2,1)$. With several free variables, set one to $1$ and the others to $0$ in turn.

### 512 · Dimension

Can one plane have bases of different sizes? Solving $x+2y+z=0$ gives $(x,y,z)=y(-2,1,0)+z(-1,0,1)$. The two free variables give a basis of two vectors. Could another basis require more or fewer?

### 567 · Extending an independent set to a basis

How can a single vector in $\RR^2$ be extended to a basis? Adding $(2,2)$ to the list containing $(1,1)$ gives no new vectors in the span. Adding $(1,0)$ gives two independent vectors. At each step choose a vector outside the current span.

### 668 · Rank and the Rank Theorem

How many input coordinates can vary while the output stays fixed? The equation $x_1+2x_2=0$ has one pivot and one free variable. The two counts add to the number of columns because every column is either a pivot column or a nonpivot column.
