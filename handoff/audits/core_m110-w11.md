# Math 110 week 11 opening audit

Examined the [handout](../../semesters/2026-fall/math110/handouts/2026-11-09-adjoints-spectral-theorem/handout.tex), the [course profile](../../semesters/2026-fall/math110/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math110/handouts/2026-11-09-adjoints-spectral-theorem/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 14 · Prerequisites | The Riesz representation, invariant subspaces and triangular matrices supply tools for finding orthonormal eigenbases. | PASS. States the field and dimensions before the reference list. |
| 87 · The adjoint | The adjoint represents the functional in the input vector when we take the inner product of an output with a fixed vector. | FAIL. A general double sum precedes the need for the adjoint. |
| 195 · Rules for adjoints | The defining inner product identity determines the order of factors and the conjugated scalar. | FAIL. A proof procedure appears before a case showing why conjugation is necessary. |
| 229 · The adjoint and the dual map | A functional represented by a vector is transformed by the dual map into the functional represented by the adjoint image. | FAIL. The two identifications and the conclusion are compressed into one sentence. |
| 258 · The four subspaces | A vector perpendicular to every output is precisely a vector killed by the adjoint. | FAIL. The four identities precede any reason for them. |
| 357 · Orthonormal eigenbases | Perpendicular eigenvectors remove mixed terms in a quadratic expression. | FAIL. The words quadric and principal axes precede the expression. |
| 452 · Self-adjoint operators | Real orthogonal diagonalization forces equality with the adjoint. | PASS. The necessary condition is tested in one dimension. |
| 499 · Polarization: the values $\ip{Tv$}{<Tv,v>} determine $T$ | Values on one vector at a time can determine mixed inner products over the complex numbers. | PASS. The opening explicitly contrasts the two tests before polarization. |
| 564 · Normal operators | A nonreal diagonal entry can still commute with its conjugate. | PASS. The real two-by-two example motivates the weaker complex criterion. |
| 595 · Real and imaginary parts | The real and imaginary parts of a normal operator are commuting self-adjoint operators. | PASS. The decomposition of a scalar motivates both formulas. |
| 625 · Normality as equal stretching | A norm comparison can detect commutation with the adjoint. | PASS. The first calculation evaluates both products on the same vector. |
| 744 · The real spectral theorem | Induction needs an eigenvector and a perpendicular invariant space. | PASS. The two eigenvector lines of the ellipse give both requirements. |
| 754 · A real eigenvalue | A real self-adjoint map must have a linear factor in its minimal polynomial. | PASS. A real operator with no eigenvalue immediately precedes the argument excluding the quadratic factors. |
| 789 · Invariant complements and the spectral theorem | Self-adjointness preserves perpendicularity to an invariant subspace. | FAIL. The referent of the second fact is several paragraphs away. |
| 833 · Orthogonal diagonalization of a symmetric matrix | Orthonormal eigenvectors turn a matrix inverse into a transpose. | PASS. The first computation justifies the inverse identity. |
| 902 · Example: reversible Markov chains | A different inner product can make the transition operator self-adjoint. | PASS. The familiar three-state chain gives a concrete test. |
| 948 · Symmetric matrices in graphs and calculus | Undirected edges and equal mixed derivatives give equal entries on opposite sides of the diagonal. | FAIL. The heading leads to definitions without the reason symmetry matters. |
| 957 · The complex spectral theorem | Over the complex numbers triangularization and normality together force a diagonal matrix in an orthonormal basis. | FAIL. The proof references directions of an equivalence before posing the converse. |
| 1058 · Other proofs that normal operators are diagonalizable | The obstruction to diagonalization is a nontrivial generalized eigenvector chain. | FAIL. The list of methods precedes the obstruction they exclude. |
| 1103 · Exercises | Test adjoints and orthonormal diagonalization. | PASS. The first exercise gives its field and a map. |
| 1172 · Independent check | The inner product determines the adjoint. | PASS. A weighted coordinate example requires recomputing the adjoint. |
| 1184 · Hints | Guidance supplies proof starting points. | PASS. The hint list is separate from the prompts. |

## Vocabulary and examples

The label quadric adds vocabulary before the familiar quadratic expression. Use the expression and the ellipse. The Markov chain, graph and mixed partial examples apply the same symmetry test, so they can stay. The existing materials do not establish whether every technical name appears in the private notes.

## Replacement openings

### 87 · The adjoint

How can we test whether a vector is perpendicular to every output of a linear map? For $T(x,y)=x+2y$ over the reals, the inner product of $T(x,y)$ with $z$ equals the inner product of $(x,y)$ with $(z,2z)$. The second formula uses the input vector directly. We want a map from outputs back to inputs that gives the same identity in any inner product spaces.

### 195 · Rules for adjoints

Which scalar acts in the second entry when the first entry is multiplied by $i$? On the complex line, $\langle ix,y\rangle=ix\bar y=\langle x,-iy\rangle$. Conjugating the scalar accounts for the sign. The same defining equation determines what happens to a composition.

### 229 · The adjoint and the dual map

If a functional measures the first coordinate of $T(x,y)=(x+y,y)$, composing gives $(x,y)\mapsto x+y$. The original functional is the dot product with $(1,0)$ and the composite is the dot product with $(1,1)$. Which map takes one representing vector to the other?

### 258 · The four subspaces

How do we find all vectors perpendicular to the range without first computing a basis of the range? For $T(x,y)=(x,0)$, the outputs lie on the horizontal axis and the perpendicular vectors lie on the vertical axis. The adjoint kills exactly those vectors. The defining identity explains why.

### 357 · Orthonormal eigenbases

How can we choose perpendicular coordinates so that a mixed term disappears? In $(x_1+x_2)^2$ one coordinate along $(1,1)$ suffices. For a sum of several terms we want one orthonormal basis that works for the whole expression.

### 789 · Invariant complements and the spectral theorem

After finding one eigenvector, can we restrict the operator to the perpendicular space? A diagonal matrix preserves each coordinate axis of the plane. In general we need every vector perpendicular to an invariant subspace to remain perpendicular after applying the operator.

### 948 · Symmetric matrices in graphs and calculus

When does the real spectral theorem provide perpendicular eigenvectors without any calculation of roots? For a graph with two vertices joined by one undirected edge, the two off-diagonal entries both equal $1$. More generally a symmetric matrix can arise whenever exchanging two indices leaves the entry unchanged.

### 957 · The complex spectral theorem

Why should a normal complex operator have an orthonormal eigenbasis? For an upper-triangular two-by-two matrix, the first column has one possibly nonzero entry. Equality of the lengths of the first column and first row forces the entry above the diagonal to vanish. We need an orthonormal basis that makes the matrix upper triangular.

### 1058 · Other proofs that normal operators are diagonalizable

Why can a normal operator have no missing eigenvector directions? For $T(x,y)=(y,0)$, the nonzero vector $(1,0)$ lies in both the range and the null space. For a normal operator those spaces are perpendicular. Applying the same argument to $T-\lambda I$ rules out a chain of length two.
