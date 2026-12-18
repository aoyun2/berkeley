# Math 110 week 10 opening audit

Examined the [handout](../../semesters/2026-fall/math110/handouts/2026-11-02-orthogonality-projections/handout.tex), the [course profile](../../semesters/2026-fall/math110/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math110/handouts/2026-11-02-orthogonality-projections/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 29 · Prerequisites | Inner products describe perpendicular components and their lengths. | PASS. The stated conventions distinguish real from complex scalars. |
| 79 · Orthonormal bases | Perpendicular unit basis vectors let us find one coordinate independently of the others. | FAIL. The full expansion precedes the failed dot product, followed by an attribution about Gram. |
| 218 · The Gram–Schmidt procedure | Successively remove the directions already chosen while preserving the span of each initial list. | FAIL. The span equality comes first. |
| 381 · Optional example: Parseval's identity for $f(x)=x$ | Finite orthonormal expansions bound a sum of squared coefficients even when the functions do not span the space. | FAIL. An optionality notice obscures why a function space is useful. |
| 402 · The Riesz representation theorem | Ask which vector represents evaluation by an inner product. | FAIL. The representation and coefficient formula are given before the question. |
| 459 · Orthogonal complements | Subtracting the components along a subspace leaves a vector perpendicular to the entire subspace. | FAIL. Two identities use the complement before the residual is described. |
| 586 · A basis-free proof of the Riesz representation theorem | A nonzero functional vanishes on a subspace with just one perpendicular direction. | FAIL. The null space is used, but the relevance of its perpendicular direction is left to the formula. |
| 617 · Orthogonal projections and best approximation | The nearest point leaves a perpendicular error, so every competing point adds a squared distance. | FAIL. The equation comes first, followed by a comet narrative. |
| 691 · Projectors | A projection fixes its range, so applying it twice changes nothing. | PASS. The argument begins with the action on projected vectors. |
| 736 · Properties of $P_U$ and how to compute it | Coordinates along an orthonormal basis of a subspace determine the projection. | FAIL. The list of nine properties precedes the computational idea. |
| 856 · Least squares and the pseudoinverse | Projection chooses the closest attainable output. A second perpendicularity condition chooses the shortest input. | FAIL. The minimum-norm conclusion precedes the problem of choosing among several inputs. |
| 1008 · Exercises | Compute and justify representations, projections and minimizers. | PASS. The problem list separates assigned work from extra practice. |

## Vocabulary and examples

The two historical accounts about Gram and fitting comets displace the coordinate and approximation problems. Preserve the function approximation and the overdetermined system as mathematical applications. Keep the example using Bessel’s inequality, with the infinite-series identity distinguished from the finite inequality. The label idempotent is unnecessary alongside projector.

## Replacement openings

### 79 · Orthonormal bases

Can we find one coordinate without solving for all the others? In the basis $(1,0),(1,1)$, the vector $(4,2)$ has coefficients $2,2$. Yet its dot product with $(1,0)$ is $4$. The other basis vector contributes to that dot product. Perpendicular unit vectors remove every such extra term.

### 218 · The Gram–Schmidt procedure

How can we replace a basis by perpendicular unit vectors without changing what the first $j$ vectors span? For $(1,0),(1,1)$, subtract $(1,0)$ from $(1,1)$ to get $(0,1)$. The old second vector is the sum of the new vectors, so we can still form every original combination.

### 381 · Optional example: Parseval's identity for $f(x)=x$

How much of the squared length of $f(x)=x$ on $[0,1]$ can a finite orthonormal list account for? The constant function $1$ alone has coefficient $\int_0^1 x\,dx=1/2$, contributing $1/4$ toward the total squared length $1/3$. Bessel's inequality bounds the additional contributions.

### 402 · The Riesz representation theorem

A coordinate of a vector in an orthonormal basis is a linear functional given by an inner product. Can every linear functional be written that way? For example, $(x,y)\mapsto 2x-y$ on the real plane is the dot product with $(2,-1)$. Which polynomial could represent evaluation at $1$?

### 459 · Orthogonal complements

What remains after subtracting all components along a subspace $U$? On the horizontal axis, subtracting $(3,0)$ from $(3,2)$ leaves $(0,2)$, perpendicular to every vector of the axis. We want to describe all such remainders for an arbitrary subspace.

### 586 · A basis-free proof of the Riesz representation theorem

A functional vanishes on its null space, so only the perpendicular part of the input can affect its value. For $(x,y)\mapsto 2y$, that part lies on the vertical axis. Why is a single perpendicular direction enough for any nonzero functional?

### 617 · Orthogonal projections and best approximation

When $Ax=b$ is inconsistent, which vector in the range of $A$ is closest to $b$? The equations $x=1$ and $x=3$ require $(x,x)$ to equal $(1,3)$. The point $(2,2)$ leaves the error $(-1,1)$ perpendicular to the line. Pythagoras explains why any other choice increases the distance.

### 736 · Properties of $P_U$ and how to compute it

How do we compute a projection without first finding a basis of the perpendicular space? For the coordinate plane in three dimensions, the first two coordinates of $(2,3,4)$ give $(2,3,0)$. In any orthonormal basis of a subspace, the same inner products give the coefficients we keep.

### 856 · Least squares and the pseudoinverse

What should we do when no line passes through all three data points? For $(0,1),(1,0),(2,2)$ the first two points give the line $y=1-t$, which misses the third. Minimize the sum of squared errors. If several inputs give the same best output, which input has smallest norm?
