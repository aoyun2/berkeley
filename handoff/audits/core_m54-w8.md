# Math 54 week 8 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-10-12-diagonalization-complex-eigenvalues/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-10-12-diagonalization-complex-eigenvalues/audit.md). Checked the Berkeley second custom edition of Linear Algebra and Differential Equations, sections 5.3–5.5. Private lecture notes were unavailable. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 14 · Prerequisites | Use products column by column. | PASS. W1 recalls diagonal multiplication. |
| 67 · Diagonalization | Compute a large power for every input by choosing suitable coordinates. | FAIL. The heading leads straight to a subsection. |
| 69 · Powers of a matrix from its eigenvectors | Apply the eigenvector expansion to every input. | PASS. The previous calculation for one input leads to a concrete matrix. |
| 145 · The Diagonalization Theorem | Recognize the eigenvector equations in the columns of AP. | PASS. The preceding factorization motivates the converse. |
| 171 · When is a matrix diagonalizable? | Decide whether the eigenspaces supply a basis. | FAIL. The sufficient condition for distinct roots comes before the reason to count vectors. |
| 361 · Eigenvectors and linear transformations | Choose coordinates to simplify a transformation. | FAIL. The general product appears before a sample action. |
| 369 · The matrix of a linear transformation | Read the columns from the basis images. | PASS. Differentiation on polynomials supplies a concrete transformation. |
| 440 · The $\mathcal B$-matrix of a matrix transformation | Convert to standard coordinates before applying the map and back afterward. | FAIL. The opening identifies a formula without deriving its order. |
| 505 · Complex eigenvalues | Find real coordinates for a matrix with no real eigenvectors. | PASS. A computed orbit leads to a quadratic with no real zeros. |
| 515 · Complex numbers as rotations and scalings of the plane | Describe rotation and scaling by multiplication. | FAIL. A definition precedes the geometric reason for introducing the new scalar. |
| 596 · Complex eigenvalues and eigenvectors | Allow complex coordinates when the characteristic polynomial has no real roots. | FAIL. The definition precedes a complex solution. |
| 649 · Real $2\times2$ matrices with complex eigenvalues | Recover a real basis from one complex eigenvector. | PASS. The conjugate pair explains why the first diagonalization uses complex entries. |
| 836 · Textbook exercises | Practice the three matrix descriptions. | PASS. Exercises are grouped by the relevant sections. |
| 844 · Exercises | Use a factorization to compute powers. | PASS. P1 asks for a diagonalization and powers. |

## Vocabulary and examples

The shear example agrees with Lay’s usage. Keep the real and complex descriptions distinct. Rotation and scaling concern coordinates in the chosen basis. No outside story replaces the matrix calculation.

## Replacement openings

### 67 · Diagonalization

How can we find $A^{100}$ without multiplying a hundred copies of $A$? For $D=\begin{psmallmatrix}2&0\\0&3\end{psmallmatrix}$, each multiplication doubles the first coordinate and triples the second. Thus $D^{100}$ has diagonal entries $2^{100},3^{100}$ and zeros elsewhere. Can we choose coordinates that make $A$ diagonal?

### 171 · When is a matrix diagonalizable?

Does a repeated eigenvalue give two independent eigenvectors? Both $I_2$ and $\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$ have characteristic polynomial $(1-\lambda)^2$. Every nonzero vector works for $I_2$, but the second matrix requires $x_2=0$. We need to count independent eigenvectors.

### 361 · Eigenvectors and linear transformations

What does a matrix record about a linear transformation? In a basis of eigenvectors with eigenvalues $2$ and $3$, the vector with coordinates $(1,1)$ goes to the vector with coordinates $(2,3)$. The images of the two basis vectors determine the entire calculation.

### 440 · The $\mathcal B$-matrix of a matrix transformation

Which matrix acts on the new coordinates? If the basis vectors are interchanged, the input coordinates must be interchanged before applying $A$, and the output coordinates must be interchanged afterward. For a general basis the two conversions are inverse matrices.

### 515 · Complex numbers as rotations and scalings of the plane

A quarter-turn sends $(1,0)$ to $(0,1)$ and then to $(-1,0)$. To represent each turn by multiplication by the same number, the square of that number must be $-1$. No real number has that square.

### 596 · Complex eigenvalues and eigenvectors

A quarter-turn sends $(x,y)$ to $(-y,x)$. Can the image equal $i(x,y)$? The equations $-y=ix$ and $x=iy$ hold for $(1,-i)$. Allowing complex entries gives a nonzero solution.
