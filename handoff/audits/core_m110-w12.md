# Math 110 week 12 opening audit

Examined the [handout](../../semesters/2026-fall/math110/handouts/2026-11-16-positive-isometries-svd/handout.tex), the [course profile](../../semesters/2026-fall/math110/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math110/handouts/2026-11-16-positive-isometries-svd/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 25 · Prerequisites | The adjoint and the spectral theorem let us study lengths by a self-adjoint operator. | PASS. The conventions distinguish input and output dimensions. |
| 107 · Positive operators | Squared output length is controlled by a positive operator on the input space. | PASS. The opening matrix lacks real eigenvectors, but its transpose product has a useful eigenbasis. |
| 150 · Six descriptions of a positive operator | Nonnegative eigenvalues can be replaced by their square roots in an orthonormal basis. | FAIL. The general calculation assumes the motivation for taking square roots. |
| 233 · Deciding whether a matrix is positive | The sign of the inner product with the original vector depends on the eigenvalues of a self-adjoint matrix. | FAIL. The angle is introduced for arbitrary scalars and possibly zero images. |
| 305 · The positive square root | The positive requirement distinguishes the desired square root from other square roots. | PASS. The example with two square roots of the identity grounds uniqueness. |
| 377 · Inner products on $\FF^n$ | A positive definite matrix encodes an inner product. | PASS. A specific mixed polynomial in the coordinates motivates a matrix test. |
| 410 · Covariance matrices and principal directions | An eigenvector of a covariance matrix gives the direction of greatest spread. | FAIL. The goal is clear, but no projected data are compared before the general result. |
| 480 · Isometries | If two maps change lengths by the same amounts, an isometry can relate their outputs. | PASS. The square root and the original map agree on the two stretches. |
| 567 · Reflections | Reflection negates one perpendicular component and fixes the rest. | FAIL. The formula appears without a unit normal or any reason for the factor two. |
| 625 · QR and Cholesky factorizations | An orthonormal basis of the range reduces a least-squares problem to a triangular system. | PASS. The cost of forming the normal equations motivates the factorization. |
| 683 · Polar decomposition | Separate the positive change of length from an isometry, as for a complex scalar. | PASS. The quarter turn and complex absolute value precede the general case. |
| 804 · A formula for real $2\times2$ matrices | The sign of the determinant tells us which isometry can occur in the real plane. | FAIL. The rule appears before the reason to avoid a square root. |
| 851 · The singular value decomposition | Even with different input and output spaces we can find orthonormal input directions with perpendicular images. | FAIL. The section states existence before asking why two bases are useful. |
| 861 · Singular values | The eigenvalues of the positive product are squared stretches. | FAIL. An auxiliary proposition comes before the reason to study zero eigenvalues. |
| 897 · The decomposition | Normalizing each nonzero image yields the output directions in the expansion. | FAIL. The theorem appears before an example distinguishing zero images from the nonzero output directions. |
| 1063 · Largest stretch and the spectral norm | The greatest singular value bounds the ratio of output length to input length. | PASS. The two stretches of the opening matrix give the target before the proof. |
| 1101 · Best low-rank approximation | A rank bound forces a loss of directions. Omitting the smallest stretches minimizes the worst error. | FAIL. Storage counts precede the approximation question. |
| 1172 · The pseudoinverse and least squares | Undo only the positive stretches and set the undetermined input components to zero. | FAIL. The abstract inverse precedes a concrete failure of invertibility. |
| 1208 · Exercises | Compare positivity, singular values and approximation in concrete problems. | PASS. The first problem gives real symmetric matrices and asks for their classification. |
| 1261 · Hints | Hints indicate a first operation for optional problems. | PASS. The guidance is separate from the problem set. |

## Vocabulary and examples

The packet’s earlier audit identifies covariance and principal directions as course applications. Retain them. Replace the data cloud description with specific points and the extra hyperplane label with the perpendicular subspace. The polar decomposition and SVD arguments include commentary about the course’s proof order. State the arguments directly.

## Replacement openings

### 150 · Six descriptions of a positive operator

Can we describe a positive operator as a square without changing its eigenvectors? Multiplying one coordinate by $9$ and a second by $4$ is the same as applying $\operatorname{diag}(3,2)$ twice. The same construction works along an orthonormal eigenbasis with nonnegative eigenvalues.

### 233 · Deciding whether a matrix is positive

How can we check positivity without testing every vector? The matrix with diagonal entries $1,1$ and off-diagonal entries $2,2$ has positive entries but sends $(1,-1)$ to $(-1,1)$. The inner product with the original vector is negative. For a self-adjoint matrix we can test the signs on an orthonormal eigenbasis.

### 410 · Covariance matrices and principal directions

Which direction gives the largest variance after projection? The two points $(-2,0),(2,0)$ project to the same point on the vertical axis and stay four units apart on the horizontal axis. For an arbitrary list of points we need to compare all unit directions.

### 567 · Reflections

Reflection in the horizontal axis keeps the horizontal component and reverses the vertical component. For $(3,2)$ the change is $(0,-4)$, twice the negative of the vertical component. For a unit vector $u$, subtract twice the component along $u$ to reflect across $u^\perp$.

### 804 · A formula for real $2\times2$ matrices

Can we find the isometry in a plane polar decomposition without first finding the positive square root? For $\operatorname{diag}(2,-3)$ the positive part scales by $2$ and $3$, leaving a reflection. A positive invertible factor has positive determinant, so the original determinant determines the sign for the isometry.

### 851 · The singular value decomposition

How can we describe a map when input and output vectors belong to different spaces? For $T(x,y)=(3x,2y,0)$ the unit coordinate vectors have perpendicular images of lengths $3$ and $2$. We can use separate orthonormal bases for inputs and outputs. Which input vectors have perpendicular images for a general map?

### 861 · Singular values

What does a zero stretch tell us? For $T(x,y)=(3x,0)$ the squared stretches on the coordinate axes are $9$ and $0$. The second axis is exactly the null space. We need to see why $T$ and $T^*T$ always kill the same inputs.

### 897 · The decomposition

How do the input coordinates determine the output? For $T(x,y)=(3x,0)$ only the first coordinate contributes. Divide $(3,0)$ by its length to obtain the output direction $(1,0)$. There is no direction to normalize for the zero image.

### 1101 · Best low-rank approximation

Which direction should a rank-one approximation discard? For $\operatorname{diag}(4,2)$ discarding the second direction gives worst error $2$ on unit inputs. Discarding the first gives $4$. Can a different rank-one map improve on $2$?

### 1172 · The pseudoinverse and least squares

How can we undo the action of a map that sends some directions to zero? For $T(x,y)=(3x,0)$ and target $(6,1)$, choosing $x=2$ makes the error as small as possible. Every $y$ gives the same error, and $y=0$ gives the shortest input. The singular value decomposition makes the same choice one coordinate at a time.
