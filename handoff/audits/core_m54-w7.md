# Math 54 week 7 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-10-05-coordinates-eigenvalues/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-10-05-coordinates-eigenvalues/audit.md). Checked the Berkeley second custom edition of Linear Algebra and Differential Equations, sections 4.4, 4.6, 5.1 and 5.2 (PDF pp. 245–254, 263–269 and 287–303). Private lecture notes were unavailable. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 14 · Prerequisites | Recall how spanning and independence give unique weights. | PASS. W1 links the basis and dimension criteria. |
| 77 · Coordinate systems | Reduce questions about vectors such as polynomials to coordinate columns. | FAIL. An abstract goal replaces an actual column of weights. |
| 81 · Coordinates relative to a basis | Changing the basis changes the weights for the same vector. | PASS. Two descriptions of $(1,6)$ come first. |
| 111 · Coordinates in $\RR^n$ | A matrix of basis columns converts weights to standard coordinates. | FAIL. The matrix is named before its action appears. |
| 179 · The coordinate mapping | Use uniqueness to transfer addition and scaling to coordinate columns. | FAIL. The general claim comes before any addition. |
| 245 · Change of basis | Convert the same vector to new coordinates with one matrix. | FAIL. The matrix rule comes before a changed coordinate pair. |
| 249 · The change-of-coordinates matrix | Convert basis vectors once to handle every input. | PASS. The two-stage calculation shows the repeated work. |
| 312 · Computing $P_{\mathcal C\leftarrow\mathcal B}$ in $\RR^n$ | Use a common coefficient matrix for all the columns. | FAIL. The formula for column $j$ precedes the systems it combines. |
| 397 · Eigenvectors and eigenvalues | Repeated multiplication is simple for vectors whose images are scalar multiples. | FAIL. The general power rule precedes the example and a negative multiple is said to preserve direction. |
| 407 · Eigenvectors and eigenspaces | Find all vectors with the same scalar multiplier. | FAIL. The definition precedes the reason to solve a homogeneous equation. |
| 510 · Triangular matrices and the eigenvalue $0$ | Recognize a free variable from a missing diagonal pivot in a square triangular matrix. | FAIL. The result is stated before any shift by a diagonal entry. |
| 538 · Eigenvectors for distinct eigenvalues are independent | Distinct eigenvalues ensure the independent directions needed for an expansion. | PASS. The opening first compares two eigenvectors on a single line. |
| 569 · The characteristic equation | Find every scalar making the shifted system singular. | FAIL. The determinant criterion and polynomial degree appear before testing a candidate. |
| 573 · Finding every eigenvalue with a determinant | Replace separate tests by one determinant equation. | PASS. The tests of 4 and 5 precede the factored polynomial. |
| 673 · The characteristic polynomial | Count the possible roots by finding the degree. | FAIL. The opening discusses leading terms without a reason for the count. |
| 738 · Computing eigenvalues | Choose a sparse column and leave the factors visible. | PASS. The three by three matrix immediately shows the advantage of expanding at two zeros. |
| 792 · Similar matrices | Recognize the same transformation in different bases. | FAIL. The definition precedes the reason for the two coordinate changes. |
| 833 · Discrete dynamical systems | Compute the next state by updating each eigenvector coefficient separately. | FAIL. The full expansion appears before the recurrence or an initial state. |
| 911 · Textbook exercises | Select practice by coordinate and eigenvalue topics. | PASS. The list is grouped by section. |
| 920 · Exercises | Compute a coordinate column. | PASS. The first problem supplies a vector and an ordered basis. |

## Vocabulary and examples

The matrix example with multiplier $-4$ preserves a line and reverses direction. Keep the system of repeated updates. No outside story was identified.

## Replacement openings

### 77 · Coordinate systems

Is $2-t^2$ a linear combination of $1+t$ and $t+t^2$? Relative to $1,t,t^2$, the polynomial $2-t^2$ has weights $2,0,-1$. Put the weights in a column in that order. Matching coefficients gives $c_1(1,1,0)+c_2(0,1,1)=(2,0,-1)$. The first and last entries force $c_1=2$ and $c_2=-1$, so the middle entry is $1$ instead of $0$.

### 111 · Coordinates in $\RR^n$

How do we recover $(1,6)$ from its new coordinates? The weights $-2,3$ give $-2(1,0)+3(1,2)=(1,6)$. Putting the two basis vectors in the columns of a matrix gives the same calculation as a matrix product.

### 179 · The coordinate mapping

Can we add the coordinates instead of the polynomials? In the basis $1,t$, the sum $(1+2t)+(3-t)=4+t$ gives the coordinate sum $(1,2)+(3,-1)=(4,1)$. Multiplying a polynomial by $2$ also doubles both coordinates.

### 245 · Change of basis

Why change coordinates? The vector $(4,2)$ has weights $(3,1)$ in the basis $(1,1),(1,-1)$ and weights $(2,2)$ in the basis $(1,0),(1,1)$. If we must convert many vectors between those bases, we want a single matrix taking one list of weights to the other.

### 312 · Computing $P_{\mathcal C\leftarrow\mathcal B}$ in $\RR^n$

How many reductions do we need for a change of basis? For the bases $\mathcal B$ and $\mathcal C$ above, finding the new coordinates of $(1,1)$ and $(1,-1)$ uses the same coefficient columns $(1,0)$ and $(1,1)$. Append both right sides and reduce once.

### 397 · Eigenvectors and eigenvalues

How can we compute $A^{100}\vv x$ without a hundred matrix products? If $A\vv x=-4\vv x$, then $A^2\vv x=16\vv x$. Each multiplication leaves the vector on the same line, although a negative factor reverses its direction.

### 407 · Eigenvectors and eigenspaces

Which vectors does the preceding matrix multiply by $-4$? The first equation is $x_1+6x_2=-4x_1$, or $5x_1+6x_2=0$. The second gives the same condition. Every multiple of $(6,-5)$ works, but the zero vector would work for every scalar.

### 510 · Triangular matrices and the eigenvalue $0$

Which shifts make a triangular matrix singular? For $A=\begin{psmallmatrix}2&1\\0&0\end{psmallmatrix}$, $A\vv x=\vv 0$ has the nonzero solution $(1,-2)$ and $(A-2I)\vv x=\vv 0$ has $(1,0)$. Every other shift has two nonzero diagonal entries and hence two pivots.

### 569 · The characteristic equation

How can we tell when we have found every eigenvalue? Knowing that $A(1,1)=4(1,1)$ for $A=\begin{psmallmatrix}3&1\\1&3\end{psmallmatrix}$ gives one value. To find them all, keep the scalar unknown and ask when $(A-\lambda I)\vv x=\vv 0$ has a nonzero solution.

### 673 · The characteristic polynomial

How many different eigenvalues can an $n\times n$ matrix have? For the $2\times2$ matrix with diagonal entries $3$ and off-diagonal entries $1$, $(3-\lambda)^2-1$ has degree two. Both factors of $\lambda$ in the leading term come from the diagonal.

### 792 · Similar matrices

What happens to the matrix when we interchange the two basis vectors? The map $(x,y)\mapsto(2x,3y)$ has diagonal entries $2,3$ in the usual order and $3,2$ in the reverse order. The matrix changes while the eigenvalues stay the same.

### 833 · Discrete dynamical systems

How does a repeated matrix update change a starting vector? For $A=\begin{psmallmatrix}2&0\\0&1/2\end{psmallmatrix}$ and $\vv x_0=(1,1)$, the rule $\vv x_{k+1}=A\vv x_k$ gives $\vv x_1=(2,1/2)$ and $\vv x_2=(4,1/4)$. Each coordinate changes by its own factor. The same calculation works in a basis of eigenvectors.
