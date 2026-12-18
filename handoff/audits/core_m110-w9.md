# Math 110 week 9 opening audit

Examined the [handout](../../semesters/2026-fall/math110/handouts/2026-10-26-trace-inner-products/handout.tex), the [course profile](../../semesters/2026-fall/math110/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math110/handouts/2026-10-26-trace-inner-products/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 26 · Prerequisites | Changing basis and triangularizing preserve information about an operator. | PASS. The prerequisites supply the two rules before use. |
| 78 · Trace | A number computed in one basis can describe the operator only if every basis gives the same answer. | FAIL. The top-level opening only fixes notation. |
| 81 · A number that every matrix of $T$ shares | Changing the basis tests a proposed formula for an invariant. | PASS. Two similar matrices give a numerical test before the general calculation. |
| 210 · Trace and eigenvalues | Compute the trace in a triangular basis where the eigenvalues occur with multiplicity. | PASS. The two-basis calculation supplies the example and Jordan form explains it. |
| 301 · Commutators and the equation $ST-TS=I$ | The trace of a difference of the two products vanishes, which rules out the identity in positive finite dimension over the reals or complexes. | PASS. Differentiation and multiplication show why dimension matters. |
| 357 · Inner products and norms | The vector-space operations alone do not specify distance or perpendicularity. | FAIL. The section starts with a second heading and misses an immediate problem about distance. |
| 359 · Inner products | A complex squared length must be positive on every nonzero vector. | PASS. The direct attempt with $(1,i)$ gives zero and motivates conjugation. |
| 477 · Testing whether a formula is an inner product | A candidate can be symmetric and linear yet give zero squared length to a nonzero vector. | FAIL. The test precedes a failure case. |
| 511 · Norms | More than one length function can satisfy the same norm axioms. | PASS. The maximum coordinate magnitude is compared with the inner product length. |
| 546 · Orthogonality and the Cauchy–Schwarz inequality | The real-plane bound suggests a general inequality that does not assume a notion of angle. | PASS. The argument compares two sides of a right triangle. |
| 552 · Orthogonal vectors and the Pythagorean theorem | Perpendicular components have no cross term in squared length. | FAIL. Begins with a definition. |
| 575 · Dropping a perpendicular onto a line | Remove the component along a nonzero vector to leave a perpendicular difference. | PASS. The perpendicularity equation determines the coefficient. |
| 594 · The Cauchy–Schwarz inequality | The length of the part of a vector along a line cannot exceed its full length. | FAIL. The theorem precedes the comparison that gives the bound. |
| 657 · Bounds from the Cauchy–Schwarz inequality | Sums and integrals can be bounded using the two simpler norms. | PASS. A definite integral immediately tests the method. |
| 704 · The triangle inequality | Collinear vectors in the same direction give the greatest possible length of a sum for fixed lengths. | FAIL. Only refers to an unfinished proof. |
| 730 · Angles | Cauchy–Schwarz puts the normalized real inner product in the range of cosine. | FAIL. Gives the definition before justifying its domain. |
| 790 · Which norms come from an inner product? | Eliminating the cross term gives a condition on the norm alone. | PASS. The maximum norm motivates the parallelogram test. |
| 899 · Attention: inner products as matching scores | A dot product compares a query with a key, and the scores determine weights on values. | FAIL. The first line gives a scope note and the abstract model comes before a comparison. |
| 963 · Exercises | Test invariance and the geometry of inner products independently. | PASS. Exercises use the handout’s definitions. |

## Vocabulary and examples

The existing audit identifies attention as an optional application from the notes. Keep the keys, query, values and softmax calculation. The matrix entry sum is enough to identify the inner product and norm without the extra Frobenius name. No unrelated narrative replaces the trace calculation.

## Replacement openings

### 78 · Trace

How much can we find out about the eigenvalues of an operator $T$ without solving an equation of degree $n$? In a basis of eigenvectors, adding the diagonal entries adds the eigenvalues. Can we compute the same sum in any basis, even when there is no basis of eigenvectors?

### 357 · Inner products and norms

Which point of a line is closest to a given vector? In the plane, the point on the horizontal axis closest to $(3,2)$ is $(3,0)$ because the difference $(0,2)$ is perpendicular to the axis. To ask the same question about polynomials we need a way to measure length and perpendicularity.

### 477 · Testing whether a formula is an inner product

Can a sum of squares vanish away from zero? On the real plane take the candidate $(x_1+x_2)(y_1+y_2)$. At $x=y=(1,-1)$ the value is zero. Checking nonnegativity alone would miss the failure of definiteness.

### 552 · Orthogonal vectors and the Pythagorean theorem

Why does a right triangle give a sum of squares? For $u=(3,0)$ and $v=(0,4)$, the squared length of $u+v$ is $9+16$ because the cross term $2u\cdot v$ vanishes. An inner product gives the same test for perpendicularity.

### 594 · The Cauchy–Schwarz inequality

How large can the component along a unit vector be? For $u=(3,4)$ the component along $(1,0)$ has length $3$, at most $5$. The perpendicular part accounts for the difference of the squared lengths. For a general nonzero $v$, the component along $v$ has length $\lvert\langle u,v\rangle\rvert/\lVert v\rVert$.

### 704 · The triangle inequality

Two vectors of lengths $3$ and $4$ can have a sum of length $7$ if they point in the same direction. Perpendicular vectors of those lengths give $5$. To see why the length cannot exceed $7$, expand the square and bound the cross term by Cauchy–Schwarz.

### 730 · Angles

For unit vectors in the real plane the dot product is the cosine of the angle. The unit coordinate vectors have dot product zero and make a right angle. In a real inner product space Cauchy–Schwarz puts the inner product of unit vectors between $-1$ and $1$, so the cosine equation has a solution.

### 899 · Attention: inner products as matching scores

How can an inner product measure agreement with a given vector? For $q=(1,0)$ the dot products with $(2,0)$ and $(0,1)$ are $2$ and $0$. To give greater weight to the first item while keeping the weights positive and summing to one, exponentiate the scores and divide by their sum.
