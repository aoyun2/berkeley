# Math 110 final review: completeness audit

Review audited: `semesters/2026-fall/math110/finals/final-review/handout.tex` (Sections 1-6, Worked problems, D1-D20, Hints, R1-R15 prompts) and `drills-solutions.tex`.
Coverage sources: the 14 weekly `handouts/*/handout.tex` (statements, method boxes, cautions, shortcuts; Exercises sections not itemized), `course-profile.md`, and the official materials (`finals/practice-final` = Dec 2 practice final Q1-Q6; `finals/review-questions` = instructor review sheet R1-R15 and standard proofs B1-B4, per their audit.md). Mock finals 1-4 are invented and were used only to note topics.

Paths below are relative to `semesters/2026-fall/math110/`; `W5` etc. abbreviates the weekly handout (W1 = `handouts/2026-08-31-sets-fields-subspaces/handout.tex`, W2 = `2026-09-07-bases-dimension`, W3 = `2026-09-14-linear-maps-matrices`, W4 = `2026-09-21-isomorphisms-products-quotients`, W5 = `2026-09-28-quotients-duality`, W6 = `2026-10-05-eigenvalues-pagerank`, W7 = `2026-10-12-diagonalization-minimal-polynomial`, W8 = `2026-10-19-generalized-eigenvectors-jordan`, W9 = `2026-10-26-trace-inner-products`, W10 = `2026-11-02-orthogonality-projections`, W11 = `2026-11-09-adjoints-spectral-theorem`, W12 = `2026-11-16-positive-isometries-svd`, W13 = `2026-11-23-complexification-real-normal`, W14 = `2026-11-30-determinant`). `#anchor` is the `\target`/`\label` in that file; a bare line number is used where the item has no anchor.

Status: **M** = missing from the review; **P** = present only partly (named, cited without statement, stated without the course's proof, or without the method/trap). "Official" marks items an official question needs.

Overall picture: the review is strong on B1-B4 (fully proved), the minimal-polynomial diagonalizability test, Jordan block counting, Gram-Schmidt/projection/Riesz, the two spectral theorems, Schur, simultaneous diagonalization, SVD existence and polar decomposition. It is thin or silent on weeks 1-5 beyond definitions (bases, dimension of sums, change of basis, first isomorphism theorem, dual bases), on most of the week-7 minimal-polynomial toolkit, on adjoint subspace theory (Prop. 94), least squares/pseudoinverse, isometries, and on the whole computational side of determinants (Leibniz, row operations, cofactors, $\chi_T(z)=\det(zI-T)$, which the course profile makes the canonical definition).

---

## A. Fields, vector spaces, subspaces, direct sums (W1)

A1. **P** Field axioms and the fields $\QQ,\RR,\CC,\FF_2$ ($\ZZ$ is not a field). W1#def-3, #ex-F2, #fact-F2, #prop-3. Review only links the word "field" and fixes $\FF=\RR$ or $\CC$. Official: R6 asks for eigenvalues over $\QQ$ (needs $\sqrt3\notin\QQ$, i.e. a field where $z^2-3$ has no root); nothing in the review treats a field other than $\RR,\CC$.

A2. **M** Prop. 4: $0v=0$, $\lambda0=0$, $(-1)v=-v$, $\lambda v=0\Rightarrow\lambda=0$ or $v=0$. W1#prop-4.

A3. **P** Subspace test: $0\in U$ and $\lambda v+w\in U$ for all $v,w\in U$, $\lambda\in\FF$; how to disprove (give $0\notin U$, or a sum/scalar multiple outside); "subspace depends on the field" caution ($\RR^2\subseteq\CC^2$ is not a $\CC$-subspace); quick rejections (nonzero constant term, inequality; first quadrant closed under sums not scalars). W1#def-5, methodbox l.660, caution l.675, shortcuts l.938. Review: one-sentence definition; worked problem 1 does $W$, $W'$ only.

A4. **M** Props. 5-6: intersections of subspaces are subspaces; $U_1+\dots+U_m$ is a subspace and is the smallest one containing every $U_k$. W1#prop-5, #prop-6.

A5. **M** $U\cup W$ is a subspace iff $U\subseteq W$ or $W\subseteq U$ (union of the axes fails closure under addition). W1 caution l.786, example l.687. Official: R1(c).

A6. **M** Prop. 7, characterizations of a direct sum: (i) $U_k\cap(U_1+\dots+U_{k-1})=\{0\}$ for all $k$; (ii) unique decomposition; (iii) $0=u_1+\dots+u_m\Rightarrow$ all $u_k=0$; for two subspaces, direct iff $U\cap W=\{0\}$; method "two subspaces vs three or more". W1#prop-7, #def-6, methodbox l.861. Review defines direct sum by uniqueness only; D1(b) asks for the pairwise-intersection trap with no stated criterion.

A7. **M** Distributive law fails for sums: $U_1\cap(U_2+U_3)\ne(U_1\cap U_2)+(U_1\cap U_3)$ (lines through $(1,1)$, $e_1$, $e_2$). W1 example l.815.

## B. Bases and dimension (W2)

B1. **M** Basis $\iff$ every $v$ has a unique representation $v=\sum\lambda_jv_j$ (coordinates). W2#name-basis-unique-representation-ladr-2-28.

B2. **M** Prop. 8, Linear Dependence Lemma: a dependent list has $v_j\in\spn(v_1,\dots,v_{j-1})$, and removing $v_j$ keeps the span. W2#prop-8.

B3. **M** Prop. 9 (spanning list reduces to a basis, left-to-right method) and Prop. 10 (independent length $\le$ spanning length), Prop. 12 (all bases have equal length). W2#prop-9, #prop-10, #prop-12, methodbox l.283.

B4. **P** Prop. 11, extending an independent list to a basis (vectors can be taken from any spanning list), with the method "append a spanning list and reduce". W2#prop-11, methodbox l.356. Review cites "the basis extension theorem" inside the B1 proof without stating it.

B5. **M** Prop. 13 right-length shortcut: $\dim V$ independent vectors, or $\dim V$ spanning vectors, form a basis. Prop. 14: $\dim U\le\dim V$, with equality iff $U=V$. W2#prop-13, #prop-14.

B6. **M** Every subspace has a complement $V=U\oplus W$, and how to find one (extend a basis of $U$). W2#name-every-subspace-has-a-complement. Official: R2(c).

B7. **M** Props. 15-16: $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$, with the basis construction (basis of $U\cap W$ extended in $U$ and in $W$); caution that inclusion-exclusion fails for three subspaces; method for bases of $U+W$ and $U\cap W$ from spanning lists (Ex. 19). W2#prop-15, caution l.596, methodbox l.686, #ex-19. Official: R2(a),(b). (D4(b) uses the formula silently.)

B8. **M** Prop. 17: two-out-of-three complement criterion ($\dim U+\dim W=\dim V$, $U\cap W=\{0\}$, $U+W=V$: any two give $V=U\oplus W$); a sum is direct iff $\dim(U_1+\dots+U_m)=\sum\dim U_k$; method to split $v=u+w$. W2#name-complement-criterion, #prop-17, methodbox l.788. Official: R2(b),(c).

B9. **M** Polynomial facts: a polynomial that is the zero function has zero coefficients (G1); polynomials of distinct degrees are independent (G2); $1,(x-a),\dots,(x-a)^n$ is a basis and Taylor $c_j=p^{(j)}(a)/j!$ (G3, Ex. 18); method for a basis of a subspace given by conditions (e.g. $\{p\in\PP_3:p(2)=0\}=\spn(x-2,(x-2)^2,(x-2)^3)$; $p(1)=p(-1)\iff b=0$). W2#fact-G1, #fact-G2, #fact-G3, #ex-18, #how-basis-conditions.

B10. **M** Infinite-dimensional spaces: Def. 9; $\PP(\FF)$ is infinite-dimensional; $e_1,e_2,\dots$ do not span $\FF^\infty$; method (independent lists of every length). W2#def-9, methodbox l.379.

B11. **P** Dimension depends on the field: $\dim_\RR\CC^n=2n$ with basis $(1,0),(i,0),(0,1),(0,i)$. W2 example l.458. Review: worked problem 1 shows it for one line $W$ only.

B12. **M** Independence traps: termwise sums of independent lists need not be independent; three vectors pairwise non-proportional can be dependent; the same list can be independent over $\RR$ and dependent over $\FF_2$. W2 cautions l.126, l.218, example l.230.

## C. Linear maps, null space, range, matrices (W3)

C1. **M** Prop. 21 linear map lemma: for a basis $v_1,\dots,v_n$ and any $w_1,\dots,w_n$ there is a unique linear $T$ with $Tv_j=w_j$; values prescribed on a dependent list can be impossible ($T(1,0)=T(0,1)=1$, $T(1,1)=3$). Prop. 20: a linear map on $U_1\oplus\dots\oplus U_m$ is defined piece by piece. W3#prop-21, #prop-20, example l.258.

C2. **M** Props. 18-19: $\LL(V,W)$ is a vector space; composition is associative and distributive, not commutative ($NP=N$, $PN=0$; $\hat P\hat X-\hat X\hat P=I$ on smooth functions). W3#prop-18, #prop-19, example l.184, caution l.670.

C3. **P** Props. 22-25: $\nul T,\range T$ are subspaces; injective $\iff\nul T=\{0\}$ (stated in passing); $\dim V>\dim W\Rightarrow T$ not injective (more unknowns than equations gives nonzero solutions); $\dim V<\dim W\Rightarrow T$ not surjective. W3#prop-22, #prop-25. Review only says $T$ is not invertible when $\dim V\ne\dim W$.

C4. **M** Methods: find bases of $\nul T$ and $\range T$ (solve $Tv=0$; images of a basis, reduced); decide whether a map with prescribed null space/range exists; dimension of a subspace cut out by $k$ conditions $=\dim V-k$ when $S\colon V\to\FF^k$ is surjective (e.g. $\{p\in\PP_3:p(0)=p(1)\}$ has dimension 3). W3 methodboxes l.355, l.443, l.459. Official: R3(b).

C5. **M** $\nul T$ and $\range T$ need not be complementary: $N(x,y)=(y,0)$ has $\nul N=\range N$; if $\nul T=\range T$ then $\dim V$ is even. W3 example l.400, shortcuts l.837. Official: practice final Q3(a) asks exactly whether $\RR^4=\nul T\oplus\range T$.

C6. **P** Matrix of a map with non-standard bases: column $j$ is the $C$-coordinate column of $Tv_j$ (solve for coordinates when $C$ is not standard); $\MM(Tv)=\MM(T)\MM(v)$; $\MM(ST)=\MM(S)\MM(T)$; four views of matrix multiplication; reordering bases permutes rows/columns. W3#def-16-#def-20, #name-matrix-times-coordinates, #prop-27, methodboxes l.540, l.590. Review: one-sentence definition. Official: R3(a),(c).

C7. **M** Prop. 26: $T\mapsto\MM(T)$ is an isomorphism, $\dim\LL(V,W)=(\dim V)(\dim W)$. W3#prop-26. (Used to count the commutant in practice final Q6(c).)

C8. **P** Column-row factorization $A=CR$ and column rank = row rank; range = column span, $\rank T=\rank\MM(T)$. W3#name-column-rank-equals-row-rank, shortcuts l.837. Review only mentions "a matrix and its transpose have the same rank" as a consequence of B2.

C9. **M** Solution set of $Ax=b$ is $p+\nul A$; elimination over any field; solution count $q^{\,n-\rank A}$ over $\FF_q$; inconsistent systems. W3#name-solution-set-of-a-linear-system, methodbox l.785.

C10. **M** A stochastic matrix sends probability vectors to probability vectors. W3#name-stochastic-preserves-probability. Official: R15(a).

## D. Invertibility, change of basis, products, affine subsets (W4)

D1. **M** Prop. 28: the inverse is unique; $S_1T=I_V$ and $TS_2=I_W$ force $S_1=S_2$. W4#prop-28.

D2. **P** Prop. 29-31: invertible $\iff$ injective and surjective; $V\cong W\iff\dim V=\dim W$ (Prop. 30, missing); equal-dimension one-condition test (present as the invertibility list). W4#prop-29, #prop-30, #prop-31.

D3. **M** Props. 32-33: $(ST)^{-1}=T^{-1}S^{-1}$; $ST$ invertible $\Rightarrow S$ surjective, $T$ injective (and all invertible in finite dimension); in finite dimension $ST=I\iff TS=I$; one-sided inverses on $\PP(\RR)$ ($DJ=I\ne JD$). W4#prop-32, #prop-33, #ex-37. (Review caution mentions one-sided inverses for $\dim V\ne\dim W$ only.)

D4. **M** $2\times2$ inverse over any field, $A^{-1}=\frac1{ad-bc}\begin{psmallmatrix}d&-b\\-c&a\end{psmallmatrix}$, including over $\FF_p$ and $\CC$. W4#name-2x2-inverse-formula, methodbox l.266.

D5. **M** Change of basis: with $A=\MM(I,B',B)$ (new vectors in old coordinates), $\MM(v,B)=A\MM(v,B')$ and $\MM(T,B')=A^{-1}\MM(T,B)A$; $\MM(T^{-1})=\MM(T)^{-1}$; trap (putting old vectors in new coordinates gives $A^{-1}$); similar matrices. W4#name-change-of-basis-formula, methodbox l.343, example l.352.

D6. **M** Choosing bases so that $\MM(T)=\begin{psmallmatrix}I_r&0\\0&0\end{psmallmatrix}$ (basis of $\nul T$ extended; images extended). W4 methodbox l.360.

D7. **M** Products Props. 34-37: $V_1\times\dots\times V_m$ is a vector space of dimension $\sum\dim V_i$; $\Gamma(u_1,\dots,u_m)=\sum u_k$ is surjective onto $U_1+\dots+U_m$, injective iff direct, so $\dim\sum U_k\le\sum\dim U_k$ with equality iff direct. W4#prop-34-#prop-37.

D8. **P** Affine subsets: Prop. 38 (an affine subset is parallel to one subspace), Prop. 39 ($v+U=w+U\iff v-w\in U\iff$ the cosets meet); $v+U$ is a subspace iff $v\in U$; caution that $v+U$ with $v\ne0$ can be the zero of $V/U$; examples (line $x+y=1$; antiderivatives as a coset). W4#prop-38, #prop-39, cautions l.478, l.495. Review: definition only. Official: R4, practice final Q2.

D9. **M** Well-definedness of operations on $V/U$ and the method for checking any formula on a quotient (replace $v$ by $v+u$; for linear formulas, the test $T(U_1)\subseteq U_2$; disprove with two names of one coset). W4#name-quotient-is-a-vector-space; W5 methodbox l.192, example l.200. Official: R4(a), practice final Q2(b).

## E. Quotients and duality (W5)

E1. **P** Prop. 40: $\dim V/U=\dim V-\dim U$ (stated) and the basis $x_1+U,\dots,x_r+U$ from a basis of $U$ extended by $x_1,\dots,x_r$ (missing); coordinates of $v+U$; $V/V=\{0\}$, $V/\{0\}\cong V$. W5#prop-40, methodbox l.85, example l.95. Official: practice final Q2(a).

E2. **M** Def. 25 quotient map $\pi$; Prop. 41 First Isomorphism Theorem: $\tilde T(v+\nul T)=Tv$ is a well-defined isomorphism $V/\nul T\to\range T$ and $T=\iota\circ\tilde T\circ\pi$; method "to prove $V/U\cong X$, find a surjective $S$ with $\nul S=U$" (e.g. $\PP_2/\{p(1)=0\}\cong\RR$, $\PP(\RR)/\RR\cong\PP(\RR)$ via $D$). W5#def-25, #prop-41, methodbox l.142. Official: practice final Q2(b), R4(b).

E3. **M** Prop. 42: $v+U_1\mapsto Tv+U_2$ is a well-defined linear map $V/U_1\to W/U_2$ iff $T(U_1)\subseteq U_2$; for $U\subseteq\nul T$, $\nul\tilde T=(\nul T)/U$. W5#prop-42.

E4. **M** Props. 43-44, Second and Third Isomorphism Theorems: $U/(U\cap W)\cong(U+W)/W$; $(V/W)/(U/W)\cong V/U$ for $W\subseteq U\subseteq V$. W5#prop-43, #prop-44.

E5. **M** Def. 27 dual basis $\varphi_j(v_k)=\delta_{jk}$; Prop. 45: it is a basis of $V'$, $v=\sum_j\varphi_j(v)v_j$ and $\psi=\sum_j\psi(v_j)\varphi_j$; method (rows of $M^{-1}$ in $\FF^n$; coordinate formulas for polynomials); $\dim V'=\dim V$; functionals on $\FF^n$ are row vectors. W5#def-27, #prop-45, methodbox l.311, examples l.320, l.324. Official: R5(a),(b), practice final Q2(c). (D4 is titled "Dual bases" but the review never defines one.)

E6. **M** Prop. 46 double dual: $j_V\colon V\to V''$, $(j_Vv)(\varphi)=\varphi(v)$, is an isomorphism in finite dimension (injective whenever $V$ has a basis; caution for infinite dimension); Prop. 48 naturality $T''\circ j_V=j_W\circ T$. W5#prop-46, #prop-48, caution l.353.

E7. **P** Prop. 47 rules for dual maps: $(S+T)'=S'+T'$, $(\lambda T)'=\lambda T'$, $(ST)'=T'S'$; method to compute $T'$ (substitute; for matrices $f\mapsto fA$). W5#def-28/#prop-47, methodbox l.418. Review defines $T'$ only.

E8. **P** Props. 49-51 beyond B2: $\dim\nul T'=\dim\nul T+\dim W-\dim V$; $T$ surjective $\iff T'$ injective; $\range T'=(\nul T)^0$; $T$ injective $\iff T'$ surjective; $\MM(T',C',B')=\MM(T,B,C)^{\mathsf T}$ (the caution states this without reason). W5#prop-49-#prop-51. Official: practice final Q2(c) ("$D$ surjective, so $D'$ injective").

E9. **P** Annihilator: dimension formula cited but its proof (the dual-basis tail $\chi_1,\dots,\chi_r$ is a basis of $U^0$) missing; $\{0\}^0=V'$, $V^0=\{0\}$; method in $\FF^n$ (solve $a\cdot u_i=0$); examples. W5#name-ladr-3-125-dimension-of-the-annihilator, methodbox l.526. Official: R5(c), practice final Q2(c).

E10. **M** Every nonzero functional is surjective, so $\dim\nul\varphi=\dim V-1$. W5 shortcuts l.616. (Used in worked problem 2 without statement.)

## F. Eigenvalues, polynomials, existence (W6)

F1. **P** Invariant subspaces: $\{0\},V,\nul T,\range T$ are invariant under every $T$; method (check spanning vectors; one counterexample to disprove); quotient operator $T/U$ defined in Def. 30 (the review defines it only inside D3). W6#def-30, example l.71, methodbox l.75.

F2. **M** A line $\spn(v)$ is $T$-invariant iff $v$ is an eigenvector; eigenspaces are invariant. W6#name-one-dimensional-invariant-subspaces. (Worked problem 1(c) uses it unstated.)

F3. **P** Four equivalent forms of "$\lambda$ is an eigenvalue" in finite dimension ($T-\lambda I$ not injective / not surjective / not invertible), $E(0,T)=\nul T$, and the shift caution that only injectivity survives in infinite dimension. W6#name-ladr-5-7-four-ways-to-say-lambda-is-an-eigenvalue, caution l.124. Review has item (1) of the diagonalizability list.

F4. **M** Polynomial algebra: division algorithm; $p(\lambda)=0\iff(z-\lambda)\mid p$; at most $m$ roots; $\deg(pq)=\deg p+\deg q$; Fundamental Theorem of Algebra (Prop. 52, with K1, K2); factorization over $\CC$, and over $\RR$ into linear factors and $x^2+bx+c$ with $b^2<4c$; non-real roots of real polynomials come in conjugate pairs. W6#name-division-algorithm, #prop-52, #name-factorization. The review uses all of these (B3, spectral proof) without stating them.

F5. **P** $p(T)$: definition, $(pq)(T)=p(T)q(T)=q(T)p(T)$, $Tv=\lambda v\Rightarrow p(T)v=p(\lambda)v$ (inside the B3 proof); shortcuts: eigenvalues of $T^{-1}$ are $\lambda^{-1}$, of $p(T)$ are $p(\lambda)$; polynomial relations restrict eigenvalues ($P^2=P\Rightarrow\lambda\in\{0,1\}$, $T^2=I$, $N^k=0$). W6#name-rules-for-p-of-T, shortcuts l.701.

F6. **P** Prop. 53 (every operator on a nonzero finite-dimensional complex space has an eigenvalue) is only cited; its proof ($v,Tv,\dots,T^nv$ dependent, factor the relation over $\CC$) is missing. W6#prop-53, example l.419.

F7. **P** Props. 54-55: eigenvectors for distinct eigenvalues are independent (cited, no proof); at most $\dim V$ distinct eigenvalues (missing); caution that $v_1+v_2$ is not an eigenvector. W6#prop-54, #prop-55, caution l.467.

F8. **M** Prop. 56: $T$ and $\MM(T)$ have the same eigenvalues; $2\times2$: $\chi_A(\lambda)=\lambda^2-(a+d)\lambda+(ad-bc)$; eigenvector in one line ($(b,\lambda-a)$ or $(\lambda-d,c)$); eigenvalues $m\pm\sqrt{m^2-q}$ with $m=\frac{a+d}2$, $q=ad-bc$; sum $=a+d$, product $=ad-bc$. W6#prop-56, methodbox l.502, shortcuts l.701.

F9. **M** Eigenvalues without a matrix: leading-term matching on polynomial spaces ($T(p)=xp'$ has eigenvalues $0,\dots,n$); transpose operator on $\CC^{2,2}$ ($T^2=I$; symmetric/antisymmetric eigenspaces); $\sin x,\dots,\sin Nx$ independent as eigenvectors of $d^2/dx^2$. W6 methodbox l.523, examples l.532, l.536, l.471.

F10. **M** Stochastic matrices and PageRank: Prop. 57 ($\|Px\|_1\le\|x\|_1$, $|\lambda|\le1$, $1$ is an eigenvalue); Prop. 58 ($I-\alpha P$ invertible, unique PageRank vector, $\|r_k-r\|_1\le\alpha^k\|r_0-r\|_1$); stationary distribution method; failure modes without damping. W6#prop-57, #prop-58, methodbox l.609. (No official question; R15 uses stochastic matrices.)

F11. **M** Similar operators have the same eigenvalues, $E(\lambda,S^{-1}TS)=S^{-1}E(\lambda,T)$. W6 shortcuts l.701.

F12. **P** $AB$ and $BA$ have the same nonzero eigenvalues: the review states it (Section 2, after the diagonalizability list) without the proof ($BAv=\lambda v$, $\lambda\ne0\Rightarrow Av\ne0$ and $AB(Av)=\lambda Av$) or the example where $0$ is an eigenvalue of only one of them. Source: practice final Q5 (no weekly anchor; D2(b) is related). Official: practice final Q5(a),(c).

## G. Upper-triangular matrices, diagonalization, minimal polynomial (W7)

G1. **P** Prop. 59 (matrix upper-triangular $\iff Tv_j\in\spn(v_1,\dots,v_j)\iff$ each $\spn(v_1,\dots,v_j)$ invariant; used in the Schur proof) and Prop. 60 (eigenvalues of a triangular matrix are its diagonal entries; missing), with the caution that this fails for non-triangular matrices ($\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$). W7#prop-59, #prop-60, caution l.195.

G2. **P** Prop. 63: $n=\dim V$ distinct eigenvalues $\Rightarrow$ diagonalizable (missing); shortcuts: one eigenvalue $\lambda$ $\Rightarrow$ diagonalizable iff $T=\lambda I$; $\dim E(\lambda,A)=n-\rank(A-\lambda I)$; repeated diagonal entries do not decide (caution). W7#prop-63, shortcuts l.508, caution l.334. Prop. 62 itself is present.

G3. **M** Gershgorin disk theorem $|\lambda-a_{jj}|\le\sum_{k\ne j}|a_{jk}|$ for some $j$; use to prove invertibility; caution that a disk may contain no eigenvalue. W7#name-gershgorin-disk-theorem, #ex-gershgorin-invertible, caution l.449. (Not on official materials.)

G4. **P** Prop. 64: $T^kv=\sum a_j\lambda_j^kv_j$ in an eigenbasis, $A^k=SD^kS^{-1}$, method and edge cases ($|\lambda|=1$ modes, $\lambda=0$). W7#prop-64, methodbox l.469. Worked problem 4 applies it without stating it.

G5. **P** Def. 36: $m_T$ from the first $k$ with $T^k\in\spn(I,\dots,T^{k-1})$ (existence and uniqueness of $m_T$); Prop. 67 $\deg m_T\le\dim V$ over any field (review gets it only over $\CC$ via Cayley-Hamilton); Ex. 58 every degree $1,\dots,n$ occurs. W7#def-36, #prop-67, #ex-58. Official: R7(c).

G6. **M** F2: $\deg m_T=1\iff T=cI$. W7#name-f2-degree-one-m4.

G7. **P** F3: $m_{T|_U}\mid m_T$ and $m_{T/U}\mid m_T$ (only in D3); $T$ diagonalizable $\Rightarrow T/U$ diagonalizable (review has only the restriction). W7#name-f3-restrictions-and-quotients-ex-60.

G8. **M** $T$ has an upper-triangular matrix over $\FF$ iff $m_T$ splits into linear factors over $\FF$; a triangular matrix with diagonal $\lambda_1,\dots,\lambda_n$ satisfies $\prod(T-\lambda_jI)=0$. W7#name-triangular-iff-split.

G9. **M** F4: if $V=U_1\oplus\dots\oplus U_r$ with each $U_i$ invariant, $m_T=\operatorname{lcm}(m_{T|_{U_i}})$; block diagonal $\Rightarrow$ lcm of the blocks; block upper-triangular $\begin{psmallmatrix}B&*\\0&C\end{psmallmatrix}$: $m_B,m_C\mid m_A\mid m_Bm_C$ (method 3). W7#name-f4-direct-sums-block-diagonal-matrices, #how-mA-3. Official: practice final Q3(b) ($m_M=\operatorname{lcm}(z^2,z^2+1)$), R7(c) (building examples in larger dimension).

G10. **M** F5: similar matrices have the same minimal polynomial; $m_{A^{\mathsf T}}=m_A$; $m_{T'}=m_T$; different $m$ proves non-similarity, equal $m$ does not prove similarity. W7#name-f5-similarity-transpose-dual.

G11. **M** F6: $m_{T-\lambda I}(x)=m_T(x+\lambda)$; $m_{cT}(x)=c^dm_T(x/c)$; $m_{T^{-1}}$ = reversed coefficient list of $m_T$ divided by $c_0$; caution that $m_T(1/x)$ is not a polynomial. W7#name-f6-shifts-scalings-inverses-hw7-p4-m5, caution l.875.

G12. **M** F7, one vector at a time: $p_v\mid m_T$, $m_T=\operatorname{lcm}(p_{v_1},\dots,p_{v_n})$; a cyclic vector gives $m_T=p_v$ of degree $n$; lower bound $\deg m_A\ge j$ if $v,\dots,A^{j-1}v$ independent; caution ($p(T)v=0$ gives $p_v\mid p$, not $m_T\mid p$). W7#name-f7-one-vector-at-a-time, #how-mA-4, caution l.899.

G13. **P** F8: a real matrix has the same $m_A$ over $\RR$ and $\CC$, so it is diagonalizable over $\CC$ iff $m_A$ has distinct roots and over $\RR$ iff those roots are also real. W7#name-f8-real-versus-complex. Review proves $m_{T_\CC}=m_T$ (Section 6) but never draws this consequence.

G14. **P** F9: $g_j(T)=L_j(T)$ is the projection onto $E(\lambda_j,T)$ along $\bigoplus_{i\ne j}E(\lambda_i,T)$; method to split a vector into eigenspace components. W7#name-f9-projections-onto-eigenspaces-hw7-p7, methodbox l.956. Review proves only $L_j(T)v\in E(\lambda_j,T)$.

G15. **M** F10: $\lambda$ is a repeated root of $p$ iff $p(\lambda)=p'(\lambda)=0$; repeated roots via $\gcd(p,p')$ (Euclidean algorithm); over $\CC$, $T^k=I\Rightarrow T$ diagonalizable (one annihilating polynomial with distinct roots suffices: $T^2=T$, $T^2=I$, $T^3=T$); caution that over $\RR$, $T^4=I$ allows $m=x^2+1$. W7#name-f10-repeated-roots-ex-59, methodbox l.1002, caution l.998, shortcuts l.1221. Official: practice final Q4(c).

G16. **M** Every operator on an odd-dimensional real space has a real eigenvalue. W7#name-f11-odd-dimension-ladr-5b; W13#cor-odd-real-eig.

G17. **P** Methods for $m_A$: (1) from the definition; (2) eigenvalues then candidates (present); (3) blocks; (4) one vector at a time; (5) spot a relation (rank one $A^2=cA$, $A^2=A$, permutation, nilpotent) and test divisors; (6) $2\times2$: $m_A=x^2-(\tr A)x+\det A$ unless $A=\gamma I$; (7) operators on function spaces (e.g. $D$ on $\spn(e^x,xe^x)$, $m=(x-1)^2$); "eigenvectors without solving": nonzero columns of $s(A)$ where $m=(x-\lambda)s$ (Prop. 66). W7#how-mA-1 to #how-mA-7, #prop-66, shortcuts l.1221.

G18. **M** $A^k$ and any $p(A)$ via the remainder of $x^k$ (or $p$) on division by $m_A$, solving $r(\lambda)=\lambda^k$ (and $r'(\lambda)=k\lambda^{k-1}$ at a double root): e.g. $A^k=(3^k-2^k)A+(3\cdot2^k-2\cdot3^k)I$, $A^k=(-1)^kI+k(-1)^{k-1}(A+I)$. W7 methodbox l.1194, examples l.1206, l.1211. Official: R14(b) ($A^n=F_nA+F_{n-1}I$ is this method with $m_A=x^2-x-1$).

G19. **M** Cautions on $m_T$: $p(T)=0$ need not mean $p=m_T$ ($T^2=T$ allows $x$, $x-1$, $x^2-x$); a root of $m_T$ is an eigenvalue only if it lies in $\FF$; $\deg m_T=n$ does not decide diagonalizability ($\operatorname{diag}(1,2)$ vs $J_2(0)$). W7 cautions l.559, l.578, l.671.

G20. **P** Iteration examples: Fibonacci closed form from the eigenvalues of $T(x,y)=(y,x+y)$ (Binet); Markov chain via eigenbasis. W7 examples l.478, l.498. Review has a generic recurrence and a Markov chain, not Fibonacci (R14 is Fibonacci).

## H. Generalized eigenvectors and Jordan form (W8)

H1. **P** Props. 69-70: $\nul T^k$ increases and, once it stops, stops forever; $\nul T^n=\nul T^{n+1}$; $G(\lambda,T)=\nul(T-\lambda I)^n$ is invariant. Cited in proofs, never stated with proof. W8#prop-69, #prop-70.

H2. **M** $V=\nul T^n\oplus\range T^n$, and $T$ is injective on $\range T^n$. W8#name-ladr-8-4-8-5-splitting-off-the-nilpotent-part. (Its argument appears inside the Cayley-Hamilton proof only.)

H3. **P** Prop. 71 ($G(\lambda,T)\ne\{0\}$ iff $\lambda$ is an eigenvalue), Prop. 72 (generalized eigenvectors for distinct eigenvalues are independent; cited, unproved), caution that a sum of generalized eigenvectors for different eigenvalues is not one; Prop. 73 also holds over $\RR$ when $m_T$ splits. W8#prop-71, #prop-72, cautions l.239, l.300.

H4. **P** Exponents of $m_T$ over $\CC$: $m_T=\prod(x-\lambda_i)^{s_i}$ with $s_i$ the least $k$ such that $\nul(T-\lambda_iI)^k=G(\lambda_i,T)$ (= largest Jordan block for $\lambda_i$), $1\le s_i\le d_i$; caution that $s_i$ need not equal the geometric multiplicity. W8#name-exponents-of-m-t-over-cc-m6, caution l.361. Review uses "largest block 3 so $m_A=(z-3)^3$" in one worked problem.

H5. **P** "$\dim G(\lambda,T)$ = number of times $\lambda$ appears on the diagonal of any upper-triangular matrix of $T$" is cited as "Prop. 76" in the determinant proof but never stated. W8#name-ladr-8-31-diagonal-of-a-triangular-matrix.

H6. **M** Nilpotent operators: Def. 39 index; nilpotent $\Rightarrow$ strictly upper-triangular in some basis $\Rightarrow N^{\dim V}=0$; method to prove nilpotence and find the index (powers; a degree-lowering operator such as $\Delta$). W8#def-39, #name-ladr-8-18-nilpotent-operators-are-strictly-upper-triangular, methodbox l.517.

H7. **M** Block diagonal form: a basis in which $\MM(T)=\operatorname{diag}(A_1,\dots,A_m)$, each $A_i$ upper-triangular with constant diagonal $\lambda_i$. W8#name-ladr-8-37-block-diagonal-form.

H8. **M** Chain lemma ($N^dv\ne0=N^{d+1}v\Rightarrow v,\dots,N^dv$ independent), chains with independent bottoms are independent, and Prop. 75 nilpotent normal form with its proof; caution on chain order (bottom-up, else 1s fall below the diagonal). W8#name-chain-lemma, #name-chains-with-independent-bottoms-are-independent, #prop-75, caution l.598. Review describes chains but proves none of this.

H9. **P** Prop. 76-77 consequences: Jordan form unique up to order; two complex matrices are similar iff they have the same Jordan form (missing); caution that Jordan form needs $\CC$ or a split $m_T$. W8#prop-76, #prop-77, caution l.737.

H10. **P** Block counting extras: $d_k=\dim\nul N^k=\sum_{\text{blocks}}\min(k,\text{size})$ (reverse direction, from blocks to nullities); building a matrix with prescribed algebraic/geometric multiplicities ($g$ blocks summing to $a$, largest = exponent in $m$); reading data off a block list; caution that $\chi_T$, $m_T$ and even the number of blocks do not fix the form ($J_3J_3J_1$ vs $J_3J_2J_2$). W8 examples l.762, l.788, l.876, methodbox l.771, caution l.758. Review has the nullity-to-blocks direction and the $(2,2)$ vs $(3,1)$ caution.

H11. **M** Powers of a Jordan block: $J_k(\lambda)^m=\sum_{j<k}\binom mj\lambda^{m-j}N^j$ (e.g. $J_2(3)^m=\begin{psmallmatrix}3^m&m3^{m-1}\\0&3^m\end{psmallmatrix}$; $J_3(1)^{100}$ has $100$ and $4950$). W8 methodbox l.971, examples l.982, l.987. Official: R13(c) ($S^mb_3=\sum\binom mj b_{3-j}$).

H12. **M** Square roots: $I+N$ has the square root $I+\frac12N-\frac18N^2+\dots$; every invertible complex operator has a square root. W8#name-ladr-8-41-square-roots, example l.993. (D8 covers only nilpotent non-existence.)

H13. **M** $G(\lambda,T)=\range\prod_{\mu\ne\lambda}(T-\mu I)^{d_\mu}$; commuting $S$ preserves every $G(\lambda,T)$; shortcuts for $G$ (target dimension first, multiplicity 1 gives $G=E$, one eigenvalue gives $(T-\lambda I)^n=0$). W8 shortcuts l.422.

## I. Trace (W9)

I1. **P** Prop. 78 for rectangular $A\in\FF^{m\times n}$, $B\in\FF^{n\times m}$: $\tr(AB)=\tr(BA)$ (the review's idea treats square matrices only); $\tr(S^{-1}AS)=\tr A$, so the trace of an operator (Def. 42) is basis-independent. W9#prop-78, #def-42. Official: practice final Q5(b).

I2. **M** Prop. 79(b): $\chi_T(z)=z^n-(\tr T)z^{n-1}+\dots+(-1)^n\det T$; $2\times2$: other eigenvalue $=\tr A-\lambda_1$. W9#prop-79.

I3. **M** Prop. 80: trace is a linear functional on $\LL(V)$; $\tr(ST-TS)=0$, so $ST-TS=I$ is impossible. W9#prop-80.

I4. **M** Nilpotency test: $T$ nilpotent iff $\tr(T^k)=0$ for $k=1,\dots,n$. W9#name-nilpotency-test-by-traces.

I5. **M** Trace remarks: not multiplicative; only cyclic reorderings preserve it ($\tr(ABC)=\tr(BCA)$, not $\tr(ACB)$); $\tr P=\rank P$ for $P^2=P$; $\tr(uv^{\mathsf T})=v^{\mathsf T}u$; $\tr(A^*A)=\sum|a_{ij}|^2$ (used in D13 without statement); Ex. 64 (sum of eigenvalues from the trace); possible traces from $m_T$ and $\dim V$. W9 remark l.123, shortcuts l.692, examples l.179, l.215.

## J. Inner products and norms (W9)

J1. **P** Method to test whether a formula is an inner product (linearity, conjugate symmetry, complete the square for positivity and definiteness) and its traps: $2x_1y_1+x_1y_2+x_2y_1+x_2y_2$ (yes), $x_1y_2+x_2y_1$ (fails positivity), $p(0)q(0)+p(1)q(1)$ on $\PP_3$ (fails definiteness); caution $\ip u{\lambda v}=\bar\lambda\ip uv$. W9#def-43, methodbox l.318, examples l.328, l.340, caution l.297. Review: definition sentence and worked problem 5(a) (an integral case).

J2. **M** Def. 44 norm axioms; Prop. 81: the induced norm is a norm, reverse triangle inequality $\bigl|\|u\|-\|v\|\bigr|\le\|u-v\|$. W9#def-44, #prop-81.

J3. **M** Prop. 83 parallelogram equality and polarization identities (real: $\frac14(\|u+v\|^2-\|u-v\|^2)$; complex with the $\pm i$ terms); Jordan-von Neumann theorem; $\|\cdot\|_1$, $\|\cdot\|_\infty$ are not induced by inner products. W9#prop-83, #name-jordan-von-neumann, example l.637.

J4. **P** Cauchy-Schwarz as a bounding tool: write the quantity as $\ip uv$ (single sum with $(1,\dots,1)$; weighted sums $a_kb_k=(\sqrt{w_k}a_k)(b_k/\sqrt{w_k})$; integrals), bound, read off equality; Ex. 67-68 ($(\sum a_k)^2\le n\sum a_k^2$, $(\sum a_kb_k)^2\le(\sum ka_k^2)(\sum b_k^2/k)$). W9 methodbox l.657, example l.666. Review has only D10 with a hint.

## K. Orthonormal bases, complements, projections, least squares (W10)

K1. **M** Props. 84-85: $\|\sum a_je_j\|^2=\sum|a_j|^2$; orthonormal lists are independent; an orthonormal list of length $\dim V$ is a basis; caution that an orthogonal list may contain $0$. W10#prop-84, #prop-85, caution l.202.

K2. **P** Prop. 86: Bessel $\sum|\ip v{e_k}|^2\le\|v\|^2$; expansion $v=\sum\ip v{e_k}e_k$ (used in the Riesz proof); Parseval $\ip uv=\sum\ip u{e_k}\overline{\ip v{e_k}}$, $\|v\|^2=\sum|\ip v{e_k}|^2$; Euler's $\sum1/n^2=\pi^2/6$ via Parseval. W10#prop-86, #prop-basel.

K3. **P** Gram-Schmidt practice: order dependence (caution); clear fractions before normalizing; check $\ip{w_j}{e_k}=0$ each step; the complex case where the second slot is conjugated (review has only real examples); Ex. 70 on $\PP_2$ with $\int_0^1$ ($e_1=1$, $e_2=\sqrt3(2x-1)$, $e_3=\sqrt5(6x^2-6x+1)$). W10 caution l.282, methodbox l.350, #ex-70, shortcuts l.445. Official: practice final Q1(b) (complex Gram-Schmidt).

K4. **P** Riesz: caution that the coefficients are $\overline{\psi(e_k)}$ and the Riesz map is conjugate-linear; method without an orthonormal basis (solve $\ip{b_i}v=\psi(b_i)$); example $p\mapsto p(1)$ on $\PP_1$ with $\int_{-1}^1$. W10 caution l.423, methodbox l.429, example l.438.

K5. **P** Prop. 89 $V=U\oplus U^\perp$ and $\dim U^\perp=\dim V-\dim U$ (stated, no proof); caution that it fails for infinite-dimensional $U$ ($\{f:f(0)=0\}\subseteq C[0,1]$ has $U^\perp=\{0\}$). W10#prop-89, caution l.531.

K6. **M** Prop. 90: $(U^\perp)^\perp=U$; $(U\cap W)^\perp=U^\perp+W^\perp$ (and $(U+W)^\perp=U^\perp\cap W^\perp$); method for a basis of $U^\perp$ (null space of the conjugated rows). W10#prop-90, methodbox l.535, shortcuts l.906.

K7. **M** Prop. 91: $P^2=P\Rightarrow V=\nul P\oplus\range P$; $P$ is the orthogonal projection iff $\nul P=(\range P)^\perp$ iff $\|Pv\|\le\|v\|$; norm-reducing idempotents are orthogonal projections; caution $P(x,y)=(x+y,0)$. W10#prop-91, #name-norm-reducing-idempotents, caution l.622.

K8. **P** Prop. 92 list: $P_Uu=u$, $P_Uw=0$ on $U^\perp$, $\range P_U=U$, $\nul P_U=U^\perp$, $I-P_U=P_{U^\perp}$, $P_U^2=P_U$, $\|P_Uv\|\le\|v\|$ with equality iff $v\in U$. W10#prop-92. Review has the formula and $v-P_Uv\perp U$.

K9. **M** Normal equations for $P_Uv$ with a non-orthogonal basis ($\sum_ic_i\ip{u_i}{u_j}=\ip v{u_j}$); caution that summing $\ip v{u_i}u_i/\|u_i\|^2$ over a non-orthogonal basis is wrong ($\tfrac13(7,2,5)$ vs $(\tfrac72,\tfrac32,2)$); hyperplane shortcut $P_Uv=v-\frac{\ip vw}{\|w\|^2}w$; Ex. 71 best linear approximation of $x^3$. W10 methodbox l.740, caution l.750, example l.754, #ex-71, shortcuts l.906. Official: R4(d) is the one-normal-vector case.

K10. **M** Least squares and the pseudoinverse: $T|_{(\nul T)^\perp}\colon(\nul T)^\perp\to\range T$ is a bijection; $T^\dagger w=(T|_{(\nul T)^\perp})^{-1}P_{\range T}w$; $TT^\dagger=P_{\range T}$, $T^\dagger T=P_{(\nul T)^\perp}$, $T^\dagger=T^{-1}$ if invertible; least-squares solutions are $T^\dagger b+\nul T$ and $T^\dagger b$ has least norm; matrix normal equations $A^*Ax=A^*b$; examples with $\nul T=\{0\}$ and with both obstacles. W10#name-restriction-bijection, #def-pseudoinverse, #name-pseudoinverse-properties, #name-least-squares, examples l.886, l.894. Official: practice final Q1(d) (minimizer of $\|y-T(a,b)\|$; the key checks it against $T^*Tx=T^*y$). The review's SVD Motivation box promises "the best answer to $Tx=b$" and D17 does one minimum-norm solve, but no statement is given.

## L. Adjoints, self-adjoint and normal operators (W11)

L1. **P** Prop. 93 ($T^*$ is linear; conjugate transpose in orthonormal bases) and the method when bases are not orthonormal or the domain and codomain carry different inner products: solve $\ip{Tv}w=\ip v{T^*w}$, or use Gram matrices, $\MM(T^*)=G_V^{-1}\MM(T)^*G_W$; Ex. 72 trap $D^*(1)=12x-6$ on $\PP_1$ (not $x$). W11#prop-93, methodbox l.168, #ex-72, #ex-73, caution l.192. Review has the case with one weight matrix on both sides only. Official: R11.

L2. **P** Algebraic rules: $(S+T)^*=S^*+T^*$, $(\lambda T)^*=\bar\lambda T^*$, $(T^*)^*=T$, $I^*=I$, $(TR)^*=R^*T^*$, $(T^*)^{-1}=(T^{-1})^*$, $(T-\lambda I)^*=T^*-\bar\lambda I$; caution on the order reversal. W11#name-ladr-7-5, caution l.237. Review uses some of these inside one idea box.

L3. **M** Prop. 94: $\nul T^*=(\range T)^\perp$, $\range T^*=(\nul T)^\perp$, so $V=\nul T\oplus\range T^*$ and $W=\range T\oplus\nul T^*$; $T$ injective $\iff T^*$ surjective, $T$ surjective $\iff T^*$ injective; $\dim\range T^*=\dim\range T$, $\dim\nul T^*=\dim\nul T+\dim W-\dim V$. W11#prop-94, #name-ladr-7-7. (The inner-product analogue of B2; the review only compares $(\range T)^0$ with $(\range T)^\perp$ in one example.)

L4. **M** $\lambda$ is an eigenvalue of $T$ iff $\bar\lambda$ is an eigenvalue of $T^*$. W11#name-ladr-7a-eigenvalues.

L5. **M** Prop. 96 (over $\CC$, $T$ self-adjoint iff $\ip{Tv}v\in\RR$ for all $v$) and Prop. 97 ($\ip{Tv}v=0$ for all $v$ forces $T=0$ when $V$ is complex or $T$ self-adjoint; the real rotation is the counterexample). W11#prop-96, #prop-97.

L6. **M** $T=R+iS$ with $R=\frac{T+T^*}2$, $S=\frac{T-T^*}{2i}$ self-adjoint; $T$ normal iff $RS=SR$; caution that these are not the entrywise real and imaginary parts. W11#name-ladr-7-23, caution l.486.

L7. **P** Prop. 98 ($T$ normal iff $\|Tv\|=\|T^*v\|$) and Prop. 99 ($\nul T^*=\nul T$, $\range T^*=\range T$, $V=\nul T\oplus\range T$, $T-\lambda I$ normal, $Tv=\lambda v\iff T^*v=\bar\lambda v$): only the last fact appears, inside the complex spectral theorem proof; caution that without normality $\nul T^*\ne\nul T$. W11#prop-98, #prop-99, caution l.589.

L8. **P** Eigenvectors of a normal operator for distinct eigenvalues are orthogonal (review proves it for self-adjoint $S$ only, inside the simultaneous-diagonalization proof). W11#name-ladr-7-22.

L9. **P** Prop. 101 (invariant complements for self-adjoint operators) appears as a proof step; Prop. 102(b) over $\RR$: orthogonally diagonalizable $\Rightarrow$ self-adjoint, so over $\RR$ the two are equivalent (missing); caution that (b) fails over $\CC$ ($iI$). W11#prop-101, #prop-102, caution l.696.

L10. **M** A self-adjoint operator has $m_T=\prod(x-\lambda_j)$ with distinct real $\lambda_j$. W11#name-ladr-7-27.

L11. **M** Operator-class traps: $ST$ self-adjoint iff $ST=TS$ for self-adjoint $S,T$; $aS+bT$ self-adjoint for real $a,b$, $iT$ skew-adjoint; Hermitian vs complex symmetric ($M_2=M_2^{\mathsf T}$ with eigenvalues $1\pm i$); a normal matrix need not be self-adjoint; a sum of normal operators need not be normal; self-adjoint, skew-adjoint and unitary operators are automatically normal. W11#ex-74, shortcuts l.423, l.606, caution l.453.

L12. **P** Orthogonal diagonalization method and shortcuts: Gram-Schmidt inside eigenspaces (caution present); $2\times2$ symmetric second eigenvector $(-b,a)$; remaining plane $E(\lambda)=(\spn e_1)^\perp$ in $\RR^3$; $A^m=QD^mQ^{\mathsf T}$, $p(A)=Qp(D)Q^{\mathsf T}$; Ex. $A=I+J$. W11 methodbox l.714, example l.724, shortcuts l.848.

L13. **M** Functions of a normal operator: $p(T)$ is diagonal in the same orthonormal eigenbasis with eigenvalues $p(\lambda_j)$, self-adjoint iff all $p(\lambda_j)\in\RR$; commutant of a self-adjoint $A$: $AB=BA$ iff $B$ maps every eigenspace of $A$ into itself (review proves only $\Rightarrow$), so $\dim\{B:AB=BA\}=\sum_\lambda(\dim E(\lambda,A))^2$. W11 shortcuts l.927; practice final Q6. Official: practice final Q6(b),(c).

L14. **M** Reversible Markov chains are self-adjoint in the weighted inner product $\ip fg_\pi$; decay $\|P^tf-\ip f{\mathbf 1}_\pi\mathbf 1\|_\pi\le\rho^t\|\cdot\|$ with $\rho=\max_{j\ge2}|\lambda_j|$. W11#prop-spectral-gap, example l.811. (The review's worked problem 4 states the rate without this theorem.)

## M. Positive operators and isometries (W12)

M1. **P** Prop. 105, six descriptions of a positive operator (positive; self-adjoint with eigenvalues $\ge0$; $R^2$ with $R$ self-adjoint; $R^*R$; diagonal $\ge0$ in an orthonormal basis; positive square root). Review: definition plus "$T=R^2$" in the table; no proof of the equivalences. W12#prop-105.

M2. **M** Prop. 106 (positive definite $\iff$ eigenvalues $>0\iff T=R^*R$ with $R$ invertible); algebra of positive operators ($S+T$, $cT$, $X^*TX$ positive; invertible positive $\Rightarrow$ positive definite); $\ip{Tv}v=0\Rightarrow Tv=0$ for positive $T$; diagonal entries of a positive matrix are $\ge0$. W12#prop-106, l.164, shortcuts l.353.

M3. **P** Prop. 107 uniqueness of the positive square root (cited, unproved), $\sqrt T=\sqrt\lambda I$ on $E(\lambda,T)$; method $\sqrt A=Q\sqrt DQ^*$; caution that entrywise square roots are wrong; Ex. 76: without positivity square roots are not unique. W12#prop-107, methodbox l.236, caution l.246, #ex-76. Review proves uniqueness of polar factors by appealing to Prop. 107.

M4. **P** $2\times2$ tools: $\sqrt A=\dfrac{A+\sqrt{\det A}\,I}{\sqrt{\tr A+2\sqrt{\det A}}}$ (appears only inside a worked-problem idea box); a Hermitian $2\times2$ matrix is positive iff $\tr A\ge0$ and $\det A\ge0$ (positive definite with $>$), caution $\operatorname{diag}(0,-1)$. W12#name-square-root-2x2, methodbox l.207, caution l.217.

M5. **M** Prop. 108: every inner product on $\FF^n$ is $\ip vw=v^{\mathsf T}G\bar w$ for a unique Hermitian positive definite $G$, $G_{ij}=\ip{e_i}{e_j}$, and conversely. W12#prop-108. (Underlies D12 and the weighted adjoint formula.)

M6. **M** Covariance matrices and principal directions (PCA): $C$ is positive, $v^{\mathsf T}Cv$ is the variance of $v^{\mathsf T}X$, maximized at the top eigenvector. W12#prop-pca. (Low priority; no official question.)

M7. **M** Isometries: Prop. 109 ($S$ isometry $\iff S^*S=I$), Prop. 110 (preserves inner products $\iff$ maps an orthonormal basis to an orthonormal list); isometric operators have $S^{-1}=S^*$, are normal, and a square matrix with orthonormal columns has orthonormal rows; cautions: orthogonal columns are not enough, and for $V\ne W$, $S^*S=I$ does not give $SS^*=I$. W12#prop-109, #prop-110, #name-isometry-inverse-rule, caution l.413.

M8. **P** Prop. 111: a complex operator is an isometry iff it is normal with all $|\lambda|=1$ (table entry only); caution that over $\RR$, $2R_{90^\circ}$ has no real eigenvalue yet is not an isometry. W12#prop-111, caution l.429.

M9. **M** QR factorization (from Gram-Schmidt) and Cholesky ($B=R^*R$, $2\times2$ formulas); Householder reflection $H=I-2uu^{\mathsf T}$. W12#name-qr, #name-cholesky, example l.433, shortcuts l.506. (D20's hint uses $A=QR$ without stating it.)

M10. **M** Real $2\times2$ polar formula: $S$ is the rotation $\frac1{N_1}\begin{psmallmatrix}a+d&b-c\\c-b&a+d\end{psmallmatrix}$ if $\det A>0$ and the reflection $\frac1{N_2}\begin{psmallmatrix}a-d&b+c\\b+c&d-a\end{psmallmatrix}$ if $\det A<0$; $P=S^{\mathsf T}A$; caution that $P$ is $\sqrt{A^*A}$, not entrywise $|A|$. W12#name-polar-2x2, caution l.574.

## N. Singular values (W12)

N1. **P** Properties of $T^*T$: positive, $\nul(T^*T)=\nul T$, $\range(T^*T)=\range T^*$, $\rank T^*T=\rank T$; number of positive singular values $=\rank T$; caution $s_j=\sqrt{\lambda_j(T^*T)}$, not $\lambda_j$. W12#name-ladr-7-43, l.679, caution l.675. Review shows only $\nul T^*T=\nul T$ inside an idea box.

N2. **P** SVD matrix form $A=F\Sigma E^*=\sum s_jf_je_j^*$ with $\Sigma$ of the same $m\times n$ shape as $A$ (caution), $T^*w=\sum s_j\ip w{f_j}e_j$; caution that independently normalized eigenvectors of $AA^*$ can give $-f_1$ (set $f_j=Ae_j/s_j$); SVD with a zero singular value and of a $3\times2$ matrix. W12#prop-113, l.699, cautions l.713, l.734, examples l.738, l.742.

N3. **P** Prop. 114: $\|Tv\|\ge s_n\|v\|$; $\|ST\|\le\|S\|\|T\|$; $\|\cdot\|_{\mathrm{op}}$ is a norm not induced by any inner product ($\dim V\ge2$); singular values of $T^{-1}$ are $1/s_j$, $\|T^{-1}\|=1/s_n$; image of the unit sphere is the ellipsoid with semi-axes $s_jf_j$. Review states $\|T\|_{\mathrm{op}}=s_1$ and draws the ellipse. W12#prop-114.

N4. **P** Prop. 115 Eckart-Young is stated as a formula and used, but its proof (a rank-$\le k$ map kills a vector in $\spn(e_1,\dots,e_{k+1})$) is missing. W12#prop-115.

N5. **M** Prop. 116 (if $Te_k=s_kf_k$ in two orthonormal bases with $s_k\ge0$, those are the singular values); singular values of $T^*$, $ST$, $TS$ equal those of $T$ for an isometric $S$; rank-one $A=uv^*$ has single singular value $\|u\|\|v\|$. W12#prop-116, shortcuts l.891.

N6. **M** Shortcuts: $\sum s_j^2=\tr(A^*A)=\sum|a_{ij}|^2$; for $2\times2$, $s_1^2+s_2^2=\sum|a_{ij}|^2$ and $s_1s_2=|\det A|$; use the smaller of $A^*A$, $AA^*$ (the review has this one). W12 shortcuts l.891.

N7. **M** Pseudoinverse from the SVD: $T^\dagger w=\sum_{j\le r}\frac1{s_j}\ip w{f_j}e_j$, $A^\dagger=E\Sigma^\dagger F^*$, agreeing with the geometric definition and giving the least-squares minimum-norm solution. W12#name-pseudoinverse. (D17's solution finds $x_{\min}$ by hand and does not name $A^\dagger$ in the handout.)

## O. Complexification and real normal operators (W13)

O1. **P** Prop. 119(a) in full: for real $\lambda$, $E(\lambda,T_\CC)=E(\lambda,T)_\CC$ and $G(\lambda,T_\CC)=G(\lambda,T)_\CC$, so real and complex eigenspaces have equal dimension (review proves only "same eigenvalue"). W13#thm-tc-spectrum.

O2. **M** Prop. 121: $S\in\LL(V_\CC)$ is $T_\CC$ for some real $T$ iff $\bar S=S$. W13#prop-real-operators.

O3. **M** Def. 57 and Cayley-Hamilton over $\RR$: $\chi_T:=\chi_{T_\CC}$ has real coefficients, degree $\dim V$, and $\chi_T(T)=0$ (review's Cayley-Hamilton is over $\CC$ only). W13#def-charpoly-real, #prop-charpoly-real.

O4. **P** Every real operator has an invariant subspace of dimension 1 or 2; if $T_\CC(u+iv)=(a+bi)(u+iv)$ with $b\ne0$ then $u,v$ are independent, $\spn(u,v)$ is invariant, $\MM(T|_U,(u,v))=\begin{psmallmatrix}a&b\\-b&a\end{psmallmatrix}$ and $\MM(T|_U,(v,u))=\begin{psmallmatrix}a&-b\\b&a\end{psmallmatrix}$; caution that $(v,u)$ need not be orthonormal. Review: one sentence ("each pair shows up as a $2\times2$ block") and D18. W13#thm-real-1-2-invariant, caution l.376, shortcuts l.434.

O5. **M** Complexified inner product $\ip{u_1+iv_1}{u_2+iv_2}_\CC$; Prop. 123: it extends $\ip\cdot\cdot$, an orthonormal basis of $V$ is one of $V_\CC$, $(T_\CC)^*=(T^*)_\CC$, and $T$ is self-adjoint/normal/an isometry iff $T_\CC$ is. W13#def-ip-c, #prop-ip-c.

O6. **M** Prop. 124: a normal operator on a real 2-dimensional inner product space with no real eigenvalue has matrix $\begin{psmallmatrix}a&-b\\b&a\end{psmallmatrix}$ ($b\ne0$) in every orthonormal basis; sign of $b$ flips with orientation; no real eigenvalue $\iff$ not self-adjoint. W13#lem-2x2-normal.

O7. **P** Prop. 125 (for normal $T$ and invariant $U$: $U^\perp$ invariant, $U$ is $T^*$-invariant, $(T|_U)^*=T^*|_U$, restrictions normal) appears only in a worked-problem idea box; Prop. 126 real normal spectral theorem is stated (paragraph and table) without proof; Prop. 127 real isometry canonical form ($\pm1$ and $R_{\theta_j}$, $0<\theta_j<\pi$) appears only in the table and the D19 hint. W13#prop-normal-perp, #thm-real-normal-spectral, #cor-real-isometry.

O8. **M** Rotation shortcuts in $\RR^3$: $\cos\theta=(\tr S-1)/2$; axis from $(S-I)v=0$, mirror normal from $(S+I)v=0$; any orthonormal pair in $q_1^\perp$ gives the $2\times2$ block; skew-symmetric matrices are normal with no nonzero real eigenvalue (caution). W13 shortcuts l.673, caution l.567, longexample l.597.

## P. Determinants (W14)

P1. **M** Multilinear and alternating forms: definitions of $V^{(m)}$ and $V^{(m)}_{\mathrm{alt}}$ (the review uses $\Alt^n(V)$ without defining "alternating"); caution $\alpha(cv_1,cv_2)=c^2\alpha(v_1,v_2)$. W14#def-ladr-9-25, #def-ladr-9-27, caution l.141.

P2. **M** Prop. 128: an alternating form vanishes on dependent lists; $V^{(m)}_{\mathrm{alt}}=\{0\}$ for $m>\dim V$; swapping two slots multiplies by $-1$. W14#prop-ladr-9-28. (Used in the review's determinant proof without statement.)

P3. **M** Permutations and sign by inversions; swapping two entries flips the sign; $\alpha(v_{j_1},\dots,v_{j_m})=\sign(j_1,\dots,j_m)\alpha(v_1,\dots,v_m)$. W14#def-ladr-9-31, #prop-ladr-9-34.

P4. **P** Prop. 129: basis formula $\alpha(v_1,\dots,v_n)=\alpha(e_1,\dots,e_n)\sum_{\sigma}\sign(\sigma)b_{\sigma_1,1}\cdots b_{\sigma_n,n}$ and $\dim V^{(n)}_{\mathrm{alt}}=1$ (asserted in the review, not proved); a nonzero alternating $n$-form detects independence, with the caution that $m<\dim V$ forms do not. W14#thm-ladr-9-36, #cor-ladr-9-39, caution l.381.

P5. **P** Immediate determinants: $\det I=1$, $\det(\lambda T)=\lambda^n\det T$; caution that $\det$ is not linear ($\det(2I)=4$); Ex. 80 determinant straight from the definition. W14 example l.411, #ex-80, caution l.433. (D20 uses $\det(cA)=c^n\det A$ unstated in the handout.)

P6. **M** Determinant of a matrix and Props. 132-133: column characterization (unique alternating form with $\det(e_1,\dots,e_n)=1$), Leibniz formula $\det A=\sum_\sigma\sign(\sigma)A_{\sigma_1,1}\cdots A_{\sigma_n,n}$, explicit $2\times2$ and $3\times3$ formulas, triangular $\Rightarrow$ product of the diagonal. W14#def-ladr-9-43, #thm-ladr-9-46.

P7. **P** Props. 130-131 beyond multiplicativity and invertibility (proved in the review): $\det T^{-1}=(\det T)^{-1}$; $\lambda$ eigenvalue $\iff\det(\lambda I-T)=0$; $\det(R^{-1}TR)=\det T$; $\det T=\det\MM(T,B)$ for every basis. W14#thm-ladr-9-49.

P8. **P** Prop. 134 beyond the eigenvalue product (proved over $\CC$; real case via $T_\CC$ used in worked problem 8): $\det A^{\mathsf T}=\det A$, $\det T'=\det T$, $\det T^*=\overline{\det T}$ (D20 uses the transpose rule); row and column operations (equal rows give 0, swap gives $-1$, scaling a row by $c$ multiplies by $c$, adding a multiple of another row changes nothing; caution l.548). W14#thm-ladr-9-55.

P9. **M** Computing determinants: cofactor expansion along any row or column; block upper-triangular $\det=\prod\det A_q$; row-reduction method; Vandermonde $\det[\beta_j^{k-1}]=\prod_{j<k}(\beta_k-\beta_j)$; $4\times4$ worked example. W14#name-cofactor-expansion, methodbox l.678, example l.688, longexample l.702.

P10. **P** Prop. 135 is stated in one sentence with no proofs: unitary $|\det S|=1$ (real orthogonal $\pm1$), positive $\Rightarrow\det T\ge0$, $|\det T|=\sqrt{\det T^*T}=\prod s_j$, $\vol T(\Omega)=|\det T|\vol\Omega$, Hadamard $|\det A|\le\prod\|v_k\|$ (D20 proves only the equality case); Ex. 81 (orientation and area). W14#thm-ladr-9-60, #ex-81.

P11. **M** Characteristic polynomial $\chi_T(z)=\det(zI-T)$ (the course profile's canonical definition), monic of degree $n$, roots in $\FF$ = eigenvalues, $z^{n-1}$ coefficient $-\tr T$, constant term $(-1)^n\det T$, equal to $\prod(z-\lambda_k)^{d_k}$ over $\CC$, and $\chi_T(T)=0$ over any $\FF$; caution against dividing a row of $zI-A$ by $z-1$. W14#thm-ladr-9-63, caution l.844, shortcuts l.850. The review defines $\chi_T$ only as $\prod(z-\lambda_j)^{d_j}$ over $\CC$ (Section 2.1) yet uses it for real matrices (worked problem 2, D5, D6).

## Q. Proof techniques and set prerequisites (W1)

Q1. **M** Direct, contrapositive and if-and-only-if proofs; induction; double inclusion for sets; image/preimage and the injective/surjective tests; pigeonhole for finite sets of equal size; complex division by the conjugate and repeated squaring; arithmetic in $\FF_2$. W1#prop-1, #prop-2, #def-1, #def-2, #name-pigeonhole-principle, methodboxes l.37-l.176, l.454, l.495. (Low priority, but R14(c) needs an induction argument and R13(c) needs the identity $(S^mb_3)(x)=b_3(x+m)$ by induction.)

---

## Official exam questions: coverage

Practice final (6 questions) and the instructor's review sheet (R1-R15, B1-B4).

| Question | Topic | Skill tested | Review covers? |
|---|---|---|---|
| PF Q1 Recovering a signal | Adjoint, Gram-Schmidt, projection, least squares on $\CC^2\to\CC^3$ | conjugate-transpose adjoint; injectivity; complex Gram-Schmidt (conjugate second slot); $P_Uy$ and distance; least-squares minimizer, normal equations $T^*Tx=T^*y$ | **partial**: adjoint, real Gram-Schmidt and projection present; complex Gram-Schmidt trap (K3) and least squares / normal equations / pseudoinverse (K10) missing |
| PF Q2 Discarding a common offset | Quotient, induced map, dual map, annihilator | basis of $V/U$; well-defined induced isomorphism and its inverse (First Isomorphism Theorem); dual basis; $D$ surjective $\Rightarrow D'$ injective; $\dim U^0$ | **partial**: only $\dim V/U$, $\nul T'=(\range T)^0$, rank of $T'$ and the annihilator dimension formula; missing E1 (quotient basis), D9/E2 (well-definedness, First Isomorphism Theorem), E5 (dual basis), E8 (surjective $\iff$ dual injective) |
| PF Q3 Two blocks, two fields | Null/range, minimal polynomial, Jordan form, $\RR$ vs $\CC$, spectral theorem | is $\RR^4=\nul T\oplus\range T$; $m$ of a block-diagonal matrix = lcm; eigenvalues over each field; Jordan blocks; no inner product makes a non-diagonalizable operator self-adjoint | **partial**: Jordan blocks, $\RR$ vs $\CC$, Prop. 68 and spectral theorem present; lcm rule (G9) and the null/range complement trap (C5) missing; the "any inner product" argument is not made |
| PF Q4 Detecting diagonalizability | Minimal polynomial | $q(T)=0\iff m_T\mid q$ (proof); Prop. 68 with Lagrange polynomials (proof); $T^4=I$ diagonalizable over $\CC$, not over $\RR$ | **partial**: (a),(b) fully proved (B3, Prop. 68); (c) the statement "$T^k=I$ over $\CC$ $\Rightarrow$ diagonalizable" (G15) is absent, though the rotation counterexample is present |
| PF Q5 Reversing a composition | $AB$ vs $BA$, trace | same nonzero eigenvalues (proof); $\tr(AB)=\tr(BA)$ for rectangular $A,B$ (proof); example where $0$ is an eigenvalue of only one | **partial**: (a) stated without proof (F12); (b) idea for square matrices only (I1); (c) only implicit in D2 and the $BA=I_V$ remark |
| PF Q6 Commuting with a self-adjoint operator | Spectral theorem, commutant | orthonormal eigenbasis of a symmetric $3\times3$; $AB=BA\iff B$ preserves eigenspaces; $\dim$ and basis of the commutant; nonzero nilpotent $B$ in the commutant is not diagonalizable | **partial**: (a) present; (b) only $\Rightarrow$ (simultaneous diagonalization step 1); (c) commutant dimension $\sum(\dim E)^2$ missing (L13, C7); (d) follows from Prop. 68 |
| R1 Scalars and subspaces | Subspaces over $\RR$ vs $\CC$ | $\{(z,\bar z)\}$ real subspace, real basis/dimension, not complex; union of two subspaces not a subspace | **partial**: (a),(b) are worked problem 1(b); (c) union criterion (A5) missing |
| R2 Sums, intersections, complements | Dimension of sums | bases of $U,W,U\cap W$; $U+W$ and directness; a complement $L$ of $W$ and $U\cap L$ | **no**: only the definition of direct sum; B6, B7, B8 missing |
| R3 A map in two coordinate systems | Matrix of a linear map | $\MM(T,\mathcal B,\mathcal C)$ with non-standard $\mathcal C$; $\nul T$, $\range T$; coordinates of $T(p)$ and conversion back | **partial**: definition only; method for non-standard codomain basis and coordinates (C6) and null/range method (C4) missing |
| R4 Representative of a coset | Quotient vs orthogonal complement | $\Phi(v+U)=v-P_Uv$ well defined, linear, isomorphism $V/U\to U^\perp$ with inverse; minimum-norm representative; computation in $\RR^3$ | **partial**: quotient, $P_U$, best approximation present; well-definedness method (D9), First Isomorphism Theorem (E2), coset equality (D8), one-normal-vector projection shortcut (K9) missing |
| R5 Evaluation functionals and dual basis | Dual basis, annihilator | Lagrange basis dual to $p\mapsto p(-1),p(0),p(1)$; $p\mapsto p'(0)$ in the dual basis; $U^0$ for $U=\{p(0)=0\}$ | **partial (weak)**: (c) has the annihilator definition and cited dimension formula; (a),(b) need the dual basis and $\psi=\sum\psi(v_j)\varphi_j$ (E5), absent |
| R6 The scalar field matters | Eigenvalues over $\QQ,\RR,\CC$ | eigenvalues and eigenbases of $\begin{psmallmatrix}0&3\\1&0\end{psmallmatrix}$, $\begin{psmallmatrix}0&-2\\2&0\end{psmallmatrix}$ over three fields | **partial**: $\RR$ vs $\CC$ present (rotation caution, worked problem 1(c)); $\QQ$ never treated (A1); $2\times2$ eigenvector shortcut (F8) missing |
| R7 What $m_T$ tells us | Minimal polynomial | eigenvalues, not diagonalizable; $T^{-1}$ as a polynomial; $m_T$ does not fix $\dim V$ (examples in two dimensions) | **partial**: (a),(b) covered (Prop. 68, prop-inv-minpoly); (c) needs $\deg m_T\le\dim V$ over $\RR$ (G5) and the block-diagonal lcm construction (G9) |
| R8 How much does rank determine | Nilpotent Jordan form | block lists for $N^3=0$, $\rank N=3$ on $\CC^6$; $m_N$; $\rank N^2$ separates them | **yes** (nullity counting how-to, worked problem 3(c), R8-style caution); the blocks-to-nullity formula (H10) would make "each possibility occurs" quicker |
| R9 Operator on $M_2(\CC)$ | Eigenbasis, trace, nilpotent | $T(X)=AX+XA$ linear, eigenbasis $E_{ij}$, characteristic polynomial, trace; nilpotent $\Rightarrow$ trace $0$, converse false | **yes** (worked problem 2, prop-tr-det, trace-zero remark); note $\chi_T=\det(zI-T)$ is not defined (P11) |
| R10 A sharp inequality | Cauchy-Schwarz | weighted Cauchy-Schwarz bound with equality cases; constrained minimum | **yes** (B4, D10 and its solution); the general bounding method (J4) is only in a hint |
| R11 Adjoint depends on inner products | Adjoint | $T^*$ from the defining identity with different inner products on domain and codomain; matrices in orthonormal bases; why the plain transpose fails | **partial**: caution and same-weight example present; the two-inner-product case and Gram-matrix formula (L1, M5) missing |
| R12 Commuting self-adjoint operators | Simultaneous diagonalization | $B$ preserves eigenspaces of $A$; joint orthonormal eigenbasis; $AB$ self-adjoint; $A,B\ge0\Rightarrow AB\ge0$ | **yes** (thm-simul-diag with proof, D15) |
| R13 Translation and a Jordan block | Jordan form of $S=I+N$ on $\PP_3$ | binomial basis $b_j$ with $Nb_j=b_{j-1}$; matrix, eigenspace, $m_S$; $S^mb_3$ and $(S^mb_3)(x)=b_3(x+m)$ | **partial**: D9 is the analogous difference-operator problem; powers of a Jordan block via the binomial theorem (H11) and the binomial-basis computation are not in the handout |
| R14 Fibonacci and matrix powers | Companion matrix, $m_A$ | $A$, $A^{-1}$, $m_A$; $A^n=F_nA+F_{n-1}I$; Cassini $F_{n+1}F_{n-1}-F_n^2=(-1)^n$ | **partial**: recurrence diagonalization and polynomial inverse present; reducing $A^n$ modulo $m_A$ (G18), the Fibonacci example (G20) and the determinant/invariant route to Cassini (P7: $\det A^n=(\det A)^n$) missing |
| R15 Three states, two decay rates | Markov chain | stochastic matrix preserves probability vectors; eigenbasis; stationary vector; $p_n$ and even/odd behavior | **partial**: (b),(c) match worked problem 4(b); (a) the preservation lemma (C10) missing |
| B1 Dimension formula | Rank-nullity | proof from an extended basis of $\nul T$ | **yes** (thm-b1, full proof) |
| B2 Null space and rank of $T'$ | Dual map | $T'$ linear, $\nul T'=(\range T)^0$, $\rank T'=\rank T$ | **yes** (thm-b2, full proof) |
| B3 Minimal polynomial properties | Minimal polynomial | $q(T)=0\iff m_T\mid q$; eigenvalues are roots of $m_T$ | **yes** (thm-b3, full proof) |
| B4 Cauchy-Schwarz and triangle | Inner products | both inequalities with all equality cases including zero vectors | **yes** (thm-b4, full proof) |

Official questions not fully covered: 17 of 25 (PF Q1-Q6; R1-R7, R11, R13, R14, R15). Fully covered: R8, R9, R10, R12, B1-B4.

## Counts

- Missing items (**M**): 99
- Partially covered items (**P**): 64
- Official exam questions not fully covered: 17 (of 25: practice final Q1-Q6, review sheet R1-R15, B1-B4)
