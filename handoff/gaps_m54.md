# Math 54 (Fall 2026) final review: completeness audit

Review audited: `semesters/2026-fall/math54/finals/final-review/handout.tex` (with `drills-solutions.tex`).
Coverage sources: the 15 weekly handouts `handouts/<week>/handout.tex`, `course-profile.md`, `finals/practice-final/exam.tex` (official, 9 questions; key in `final-review/solutions.tex`), and the 17 true/false items and 23 problems ("Final practice", key in `final-review/solutions.tex`). The audits call this set "additional practice questions" and do not say whether the instructor wrote it, so it is listed as a review-question set.

Scope (from `final-review/audit.md`): the instructor's announcement covers the course calendar except Nagle 10.4. The differential-equations part is Nagle 4.2–4.5, 9.1, 9.4–9.6 and 10.3. Ed puts defective systems and uniform convergence outside the final. The audit below excludes cosine/sine (half-range) series, uniform convergence and the Gibbs phenomenon, defective (generalized-eigenvector) systems, and heat flow. Lay 7.2 (quadratic forms) is cited by no weekly handout, but the review covers it anyway.

Week files are abbreviated by date (for example `08-24` = `handouts/2026-08-24-linear-systems-row-reduction/handout.tex`). Anchors are `\target` names, or the source line number where there is no anchor.

Status: **MISSING** means the review does not have the item at all. **PARTIAL** means the review has only part of it, or states it without the condition, proof or warning that the week teaches.

---

## A. Items missing or only partly covered

### 1. Systems and row reduction (08-24)

1. **PARTIAL — Two solutions give infinitely many.** If $s,t$ solve a linear system, then $s+c(t-s)$ solves it for every $c$, so a system has $0$, $1$ or infinitely many solutions. Source: 08-24 `prop-two-solutions`. The review states the trichotomy (opening box of §1.1) but gives no reason.
2. **MISSING — Row-operation pitfalls.** Scaling a row by $0$ is not allowed and cannot be undone. Several replacements written over one arrow must all use one unchanged source row: doing $R_1\leftarrow R_1-R_2$ and $R_2\leftarrow R_2-R_1$ at once turns both rows into $\pm(R_1-R_2)$ and loses an equation. Source: 08-24 caution at line 138.
3. **MISSING — Uniqueness of the reduced echelon form (Lay Thm 1.1) and the "stop at an echelon form" shortcut.** Pivot positions can be read from any echelon form, so you can count solutions without doing the backward phase. Source: 08-24 `thm-lay-1-1`, shortcuts at line 758.
4. **MISSING — A zero row does not mean infinitely many solutions.** Example: $\left[\begin{smallmatrix}1&0&|&1\\0&1&|&2\\0&0&|&0\\0&0&|&0\end{smallmatrix}\right]$ has two zero rows and a unique solution. Source: 08-24 caution at line 661.
5. **MISSING — The consistency condition as a linear equation in $\vv b$.** Reduce $[A\mid(g,h,k)^{\mathsf T}]$. If the last row becomes $[0\ 0\ 0\mid \alpha g+\beta h+\gamma k]$, then $A\vv x=\vv b$ is consistent iff $\alpha g+\beta h+\gamma k=0$. This equation describes $\Col A$ implicitly. Source: 08-24 example "An equation in $g,h,k$ for consistency" (line 326). Mock 1 Q2(c) and mock 2 Q2(c) ask for exactly this.
6. **MISSING (low priority) — Applications that set up a linear system.** Fitting a quadratic through three points (a Vandermonde system) and steady-state plate temperatures. Source: 08-24 examples at lines 347 and 746.

### 2. Vectors and $A\vv x=\vv b$ (08-31)

7. **PARTIAL — The definition of $A\vv x$ and the three equivalent views.** $A\vv x=x_1\vv a_1+\dots+x_n\vv a_n$, defined only when the number of columns of $A$ equals the number of entries of $\vv x$. The matrix equation, the vector equation and $[\vv a_1\cdots\vv a_n\ \vv b]$ have the same solution set. $\vv b\in\spn\{\vv a_i\}\iff[\vv a_1\cdots\vv a_n\ \vv b]$ is consistent. Source: 08-31 definition at line 302, `thm-lay-1-3`, `prop-vector-eq`, shortcuts at line 286. The review never defines $A\vv x$ or states the span-membership test.
8. **MISSING — Linearity of $A\vv x$.** $A(\vv u+\vv v)=A\vv u+A\vv v$ and $A(c\vv u)=cA\vv u$. Source: 08-31 `thm-lay-1-5`.
9. **MISSING — Count the pivots of $A$, not of $[A\ \vv b]$, when deciding whether the columns span $\RR^m$.** Source: 08-31 caution at line 397.
10. **MISSING — Solution-set cautions.** For $\vv b\neq\vv 0$ the set $\vv p+\spn\{\dots\}$ is not a subspace, because it does not contain $\vv 0$. A free variable has entry $1$ in its own direction vector and $0$ in $\vv p$. Source: 08-31 cautions at lines 571 and 680.
11. **PARTIAL — Dimension shortcuts.** If $n<m$, the columns can never span $\RR^m$. If $n>m$, $A\vv x=\vv 0$ always has a nontrivial solution. A parametric form is checked by $A\vv p=\vv b$ and $A\vv v_i=\vv 0$. Source: 08-31 shortcuts at lines 463 and 697. The review has only "a $3\times5$ matrix cannot have independent columns".

### 3. Linear independence and linear transformations (09-07)

12. **MISSING — Characterization of linearly dependent sets (Lay Thm 1.7).** A set is dependent iff some vector is a combination of the others. If $\vv v_1\neq\vv 0$, some $\vv v_j$ is a combination of $\vv v_1,\dots,\vv v_{j-1}$. Caution: this is true of *some* vector, not every one, as $\{(1,0),(2,0),(0,1)\}$ shows. Source: 09-07 `thm-lay-1-7`, caution at line 184. T9 in the review tests only a consequence.
13. **PARTIAL — Dependence by inspection.** $p>n$ vectors in $\RR^n$ are dependent (Thm 1.8). A set containing $\vv 0$ is dependent (Thm 1.9). Two vectors are dependent iff one is a multiple of the other. Source: 09-07 `thm-lay-1-8`, `thm-lay-1-9`, `fact-two-vectors`, shortcuts at line 217. The review covers these only through the $3\times5$ count and T8/T15.
14. **MISSING — Definition of a linear transformation and its basic properties.** $T(\vv u+\vv v)=T(\vv u)+T(\vv v)$, $T(c\vv u)=cT(\vv u)$, $T(\vv 0)=\vv 0$, $T(\sum c_i\vv v_i)=\sum c_iT(\vv v_i)$. Caution: $T(\vv 0)=\vv 0$ does not make $T$ linear, as $T(x_1,x_2)=(x_1^2,x_2)$ shows. Quick test: a formula with a nonzero constant term is not linear. Source: 09-07 `def-linear-transformation`, `prop-lin-props`, caution at line 263, shortcuts at line 380. The review uses "linear map" (§2.1) without defining it.
15. **MISSING — The standard matrix.** $T(\vv x)=A\vv x$ with $A=[T(\vv e_1)\ \cdots\ T(\vv e_n)]$, and this $A$ is unique (Lay Thm 1.10). Also: the table of plane maps (rotation $\left[\begin{smallmatrix}\cos\varphi&-\sin\varphi\\\sin\varphi&\cos\varphi\end{smallmatrix}\right]$, reflections, shears, projections, contractions and expansions); a composite move found by tracking $\vv e_1,\vv e_2$; images of combinations from two known images; a matrix from the images of two non-standard vectors. Source: 09-07 `thm-lay-1-10`, `tab-rotation`, shortcuts at line 673, examples at lines 311, 529, 538 and 550. Practice Final Q3 needs the standard matrix of $T$ given by a formula.
16. **PARTIAL — One-to-one and onto for non-square $T$.** $T$ is one-to-one iff $T(\vv x)=\vv 0$ has only the trivial solution (Thm 1.11). $T$ is onto iff $A$ has a pivot in every row, and one-to-one iff $A$ has a pivot in every column (Thm 1.12). Cautions: rows go with onto and columns with one-to-one; codomain and range are different sets ($T(x_1,x_2)=(x_1,x_1)$). If $n>m$, $T$ is never one-to-one; if $n<m$, never onto. Source: 09-07 `thm-lay-1-11`, `thm-lay-1-12`, cautions at lines 569 and 604, shortcuts at line 673. The review links one-to-one and onto only to the square case, inside the Invertible Matrix Theorem.

### 4. Matrix algebra and inverses (09-14)

17. **MISSING — The matrix product and its traps.** $AB=[A\vv b_1\cdots A\vv b_p]$; the row–column rule; how to get one row or one column of $AB$. Properties: associative, distributive, $I_mA=A=AI_n$. Traps: $AB\neq BA$; $(A+B)^2=A^2+AB+BA+B^2$; $AB=AC\not\Rightarrow B=C$; $AB=0\not\Rightarrow A=0$ or $B=0$ (take $A=\left[\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right]$, which has $A^2=0$). Source: 09-14 `def-matrix-product`, `thm-lay-2-2`, cautions at lines 163 and 204, shortcuts at line 233.
18. **MISSING — Transpose rules.** $(A^{\mathsf T})^{\mathsf T}=A$, $(A+B)^{\mathsf T}=A^{\mathsf T}+B^{\mathsf T}$, $(rA)^{\mathsf T}=rA^{\mathsf T}$, $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$. Source: 09-14 `thm-lay-2-3`. Practice Final Q1(a) needs these.
19. **MISSING — If the columns of $B$ are dependent, so are the columns of $AB$.** Source: 09-14 `prop-dep-AB`.
20. **MISSING — Algebra of inverses.** The inverse is unique. $(A^{-1})^{-1}=A$, $(AB)^{-1}=B^{-1}A^{-1}$, $(A^{\mathsf T})^{-1}=(A^{-1})^{\mathsf T}$, $(A_1\cdots A_p)^{-1}=A_p^{-1}\cdots A_1^{-1}$, $(A^k)^{-1}=(A^{-1})^k$. The unique solution of $A\vv x=\vv b$ is $\vv x=A^{-1}\vv b$. Caution: $(A+B)^{-1}\neq A^{-1}+B^{-1}$. Also: solving matrix equations for $X$. Source: 09-14 `def-invertible`, `thm-lay-2-5`, `thm-lay-2-6`, `cor-many-inverses`, caution at line 389, example at line 353.
21. **MISSING — For square matrices a one-sided inverse is enough.** If $A,B$ are $n\times n$ and $AB=I_n$, then $BA=I_n$. This fails for non-square matrices: $[1\ 0]\left[\begin{smallmatrix}1\\0\end{smallmatrix}\right]=I_1$, but the product in the other order is not $I_2$. Source: 09-14 shortcuts at line 737.
22. **PARTIAL — The full Invertible Matrix Theorem.** Missing statements: the columns span $\RR^n$; the columns are independent; $T$ is one-to-one and onto; there is $C$ with $CA=I$; there is $D$ with $AD=I$. Missing caution: the theorem applies only to square matrices. Source: 09-14 `thm-lay-2-8`, caution at line 531; 09-28 `thm-imt-continued`.
23. **MISSING — Invertible linear transformations.** $T$ is invertible iff $A$ is invertible, and then $T^{-1}(\vv x)=A^{-1}\vv x$. Source: 09-14 `thm-lay-2-9`.
24. **PARTIAL — Defining the determinant by cofactors.** $C_{ij}=(-1)^{i+j}\det A_{ij}$ with the checkerboard of signs, and expansion down any *column*. The review gives only row expansion. Missing shortcut: expand along the row or column with the most zeros. Source: 09-14 definition at line 599, caution at line 625, `thm-lay-3-1`.
25. **MISSING (minor) — Several right-hand sides at once.** Row-reduce $[A\ \vv b_1\cdots\vv b_k]$ once. Source: 09-14 shortcuts at line 487.

### 5. Determinants and vector spaces (09-21)

26. **MISSING — Adjugate inverse formula.** $A^{-1}=\frac{1}{\det A}\operatorname{adj}A$ with $(\operatorname{adj}A)_{ij}=C_{ji}$. Source: 09-21 `thm-lay-3-8`.
27. **MISSING — Area with shifted vertices.** A parallelogram has area $|\det[\vv q-\vv p\ \ \vv r-\vv p]|$ and the triangle $\vv p\vv q\vv r$ has area $\tfrac12$ of that. The ellipse $x_1^2/a^2+x_2^2/b^2\le1$ has area $\pi ab$, since it is the image of the unit disk. Source: 09-21 shortcuts at line 478, example at line 474.
28. **PARTIAL — Undoing a scaling while reducing.** If you scale a row by $k$ on the way to $U$, then $\det A=\det U/k$. Source: 09-21 caution at line 141.
29. **PARTIAL — Vector-space axioms and their consequences.** The ten axioms; $0\vv u=\vv 0$, $c\vv 0=\vv 0$, $-\vv u=(-1)\vv u$; spaces of matrices and of functions. Caution: $\RR^2$ is not a subspace of $\RR^3$. Source: 09-21 `def-vector-space`, `prop-axiom-consequences`, `ex-more-vector-spaces`, caution at line 521. The review says only that the operations "obey the usual rules of $\RR^n$".
30. **MISSING — Proving a subset is a subspace.** Write it as a span (a column space) or as $\Nul$ of a matrix. Examples of subsets that are not subspaces. Source: 09-21 shortcuts at line 770, example at line 578.
31. **MISSING — $\Nul A\subseteq\RR^n$ but $\Col A\subseteq\RR^m$.** $\Nul A$ is described implicitly and $\Col A$ explicitly. Test $\vv v\in\Nul A$ by computing $A\vv v$; test $\vv b\in\Col A$ by row-reducing $[A\ \vv b]$. Source: 09-21 caution at line 674, shortcuts at line 770.
32. **PARTIAL — Kernel and range of $T:V\to W$.** Both are subspaces; for $T(\vv x)=A\vv x$ they are $\Nul A$ and $\Col A$; the week's example is a map on polynomials. Source: 09-21 `prop-ker-range`, example at line 766. The review uses both only inside rank–nullity.

### 6. Bases, dimension and rank (09-28)

33. **MISSING — Spanning Set Theorem.** Removing a vector that is a combination of the others leaves the span unchanged, and some subset of a spanning set is a basis. Source: 09-28 `thm-lay-4-5`.
34. **PARTIAL — Choosing the right vectors for $\Col A$ and $\Row A$.** A basis of $\Col A$ uses the pivot columns of the *original* $A$, because row operations change the column space. A basis of $\Row A$ uses the nonzero rows of an echelon form, not the first $r$ rows of $A$. Also missing: extracting a basis from a spanning set. Source: 09-28 caution at line 263, shortcuts at line 317.
35. **PARTIAL — Dimension facts.** In a space with an $n$-vector basis, more than $n$ vectors are dependent (Thm 4.9) and every basis has $n$ vectors (Thm 4.10). $\dim\{\vv 0\}=0$, $\dim P_n=n+1$, and infinite-dimensional spaces exist. The subspaces of $\RR^3$, sorted by dimension, are the origin, lines, planes and $\RR^3$. Source: 09-28 `thm-lay-4-9`, `thm-lay-4-10`, `def-dimension`, `ex-subspaces-r3`.
36. **MISSING — Subspaces of a finite-dimensional space (Thm 4.11).** $\dim H\le\dim V$, and an independent set in $H$ can be extended to a basis. To extend in practice, row-reduce $[\vv v_1\cdots\vv v_k\ \vv e_1\cdots\vv e_n]$. Source: 09-28 `thm-lay-4-11`, shortcuts at line 542.
37. **PARTIAL — Rank bounds and the transpose.** $\rank A\le\min(m,n)$; $\rank A^{\mathsf T}=\rank A$; $\dim\Nul A^{\mathsf T}=m-\rank A$. Source: 09-28 caution at line 446, `cor-rank-transpose`. D3 relies on these.
38. **MISSING (minor) — Independence of polynomials and functions.** Source: 09-28 `ex-indep-poly`.

### 7. Coordinates and eigenvalues (10-05)

39. **MISSING — The coordinate map is an isomorphism.** $\vv x\mapsto[\vv x]_{\mathcal B}$ is linear, one-to-one and onto $\RR^n$ (Lay Thm 4.9 in the coordinates section). So you test independence or span in $P_n$ or in a matrix space by row-reducing coordinate vectors. Source: 10-05 `thm-lay-4-9`, shortcuts at line 226.
40. **MISSING — Coordinate cautions.** With the basis $\{1,t,t^2\}$, $[1+2t^2]=(1,0,2)$. The coordinates of a vector in a subspace $H$ lie in $\RR^{\dim H}$, not in the ambient $\RR^n$. Source: 10-05 cautions at lines 208 and 222.
41. **PARTIAL — Change of basis by row reduction.** $[\mathcal C\mid\mathcal B]\to[I\mid P_{\mathcal C\leftarrow\mathcal B}]$; reducing $[\mathcal B\mid\mathcal C]$ gives the inverse. Source: 10-05 shortcuts at line 370, caution at line 289. The review gives only $P_{\mathcal B}^{-1}P_{\mathcal C}$.
42. **MISSING — Eigenvector cautions.** $\vv 0$ is never an eigenvector, but $0$ can be an eigenvalue. Row-reducing $A$ changes its eigenvalues: $\left[\begin{smallmatrix}1&6\\5&2\end{smallmatrix}\right]$ has eigenvalues $7,-4$, and its echelon form has $1,-28$. Source: 10-05 cautions at lines 387 and 405.
43. **MISSING — Degree and top coefficients of the characteristic polynomial.** $\det(A-\lambda I)=(-1)^n\lambda^n+(-1)^{n-1}(\tr A)\lambda^{n-1}+\cdots$. Source: 10-05 `prop-charpoly-degree`.
44. **MISSING — Eigenvalue shortcuts.** $A^k\vv v=\lambda^k\vv v$, and $A^{-1}\vv v=\lambda^{-1}\vv v$ when $A$ is invertible. If every row of $A$ sums to $s$, then $s$ is an eigenvalue with eigenvector $(1,\dots,1)$. If every column sums to $s$, then $s$ is an eigenvalue. For a $2\times2$ matrix with row 1 of $A-\lambda I$ equal to $(a-\lambda,b)$, an eigenvector is $(b,\lambda-a)$. Source: 10-05 shortcuts at lines 527 and 711. Mock 4 Q2(b) relies on these.
45. **MISSING — Discrete dynamical systems.** For $\vv x_{k+1}=A\vv x_k$, $\vv x_k=\sum c_i\lambda_i^k\vv v_i$, and the long-run limit is the part of $\vv x_0$ along the eigenvectors with $\lambda=1$. Source: 10-05 `ex-dynamical`.
46. **PARTIAL — Similarity is not row equivalence.** $\left[\begin{smallmatrix}2&1\\0&2\end{smallmatrix}\right]$ and $2I$ both row-reduce to $I$, and they are not similar. Source: 10-05 caution at line 701. T10 covers only "same characteristic polynomial does not imply similar".
47. **PARTIAL — A real matrix can have no real eigenvalues (a rotation).** Source: 10-05 example at line 639.

### 8. Diagonalization and complex eigenvalues (10-12)

48. **MISSING — Powers by diagonalization.** $A^k=PD^kP^{-1}$. The review mentions repeated multiplication only in its opening box. Source: 10-12 line 75, example at line 78.
49. **MISSING — Limit of $A^k$.** If every eigenvalue is $1$ or satisfies $|\lambda|<1$, then $A^k\to PD_\infty P^{-1}$. Source: 10-12 shortcuts at line 269.
50. **PARTIAL — Order cautions.** $D=P^{-1}AP$, not $PAP^{-1}$. The columns of $P$ and the diagonal of $D$ must be in the same order. Source: 10-12 cautions at lines 100 and 121.
51. **PARTIAL — Eigenspace dimension.** $1\le\dim\Nul(A-\lambda I)\le$ the algebraic multiplicity. Rank test: $\lambda$ of multiplicity $m$ is complete iff $\rank(A-\lambda I)=n-m$. Source: 10-12 `thm-lay-5-7a`, shortcuts at line 269. The review has this only in hint H6.
52. **PARTIAL — $C$ is the $\mathcal B$-matrix (Lay Thm 5.8).** If $A=PCP^{-1}$, then $C=[\vv x\mapsto A\vv x]_{\mathcal B}$, where $\mathcal B$ is the columns of $P$. On $\RR^n$, $[T]_{\mathcal B}=P^{-1}AP$. The eigenvalues of an abstract $T$ come from $[T]_{\mathcal B}$ in any basis. Source: 10-12 `thm-lay-5-8`, shortcuts at line 371.
53. **PARTIAL — More facts about similar matrices.** $B^k=P^{-1}A^kP$; similarity is symmetric and transitive; if $A\vv v=\lambda\vv v$, then $P^{-1}\vv v$ is an eigenvector of $B$. Caution: similar matrices generally have different eigenvectors. Source: 10-12 `prop-similar-facts`, caution at line 367.
54. **MISSING — Fundamental theorem of algebra and conjugate pairs.** An $n\times n$ matrix has $n$ complex eigenvalues counted with multiplicity. For real $A$, if $(\lambda,\vv v)$ is an eigenpair, so is $(\bar\lambda,\bar{\vv v})$, so an odd $n$ forces a real eigenvalue. Source: 10-12 `thm-fta`. Practice Final Q1(f) needs this.
55. **PARTIAL — Rotation–scaling parameters.** $r=\sqrt{a^2+b^2}=\sqrt{\det A}$, and $\varphi$ is the angle of $(a,b)$; you need both $\cos\varphi=a/r$ and $\sin\varphi=b/r$ to fix it. Choosing $a+bi$ instead of $a-bi$ flips $\operatorname{Im}\vv v$ and the sign of $\varphi$. The complex matrix $[\vv v\ \bar{\vv v}]$ diagonalizes $A$ over $\CC$ but is not the real $P$. Source: 10-12 cautions at lines 428 and 490, shortcuts at line 589.
56. **MISSING — $2\times2$ complex eigenvector from one row.** A row $(p\ q)$ of $A-\lambda I$ gives the eigenvector $(q,-p)$. Source: 10-12 shortcuts at line 589; also 11-23 shortcuts at line 264 and 11-16 shortcuts at line 925.
57. **MISSING — Iterates under complex eigenvalues.** $A^k\vv x_0=PC^k(\cdot)$ with $C^k=r^k\,\mathrm{Rot}(k\varphi)$. The iterates trace an ellipse if $r=1$ and spiral outward or inward if $r>1$ or $r<1$. Source: 10-12 "An elliptical orbit" (line 516). Mock 2 Q3(c) asks for $A^8$ and for the $m$ with $A^m$ scalar.

### 9. Orthogonality and projections (10-19)

58. **MISSING — The orthogonal complement.** $W^\perp=\{\vv x:\vv x\cdot\vv w=0\ \forall\vv w\in W\}$. Membership: orthogonal to each generator. $W^\perp$ is a subspace, $W\cap W^\perp=\{\vv 0\}$, $\dim W+\dim W^\perp=n$, and $(W^\perp)^\perp=W$. To compute it, put the spanning vectors as *rows* and find $\Nul$. For a hyperplane $\vv n\cdot\vv x=0$, $W^\perp=\spn\{\vv n\}$. Source: 10-19 definition at line 155, `name-membership-test`, `prop-perp-dim`, `howto-perp`, shortcuts at line 295. The review uses $W^\perp$ 17 times and never defines it.
59. **PARTIAL — Length, distance and angle.** Dot-product properties; $\|c\vv v\|=|c|\,\|\vv v\|$; $\dist(\vv u,\vv v)=\|\vv u-\vv v\|$; normalizing; $\vv u\cdot\vv v=\|\vv u\|\|\vv v\|\cos\theta$, with acute, right or obtuse read from the sign. Source: 10-19 `thm-lay-6-1`, `howto-basic`, shortcuts at line 139.
60. **PARTIAL — Orthogonal sets of nonzero vectors are independent (Thm 6.4).** The proof divides by $\vv u_j\cdot\vv u_j$, which is why the vectors must be nonzero. Source: 10-19 `thm-lay-6-4`, caution at line 322. The review has only T15.
61. **PARTIAL — Orthonormal columns.** $U^{\mathsf T}U=I_n$ iff the columns are orthonormal. Then $(U\vv x)\cdot(U\vv y)=\vv x\cdot\vv y$ and $\|U\vv x\|=\|\vv x\|$. But $UU^{\mathsf T}\neq I_m$ when $m>n$. Orthogonal but not unit columns give $U^{\mathsf T}U=2I$, so $U^{-1}=\tfrac12U^{\mathsf T}$. A square $U$ has orthonormal columns iff it has orthonormal rows. Every real eigenvalue of an orthogonal matrix is $\pm1$. Source: 10-19 `thm-lay-6-6`/`thm-lay-6-7`, cautions at lines 453 and 459, `prop-square-orthogonal`. Final-practice T/F 4, mock 3 T/F (c) and mock 4 T/F (c) ($I-2P$ orthogonal) need this.
62. **PARTIAL — Projecting with a non-orthogonal basis is wrong.** For $\vv u_1=(1,1,0)$, $\vv u_2=(1,0,1)$ and $\vv y=(1,2,3)$, summing the line projections gives $(\tfrac72,\tfrac32,2)$, while the true projection is $\tfrac13(7,2,5)$. Source: 10-19 caution at line 517, `ex-project-nonorth`.
63. **MISSING — The projection matrix.** $P=UU^{\mathsf T}$ satisfies $P^2=P$ and $P^{\mathsf T}=P$, and $P\neq I$ unless $W=\RR^n$. Source: 10-19 line 600. Mock 1 Q6(b) asks for this matrix.
64. **MISSING — Projecting onto a hyperplane.** $\proj_W\vv y=\vv y-\frac{\vv y\cdot\vv n}{\vv n\cdot\vv n}\vv n$. Source: 10-19 shortcuts at line 632.

### 10. Gram–Schmidt, least squares and inner products (10-26)

65. **PARTIAL — Gram–Schmidt details.** $\spn\{\vv v_1..\vv v_k\}=\spn\{\vv x_1..\vv x_k\}$ for each $k$. Caution: subtract projections onto the new $\vv v_j$, not the original $\vv x_j$. A dependent input produces $\vv v_k=\vv 0$, which detects the dependence. You may rescale each $\vv v_k$ to clear fractions. Source: 10-26 `thm-lay-6-11`, caution at line 115, `ex-gs-dependent`, shortcuts at line 207.
66. **MISSING — Least-squares cautions.** There are three different answers: $\hat{\vv x}$, $A\hat{\vv x}$ and $\|\vv b-A\hat{\vv x}\|$. You cannot cancel $A^{\mathsf T}$ in $A^{\mathsf T}A\vv x=A^{\mathsf T}\vv b$. Source: 10-26 cautions at lines 271 and 292.
67. **PARTIAL — Least-squares formulas.** $\hat{\vv x}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\vv b$. With orthogonal columns, $\hat x_j=\frac{\vv b\cdot\vv a_j}{\vv a_j\cdot\vv a_j}$. Source: 10-26 `thm-lay-6-14`, shortcuts at line 441.
68. **MISSING — The general linear model.** Fit, for example, $y=c_0+c_1x+c_2x^2$: the columns of $A$ are the model functions evaluated at the data. Source: 10-26 `ex-ls-parabola`. The review fits lines only.
69. **MISSING — Which formulas are inner products.** Weighted products need positive weights ($2u_1v_1-3u_2v_2$ fails). An evaluation product on $P_n$ needs at least $n+1$ distinct points, because a nonzero polynomial of degree $\le n$ has at most $n$ roots (on $P_2$ at $\{0,1\}$, $t(t-1)$ has norm $0$). Source: 10-26 caution at line 464, `ex-ip-weighted`, `prop-roots`, caution at line 559, `howto-ip-check`.
70. **MISSING — Algebra of an inner product.** $\|\vv u\pm\vv v\|^2=\|\vv u\|^2\pm2\ip{\vv u}{\vv v}+\|\vv v\|^2$, Pythagoras, the parallelogram law $\|\vv u+\vv v\|^2+\|\vv u-\vv v\|^2=2\|\vv u\|^2+2\|\vv v\|^2$, and polarization $\ip{\vv u}{\vv v}=\tfrac14(\|\vv u+\vv v\|^2-\|\vv u-\vv v\|^2)$. Source: 10-26 `prop-ip-algebra`. Final-practice T/F 9 needs the expansion.
71. **PARTIAL — Triangle inequality.** $\|\vv u+\vv v\|\le\|\vv u\|+\|\vv v\|$, with proofs of both it and Cauchy–Schwarz. Source: 10-26 `thm-lay-6-16`/`thm-lay-6-17`. The review states Cauchy–Schwarz only.
72. **PARTIAL — Odd times even is orthogonal on $[-a,a]$ or on symmetric points.** Source: 10-26 shortcuts at line 650. The review uses this in an example but never states it.

### 11. Symmetric matrices and the SVD (11-02)

73. **MISSING — Converse of the Spectral Theorem.** If $A$ is orthogonally diagonalizable, then $A$ is symmetric: $(PDP^{\mathsf T})^{\mathsf T}=PDP^{\mathsf T}$. Source: 11-02 `thm-lay-7-2`. Practice Final Q1(a) asks for exactly this. The review states only the forward direction.
74. **MISSING — How to orthogonally diagonalize.** Normalize the eigenvectors. Use Gram–Schmidt only inside an eigenspace of dimension $\ge2$. For a $2\times2$ symmetric matrix, the second eigenvector is $(-b,a)$. For a $3\times3$ with eigenvalues $\lambda_1$ (simple) and $\lambda_2$ (double), the $\lambda_2$-eigenspace is the plane $\vv v_1^\perp$. $P^{-1}=P^{\mathsf T}$. Source: 11-02 `howto-orth-diag`, shortcuts at line 264.
75. **MISSING — Symmetric-matrix cautions.** An orthogonal matrix need not be orthogonally diagonalizable (a $90^\circ$ rotation). A diagonalizable matrix need not be orthogonally diagonalizable ($\left[\begin{smallmatrix}1&1\\0&2\end{smallmatrix}\right]$). Unnormalized columns give $PDP^{\mathsf T}=2A$. Two vectors in one eigenspace need not be orthogonal. Source: 11-02 cautions at lines 128, 178 and 243.
76. **MISSING — Spectral decomposition.** $A=\sum_j\lambda_j\vv u_j\vv u_j^{\mathsf T}$, where each $\vv u_j\vv u_j^{\mathsf T}$ is the projection onto $\spn\{\vv u_j\}$. Source: 11-02 line 255.
77. **MISSING (minor) — A symmetric matrix with eigenvalue $0$.** Source: 11-02 `ex-sym-zero`.
78. **PARTIAL — The images $A\vv v_i$ (Lay Thm 7.9).** $\{A\vv v_1,\dots,A\vv v_r\}$ is an orthogonal basis of $\Col A$, and $\rank A$ is the number of nonzero $\sigma_i$. Source: 11-02 `thm-lay-7-9`.
79. **MISSING — SVD assembly cautions.** $\Sigma$ is $m\times n$ and keeps its zero rows and columns. Choosing $U$ and $V$ separately from $AA^{\mathsf T}$ and $A^{\mathsf T}A$ can break $A=U\Sigma V^{\mathsf T}$ through sign choices. For a repeated singular value, any orthonormal basis of the eigenspace works, provided each $\vv u_i$ comes from its own $\vv v_i$. Source: 11-02 caution at line 321, `howto-svd` edge cases.
80. **PARTIAL — Zero singular values.** The $0$-eigenvectors of $A^{\mathsf T}A$ are exactly the nonzero vectors of $\Nul A$, so $\vv v_{r+1},\dots,\vv v_n$ form an orthonormal basis of $\Nul A$, and you can solve $A\vv x=\vv 0$ directly. The number of zero $\sigma_i$ is $\dim\Nul A$, not the multiplicity of the eigenvalue $0$ of $A$. Source: 11-02 `prop-zero-sv`, caution at line 425.
81. **PARTIAL — $A^{\mathsf T}A$ and $AA^{\mathsf T}$ share their nonzero eigenvalues.** Proof: $A^{\mathsf T}A\vv v=\lambda\vv v\Rightarrow AA^{\mathsf T}(A\vv v)=\lambda A\vv v$. If you start from $AA^{\mathsf T}$, take $\vv v_i=A^{\mathsf T}\vv u_i/\sigma_i$. So $A$ and $A^{\mathsf T}$ have the same nonzero singular values. Source: 11-02 shortcuts at line 529. Mock 4 T/F (e) tests this.
82. **MISSING — Singular values of special matrices.** The zero matrix has all $\sigma_i=0$. An orthogonal matrix has all $\sigma_i=1$. $\operatorname{diag}(d_i)$ has $\sigma_i=|d_i|$. A rank-one $\vv a\vv b^{\mathsf T}$ has $\sigma_1=\|\vv a\|\|\vv b\|$, $\vv u_1=\vv a/\|\vv a\|$, $\vv v_1=\vv b/\|\vv b\|$. In $\RR^2$, the extra column of $U$ is $(a,b)\mapsto(-b,a)$. Source: 11-02 shortcuts at line 529.
83. **MISSING — Reduced SVD and pseudoinverse.** $A=U_rDV_r^{\mathsf T}$ and $A^+=V_rD^{-1}U_r^{\mathsf T}$. Then $A(A^+\vv b)=U_rU_r^{\mathsf T}\vv b=\proj_{\Col A}\vv b$, so $A^+\vv b$ is a least-squares solution. Source: 11-02 line 494. Mock 3 Q5(c) and mock 1 Q4(c) (the shortest least-squares solution) use it.
84. **MISSING — Condition number and more invertibility conditions.** $\kappa=\sigma_1/\sigma_n$ and $\frac{\|\delta\vv x\|}{\|\vv x\|}\le\kappa\frac{\|\delta\vv b\|}{\|\vv b\|}$. Further conditions equivalent to invertibility: $(\Col A)^\perp=\{\vv 0\}$, $(\Nul A)^\perp=\RR^n$, $\Row A=\RR^n$, and $n$ nonzero singular values. Source: 11-02 lines 495–505.

### 12. Homogeneous second-order equations (11-02)

85. **MISSING — Existence and uniqueness.** For $a\neq0$, the initial value problem $ay''+by'+cy=0$, $y(t_0)=Y_0$, $y'(t_0)=Y_1$ has a unique solution on $\RR$, and $y(t_0)=y'(t_0)=0\Rightarrow y\equiv0$. Caution: conditions at two different points, such as $y(0)=y(\pi)=0$ for $y''+y=0$, allow infinitely many solutions $c\sin t$. Source: 11-02 `thm-nagle-4-1`, `prop-uniqueness`, caution at line 561.
86. **PARTIAL — General solution theorem.** Two independent solutions form a basis of the two-dimensional solution space when $a\neq0$. Source: 11-02 `thm-nagle-4-2`. The review has only T26.
87. **PARTIAL — Why a repeated root gives $te^{rt}$.** $L[te^{rt}]=(2ar+b)e^{rt}+p(r)te^{rt}=0$. Caution: $c_1e^{rt}+c_2e^{rt}$ has only one free constant. Source: 11-02 line 675, caution at line 681. **Reduction of order** ($y_2=v\,y_1$, which gives $v''=0$) is asked in final-practice P9, but no weekly handout teaches it, so it is also **MISSING**.
88. **PARTIAL — Euler's formula.** $e^{i\theta}=\cos\theta+i\sin\theta$, from the Maclaurin series. The real and imaginary parts of a complex solution are real solutions (Nagle Lemma 2). Complex constants $d_1,d_2$ correspond to real $c_1,c_2$. Source: 11-02 line 709, `lemma-nagle-4-2`, line 766.
89. **MISSING — Reading $\alpha$ and $\beta$ from the coefficients.** $\alpha=-\frac{b}{2a}$ and $\beta=\frac{\sqrt{4ac-b^2}}{2a}$; both have $2a$ in the denominator (for $9y''+6y'+10y=0$, $\alpha=-\tfrac13$, $\beta=1$). Source: 11-02 caution at line 747, shortcuts at line 899.
90. **MISSING — Initial-condition shortcuts.** Distinct roots: $c_1+c_2=y(0)$ and $r_1c_1+r_2c_2=y'(0)$. Repeated root: $c_1=y(0)$ and $c_2=y'(0)-ry(0)$. Complex roots: $c_1=y(0)$ and $c_2=(y'(0)-\alpha y(0))/\beta$. Conditions at $t_0\neq0$: write the solution with $e^{r(t-t_0)}$. Source: 11-02 shortcuts at lines 693 and 899, `ex-shifted-ic`. Final-practice P5(b) uses the shift.
91. **MISSING — Amplitude–phase form.** $c_1\cos\beta t+c_2\sin\beta t=R\cos(\beta t-\varphi)$ with $R=\sqrt{c_1^2+c_2^2}$, so $|y|\le Re^{\alpha t}$; zeros are $\pi/\beta$ apart. Source: 11-02 shortcuts at line 899, caution at line 768. Mock 3 Q6(c) asks for an amplitude.
92. **MISSING — Mass–spring model and damping.** $my''+by'+ky=0$; overdamped, critically damped or underdamped according to $b^2$ versus $4mk$. Source: 11-02 `fact-W8`, shortcuts at line 899.
93. **PARTIAL — Other orders and root types.** First order: $ay'+by=0\Rightarrow y=ce^{-bt/a}$. Irrational roots. Third-order equations with complex roots. Source: 11-02 shortcuts at line 693, `ex-irrational-roots`, `ex-third-order`.

### 13. Undetermined coefficients and superposition (11-09)

94. **MISSING — Key product formula.** $L[q\,e^{rt}]=\bigl(a q''+p'(r)q'+p(r)q\bigr)e^{rt}$. For any order, $L[qe^{rt}]=\sum_k\frac{p^{(k)}(r)}{k!}q^{(k)}e^{rt}$, and $r$ has multiplicity $s$ iff $p(r)=\dots=p^{(s-1)}(r)=0\neq p^{(s)}(r)$. Source: 11-09 `prop-key-formula`, `prop-uc-any-order`.
95. **MISSING — Closed-form particular solutions.** If $p(r)\neq0$: $y_p=\frac{C}{p(r)}e^{rt}$. Simple root: $y_p=\frac{C}{p'(r)}te^{rt}$. Double root: $y_p=\frac{C}{2a}t^2e^{rt}$. Trig forcing: take $\operatorname{Re}$ or $\operatorname{Im}$ of $\frac{C}{p(i\beta)}e^{i\beta t}$; in the resonant case, of $\frac{C}{p'(i\beta)}te^{i\beta t}$. Source: 11-09 shortcuts at line 345.
96. **PARTIAL — Trial-form cautions.** A polynomial guess includes every lower power ($At$ fails for $3t$). A sine forcing needs both $\cos$ and $\sin$. Do not multiply by $t$ when $p(r)\neq0$. Source: 11-09 cautions at lines 73, 81 and 93. The review's table implies these but never says them.
97. **MISSING — Different degrees on cosine and sine.** For $P_m e^{\alpha t}\cos\beta t+Q_n e^{\alpha t}\sin\beta t$, both trial polynomials take degree $k=\max(m,n)$. Source: 11-09 `name-undetermined-revisited`, `ex-full-form`. Final-practice P11(c) and P6(c) need it. The review's table shows a single $P_m$.
98. **PARTIAL — Rewriting before you guess.** $\cos^3t=\tfrac34\cos t+\tfrac14\cos3t$; $\cosh$ and $\sinh$ become exponentials; one form covers all terms with the same exponent ($8te^t+2e^t$). Source: 11-09 shortcuts at lines 345 and 589. The review has only $\sin^2$.
99. **MISSING — Superposition needs one operator.** Solutions of $y''+y=1$ and $y''+2y=1$ do not add to a solution of $y''+y=2$. Source: 11-09 caution at line 373.
100. **MISSING — Apply the initial conditions to $y_h+y_p$, not to $y_h$ alone.** Source: 11-09 caution at line 449, `howto-ivp`.
101. **MISSING — Resonance, transient and steady state.** When the forcing frequency equals the natural frequency, the amplitude grows linearly: $y''+y=\cos t$ gives $\tfrac t2\sin t$. The transient $y_h\to0$ and the steady state $y_p$ persists. Source: 11-09 line 268, `ex-ivp-spring`. Mock 3 Q6(c) uses this. The review's worked example is titled "resonance" but never says what resonance is.
102. **MISSING — Piecewise forcing.** On the second interval, start from $y$ and $y'$ at the junction. Source: 11-09 `ex-piecewise`, caution at line 505.
103. **PARTIAL — Where the method stops working.** It needs constant coefficients and forcing whose derivatives span a finite family; $\tan t$, $\sec t$ and $1/t$ need variation of parameters. Source: 11-09 line 342. The review has only T27.
104. **PARTIAL — First-order and higher-order equations.** Source: 11-09 `ex-uc-first-order`, `ex-third-order`.

### 14. Systems: normal form, Wronskian, representation (11-16)

105. **MISSING — Existence and uniqueness for systems.** If $A(t)$ and $\vv f(t)$ are continuous on $I$, then $\vv x'=A(t)\vv x+\vv f(t)$, $\vv x(t_0)=\vv x_0$ has a unique solution on all of $I$. Source: 11-16 `thm-nagle-9-2`.
106. **MISSING — Normal-form cautions and procedure.** A term with no unknown goes into $\vv f$. Divide by the leading coefficient first. The column order follows the state order. A first-order unknown gets one initial value. If the coefficient matrix of the highest derivatives is singular, the system has fewer state variables. A vanishing leading coefficient restricts the interval. Mixed-order systems. The state dimension is the sum of the highest orders. Source: 11-16 cautions at lines 132, 310, 331, 349 and 365, `ex-nf-mixed`, `ex-nf-vanishing`, `howto-normal-form`, shortcuts at line 377. Final-practice P13 needs the division step.
107. **PARTIAL — Companion matrix.** $\left[\begin{smallmatrix}0&1\\-c&-b\end{smallmatrix}\right]$ has characteristic polynomial $r^2+br+c$, the auxiliary polynomial; the $n\times n$ companion form; reading a scalar equation back off a companion system. Source: 11-16 `prop-companion`, shortcuts at line 377. Final-practice P19 tests this.
108. **PARTIAL — Independence of vector functions.** If $W(t_0)\neq0$ at one point, the functions are independent (for any functions). Being dependent at each $t$ is not the same as being dependent on the interval: $(t,t)$ and $(|t|,|t|)$. A Wronskian exists only for $n$ functions in $\RR^n$; two functions in $\RR^3$ must be tested directly. Source: 11-16 `name-wronskian-test`, caution at line 466, `ex-two-in-r3`, `howto-independence`.
109. **MISSING — Recovering $A$ from solutions.** If $X$ is invertible and $X'=AX$ with $A$ constant, then $A=X'(t)X(t)^{-1}$. This also tests whether given functions can solve any constant system. No weekly handout teaches it. Source: final-practice P15(b).
110. **MISSING — Nonhomogeneous systems.** $\vv x=\vv x_p+X(t)\vv c$; for an IVP, $X(t_0)\vv c=\vv x_0-\vv x_p(t_0)$. Caution: the sum of two solutions solves the system with $2\vv f$. Source: 11-16 `thm-nagle-9-4`, cautions at lines 520 and 539, `ex-nonhom-ivp`, `howto-fundamental-ivp`.
111. **PARTIAL — Wronskian shortcuts.** $\det[e^{r_1t}\vv u_1\cdots e^{r_nt}\vv u_n]=e^{(r_1+\dots+r_n)t}\det[\vv u_1\cdots\vv u_n]$, and $W(t)=W(0)e^{(\tr A)t}$ for constant $A$. Source: 11-16 shortcuts at line 594.
112. **PARTIAL — The solution space of $\vv x'=A\vv x$ is $n$-dimensional whether or not $A$ is diagonalizable.** Source: 11-16 `thm-nagle-9-3`. Final-practice T/F 11 tests it.

### 15. Eigenvalue method and phase portraits (11-16, 11-23)

113. **PARTIAL — Real-eigenvalue portraits in words.** In a saddle, trajectories approach the $\vv u_1$-line as $t\to\infty$ and the $\vv u_2$-line as $t\to-\infty$. In a node, trajectories enter or leave $\vv 0$ tangent to the slower eigendirection. Source: 11-16 lines 699–703. The review has only the figure.
114. **MISSING — Eigenvalue $0$ and $A=rI$.** An eigenvalue $0$ gives constant solutions $c\vv u$, a whole line of equilibria. $A=rI$ gives $\vv x=e^{rt}\vv x(0)$. Source: 11-16 `ex-zero-eig`, caution at line 919, `howto-eigenvalue-method` edge cases.
115. **PARTIAL — Long-run behaviour.** The largest real eigenvalue with $c_i\neq0$ dominates. If every $r_i<0$, then $\vv x\to\vv 0$. $\vv x(0)$ is matched by the whole combination and need not be an eigenvector. Source: 11-16 shortcuts at line 925, caution at line 907.
116. **MISSING — Proof that eigenvectors for distinct eigenvalues are independent.** Apply $A-r_{p+1}I$ to the first dependence relation. Source: 11-16 proof of `thm-nagle-9-6`. The review states the result in §2.3 and §6.2 without proof.
117. **MISSING — Complex systems: use the matching eigenvalue.** $\vv a,\vv b$ must come from the eigenvector of the same $\alpha+i\beta$ that supplies $\beta$; using $\bar{\vv z}$ with $+\beta$ gives functions that are not solutions. $X(0)=[\vv a\ \vv b]$ makes an IVP immediate. Source: 11-23 caution at line 100, shortcuts at line 264.
118. **PARTIAL — $n\times n$ systems with both real and complex eigenvalues.** The independence argument and the $3\times3$ example. Source: 11-23 line 168, `ex-complex-3x3`.
119. **MISSING — Coupled mass–spring systems.** $\vv x''=B\vv x$; the $4\times4$ first-order matrix has eigenvalues $\pm i\sqrt{-\mu_j}$, where $\mu_j$ are the eigenvalues of $B$; the normal frequencies are $f_j=\beta_j/2\pi$. Source: 11-23 line 200, `ex-normal-frequencies`.
120. **PARTIAL — Details of the complex portraits.** $\alpha=\tfrac12\tr A$ and $\beta=\tfrac12\sqrt{4\det A-(\tr A)^2}$. A center has closed ellipses of period $2\pi/\beta$ and is stable but not asymptotically stable. A negative trace gives a spiral only if $(\tr A)^2<4\det A$ (for example $\operatorname{diag}(-1,-2)$ does not spiral). Rotation direction: $a_{21}>0$ means counterclockwise. Source: 11-23 lines 277–300, caution at line 294, shortcuts at line 440. Mock 2 T/F (e) and mock 4 T/F (h) test the center.
121. **PARTIAL — The full trace–determinant classification.** $\Delta<0$: saddle. $\Delta>0$ and $\tau^2>4\Delta$: node. $\tau^2=4\Delta$: star (proper) or degenerate node. $\tau^2<4\Delta$: spiral, or a center when $\tau=0$. The review gives only the stability test and the discriminant. Source: 11-16 together with 11-23.
122. **MISSING (minor) — Modelling.** Brine tanks become $\vv x'=A\vv x$. Source: 11-16 figure (a) at line 104.

### 16. Fourier series (11-30, Nagle 10.3)

123. **PARTIAL — $S_N$ is the best mean-square approximation.** $S_N=\proj_{W_N}f$ is the closest trigonometric polynomial of degree $\le N$, and $\|f-S_N\|$ does not increase with $N$. Source: 11-30 lines 286–336, `fig-proj`. The review says only "project $f$ onto this orthogonal system".
124. **PARTIAL — Hypothesis of Parseval's identity.** The week states $\|f-S_N\|\to0$, and hence Parseval, for every piecewise continuous $f$ (`thm-parseval`). The review (`prop-parseval`) assumes "whenever $S_N\to f$ in mean square (in particular when $f$ is continuous …)", which is narrower than what was taught.
125. **PARTIAL — Termwise differentiation and integration formulas.** $f'(x)\sim\sum_n\frac{n\pi}{T}\bigl(-a_n\sin\frac{n\pi x}{T}+b_n\cos\frac{n\pi x}{T}\bigr)$ and $\int_{-T}^x f=\frac{a_0}{2}(x+T)+\sum_n\int_{-T}^x(a_n\cos+b_n\sin)$. Source: 11-30 `thm-nagle-10-4`/`thm-nagle-10-5`. The review gives the conditions but not the formulas.
126. **PARTIAL — Fourier shortcuts.** Any interval of length $2T$ may be used. A finite trigonometric sum is its own Fourier series (rewrite $\sin^2$ and $\cos^2$ first). $\cos\frac{n\pi}{2}$ cycles $0,-1,0,1$ and $\sin\frac{n\pi}{2}$ cycles $1,0,-1,0$. Integrals: $\int u\cos u\,du=\cos u+u\sin u$ and $\int u\sin u\,du=\sin u-u\cos u$. The product-to-sum identities. Source: 11-30 shortcuts at line 616, `W3`.
127. **PARTIAL — Basic definitions.** Piecewise continuous means finitely many jumps with finite one-sided limits. Even times even and odd times odd are even; even times odd is odd. Periodic extension. Source: 11-30 Prerequisites, `W2`. The review defines "piecewise continuous" only inside a theorem and omits the product rules. Mock 2 T/F (f) uses half-wave symmetry $f(x+\pi)=-f(x)$; mock 2 Q9(d) and mock 3 Q9(d) build series of $f(-x)$ and $f(x-\pi)$ without integrating.

---

## B. Exam questions and how well the review covers them

### Official practice final (`finals/practice-final/exam.tex`)

| Q | Topic | Skill | Fully covered? |
|---|---|---|---|
| 1(a) | Orthogonal diagonalization | $PDP^{\mathsf T}$ is symmetric (transpose of a product; converse of the Spectral Theorem) | partial (items 18, 73) |
| 1(b) | Eigenvalues of $A^{\mathsf T}$ | $\det(A^{\mathsf T}-\lambda I)=\det(A-\lambda I)$, nonreal eigenvalues included | partial ($\det A^{\mathsf T}=\det A$ is stated; the consequence is not) |
| 1(c) | Row equivalence | Counterexample to "differ in one entry ⇒ not row equivalent" | yes (T1) |
| 1(d) | Best approximation | Closest point to $2\vv v$ is $2\vv w$ | yes (T16) |
| 1(e) | Wronskian | $W\equiv0$ need not mean dependence for arbitrary vector functions | yes (T22, scalar $t^2$, $t\lvert t\rvert$) |
| 1(f) | Systems, real eigenvalue | A real $3\times3$ matrix has a real eigenvalue (odd degree), so $e^{rt}\vv v$ exists | partial (item 54; T24 covers only the $2\times2$ case) |
| 2 | Null space, rank | Parametric vector form, rank and nullity of a $3\times6$ matrix | yes |
| 3 | Diagonalizing $T$ | Standard matrix from a formula, then eigenbasis $\mathcal B$ with $[T]_{\mathcal B}$ diagonal (repeated eigenvalue) | partial (item 15) |
| 4 | Projection | Closest point in $\Col A$ via the normal equations (non-orthogonal columns) | yes |
| 5 | Change of basis | $M=P_{\mathcal B}^{-1}P_{\mathcal C}$ | yes |
| 6 | SVD | $3\times2$ SVD, completing $U$ from $\Nul A^{\mathsf T}$ | yes |
| 7 | Undetermined coefficients | Root $r=0$ ($s=1$) for polynomial forcing; superposition and scaling | yes |
| 8 | Complex system | $2\times2$ IVP with eigenvalues $4\pm i$ | yes |
| 9 | Fourier | Series of the $0$/$1$ step | yes |

### Additional practice true/false (`final-review/solutions.tex`, items 1–17)

| # | Topic | Skill | Fully covered? |
|---|---|---|---|
| 1 | SVD | Singular values are not $\sqrt{\text{eigenvalues of }A}$ | yes |
| 2 | SVD | Rows of $\Sigma$ beyond $n$ are zero when $m>n$ | yes |
| 3 | SVD | $U,V$ are not unique | yes (T20) |
| 4 | Orthogonal matrices | Real eigenvalues are $\pm1$ | **no** (item 61) |
| 5 | Symmetric / PSD | $\vv x^{\mathsf T}A\vv x\ge0\Rightarrow\lambda\ge0$ | yes |
| 6 | Second order | $e^t\sin t$ determines $(b,c)$ | yes |
| 7 | Linearity | $L(2y_1-y_2)=2f-g$ | yes |
| 8 | Undetermined coefficients | Resonant $\cos3t$ needs the factor $t$ | yes |
| 9 | Inner product | $\ip{2\vv u+\vv v}{\vv u+2\vv v}>0$ when $\vv u\perp\vv v$ | yes (bilinearity; the expansion identity of item 70 is not stated) |
| 10 | Undetermined coefficients | $\sin^2t$ forcing | yes |
| 11 | Systems | $n$ independent solutions without diagonalizability | partial (item 112) |
| 12 | Symmetric matrices | $A(W)\subseteq W\Rightarrow A(W^\perp)\subseteq W^\perp$ | partial (T21 covers only general $A$; the symmetric case and the $W^\perp$ definition are missing) |
| 13 | Superposition | Fails for nonhomogeneous equations | yes |
| 14 | Spectral Theorem | Symmetric implies similar to a real diagonal matrix | yes |
| 15 | Spectral Theorem | Eigenvectors for $3\neq4$ are orthogonal | yes |
| 16 | Spectral Theorem | Geometric multiplicity = algebraic multiplicity | yes |
| 17 | Second order | Solution space is not 2-dimensional when $a=0$ | yes (T26) |

### Additional practice problems (`final-review/solutions.tex`, P1–P23)

| # | Topic | Skill | Fully covered? |
|---|---|---|---|
| P1 | Symmetric matrix | Check an eigenvector; eigenspace dimension | yes |
| P2 | Gram–Schmidt in $C[0,1]$ | Orthogonal basis of $P_2$; projection onto $\spn\{1+x\}$ | yes |
| P3 | Evaluation inner product | $\ip{q}{p}$ and a projection | yes |
| P4 | SVD | Read $\Col A$ from $U$ | yes |
| P5 | Second order | $y''-4y=0$; IVP at $t_0=-1$; $t\sin2t$ forcing | partial (item 90: shifted initial conditions) |
| P6 | Repeated root, undetermined coefficients | IVP with a parameter, limit as $t\to\infty$, multi-block trial form | yes |
| P7 | Resonance | $y''+\tfrac14y=\cos(t/2)$ | yes |
| P8 | Complex roots | Non-resonant trig forcing | yes |
| P9 | Reduction of order | $y_2=vy_1$ for a double root | **no** (item 87) |
| P10 | Undetermined coefficients | Simple root with $te^t$ forcing | yes |
| P11 | Trial forms | Includes $\max(m,n)$ degree and complex-root resonance | partial (item 97) |
| P12 | Double root | $12t^2e^t$ | yes (the shortcut of item 94 is absent) |
| P13 | Normal form | Divide by the leading coefficient; third order; coupled | partial (item 106) |
| P14 | Wronskian | Zero Wronskian, independent, cannot solve $\vv x'=A\vv x$ | yes |
| P15 | Wronskian / realizing $A$ | Independence; find constant $A$ with $X'=AX$ | partial (item 109) |
| P16 | Saddle | Choose $m$ so the solution tends to $\vv 0$ | yes |
| P17 | Center | Complex IVP | yes |
| P18 | $3\times3$ distinct eigenvalues | General solution | yes |
| P19 | Companion matrix | System ↔ scalar ODE | partial (item 107) |
| P20 | $3\times3$ Wronskian | Independence; cannot solve a continuous-$A(t)$ system (Abel) | yes |
| P21 | Spiral source | General real solution | yes |
| P22 | Fourier | 6-periodic step | yes |
| P23 | Fourier | Triangle wave, value at $9\pi/4$, $\sum(2k+1)^{-2}$ | yes |

---

## C. Topics in the mock finals that the review lacks

The mocks are not real exams; these topics are listed so the review can be checked against them.

- Consistency equation that describes $\Col A$ (mock 1 Q2(c), mock 2 Q2(c)): item 5.
- Shortest least-squares solution and the pseudoinverse (mock 1 Q4(c), mock 3 Q5(c)): item 83.
- Projection matrix onto $\Col A$ (mock 1 Q6(b)): item 63.
- $A^m$ through rotation–scaling (mock 2 Q3(c)): item 57.
- Square root $B^2=A$ through diagonalization (mock 3 Q3(c)): follows from item 48 ($A^k=PD^kP^{-1}$, applied with $D^{1/2}$); not in the review.
- $|\det A|=\sigma_1\cdots\sigma_n$ (mock 2 T/F (c)); $\rank(A^{\mathsf T}A)=\rank A$ and $\Col(A^{\mathsf T}A)=\Col A^{\mathsf T}$ (mock 3 T/F (e), mock 4 T/F (f)). Neither the weekly handouts nor the review has these.
- $I-2P$ is orthogonal (mock 4 T/F (c)): items 61 and 63.
- $AB=0\Rightarrow\rank A+\rank B\le n$; $\Col A=\Nul A\Rightarrow n$ even (mock 4 Q2(c), mock 1 T/F (a)): rank-theorem applications that the review does not show.
- Transient, steady state and amplitude (mock 3 Q6(c)): items 91 and 101.
- Center or periodic behaviour of $2\times2$ systems (mock 2 T/F (e), mock 4 T/F (h)): item 120.
- Changing $f$ at a single point leaves the coefficients unchanged (T34 has this); symmetry tricks with $f(x+\pi)=-f(x)$, $f(-x)$ and $f(x-\pi)$: item 127.

---

## D. Other defects found in the review

- $W^\perp$ is used throughout but never defined (item 58). "Linear map" is used in §2.1 without a definition (item 14).
- The Parseval hypothesis is narrower than what the week taught (item 124).
- The SVD how-to, step 1, has a missing period: "Compute the $n\times n$ symmetric matrix $A^{\mathsf T}A$ If $m<n$ …" (handout.tex line 463).
- The review neither states nor links the official practice final or the additional practice set. Their keys exist only in `solutions.tex`, which the handout no longer references.

## Counts

- Missing items (status **MISSING**): 73 numbered items, plus reduction of order, which item 87 marks missing inside a PARTIAL item (74 in all).
- Partially covered items (status **PARTIAL**): 54.
- Exam questions not fully covered: 13 of 54 in total.
  - Official practice final: 4 of 14 parts (Q1(a), Q1(b), Q1(f), Q3).
  - Additional true/false: 3 of 17 (4 no; 11 and 12 partial).
  - Additional problems: 6 of 23 (P9 no; P5, P11, P13, P15 and P19 partial).
