# Math 54 week 9 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-10-19-orthogonality-projections/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-10-19-orthogonality-projections/audit.md). Checked the Berkeley second custom edition of Linear Algebra and Differential Equations, sections 6.1–6.3. Private lecture notes were unavailable. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 14 · Prerequisites | Recall that each output entry is a row times the input. | PASS. W1 supplies the calculation. |
| 53 · Length, distance and orthogonality | Measure how far an attainable output lies from the target. | FAIL. The abstract inconsistent system supplies no distances. |
| 148 · Orthogonal complements | Require the error to be perpendicular to every direction in the subspace. | FAIL. The closest point is asserted before testing any direction. |
| 311 · Orthogonal bases | Take dot products to isolate one weight at a time. | FAIL. The claim about weights precedes the cancellation. |
| 315 · Projection onto a line | Make the error perpendicular to the line. | PASS. The unknown multiple in the line example gives a scalar equation. |
| 372 · Coordinates in an orthogonal basis | Use the same cancellation on a plane. | PASS. A two-vector expansion precedes the dot product. |
| 493 · Orthogonal projection onto a subspace | Add components along perpendicular lines to obtain the nearest point. | FAIL. The formula comes before a calculation. |
| 539 · The Best Approximation Theorem | Compare distances using a right triangle. | PASS. The line case leads directly to the general triangle. |
| 626 · When the basis is not orthogonal | Remove the component shared with an earlier vector. | FAIL. No failed sum illustrates why orthogonality matters. |
| 670 · Orthonormal bases and orthogonal matrices | Use unit vectors so a dot product returns a coordinate directly. | FAIL. The simplification precedes a unit vector. |
| 674 · Matrices with orthonormal columns | Collect all weights in a single transpose product. | FAIL. The matrix rule appears first. |
| 717 · Orthogonal matrices | Understand when transposition undoes multiplication in both orders. | FAIL. The definition hides why the matrix must be square. |
| 766 · The projection matrix $UU^{\mathsf T}$ | Recover the projected vector from the weights. | FAIL. The two matrix products appear before a concrete input. |
| 813 · Textbook exercises | Practice projection and orthogonality. | PASS. The assigned examples are grouped by section. |
| 821 · Exercises | Calculate distances and dot products. | PASS. P1 supplies explicit vectors. |

## Vocabulary and examples

Retain orthogonal complement, orthogonal projection and best approximation. The inconsistent equations use Lay’s reason for measuring distance. No outside story was found.

## Replacement openings

### 53 · Length, distance and orthogonality

The equations $x=1$ and $x=3$ cannot both hold. Which pair $(x,x)$ comes closest to $(1,3)$? The choice $x=1$ misses by $2$ in the second coordinate. The choice $x=2$ misses by $1$ in each coordinate, a distance of $\sqrt2$.

### 148 · Orthogonal complements

Why must the error be perpendicular to the entire subspace? For $(1,2,3)$ and the $xy$-plane, the candidate $(1,0,0)$ leaves error $(0,2,3)$ perpendicular to the $x$-axis. Moving to $(1,2,0)$ reduces the distance from $\sqrt{13}$ to $3$. The remaining error $(0,0,3)$ is perpendicular to every vector in the plane.

### 311 · Orthogonal bases

How can we recover one weight without solving for the others? If $\vv y=c_1(1,1)+c_2(1,-1)$, then $\vv y\cdot(1,1)=2c_1$ because $(1,-1)\cdot(1,1)=0$. The component along $(1,1)$ is $c_1(1,1)$.

### 493 · Orthogonal projection onto a subspace

How can projections onto lines give the closest point in a plane? For $(1,2,3)$ the projections onto the coordinate axes in the $xy$-plane are $(1,0,0)$ and $(0,2,0)$. Their sum $(1,2,0)$ leaves an error perpendicular to both axes. Orthogonality ensures that adding one component preserves the other.

### 626 · When the basis is not orthogonal

Why not add projections onto any two spanning lines? Projecting $(1,0)$ onto the lines through $(1,0)$ and $(1,1)$ gives $(1,0)$ and $(1/2,1/2)$. Their sum misses $(1,0)$ even though the two vectors span $\RR^2$. Subtracting $(1,0)$ from the second basis vector gives $(0,1)$ and preserves the span.

### 670 · Orthonormal bases and orthogonal matrices

Why divide each basis vector by its length? Along $(2,0)$ the weight of $(6,4)$ is $12/4=3$. Along $(1,0)$ the weight is the dot product $6$. Both weights give the same component $(6,0)$.

### 674 · Matrices with orthonormal columns

Can one product recover both weights? For columns $(0,1)$ and $(1,0)$ the weights of $(6,4)$ are $4$ and $6$. The transpose places the two columns in rows, so multiplication computes both dot products.

### 717 · Orthogonal matrices

Does transposing undo multiplication in both orders? For the single column $U=(1,0)^{\mathsf T}$, $U^{\mathsf T}U=[1]$ but $UU^{\mathsf T}$ sends $(x,y)$ to $(x,0)$. For a square matrix a left inverse is also a right inverse.

### 766 · The projection matrix $UU^{\mathsf T}$

What does the reverse product do for a rectangular matrix? If $U$ has columns $(1,0,0)$ and $(0,1,0)$, then $U^{\mathsf T}$ sends $(1,2,3)$ to $(1,2)$. Multiplying by $U$ returns $(1,2,0)$, the closest point in the column space.
