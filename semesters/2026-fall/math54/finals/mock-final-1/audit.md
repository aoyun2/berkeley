# Math 54 mock finals 1--4

This note covers all four mock finals (`mock-final-1` to `mock-final-4`, `exam.tex` and `solutions.tex` in each).

## Hard-end revision (2026-12-11)

Model: the instructor's practice final in `finals/practice-final/` (9 questions; Question 1 is a True/False block; one final-answer strip per question; topic order row reduction, diagonalizing a transformation, projection, change of basis, SVD, undetermined coefficients, a system IVP, Fourier series). Each mock keeps that format, length and topic order. Scope follows `final-review/audit.md`: Lay through orthogonality, symmetric matrices and the SVD; Nagle 4.2--4.5, 9.1, 9.4--9.6 and 10.3. Defective systems, the matrix exponential, half-range series (10.4) and uniform convergence are out of scope and are no longer asked.

Each question now needs a choice of method, a combination of at least two ideas, or an edge case. Each solution opens with what to notice (`\idea`), works every step, adds a `caution` box with the tempting wrong approach and why it fails, and ends with a check.

### Replaced as too easy, out of scope, or repeating the final-review True/False list

Mock 1 (everything except T/F (e)):
- T/F (a) $AB=-BA$, (c) unique least squares for $m>n$, (d) orthogonal implies diagonalizable: repeated final-review T/F items. Replaced by $\Col A=\Nul A\Rightarrow n$ even; $\rank(A-I)=2$ with char. poly. $(\lambda-1)^2(\lambda-2)^2$; least squares with $\vv b\perp\Col A$.
- T/F (b) injective $T$ preserves independence: routine. Replaced by symmetric $A^3=0\Rightarrow A=0$.
- T/F (f) Fourier sine series on $[0,\pi]$: half-range series (Nagle 10.4) is outside the final. Replaced by an odd periodic function's series at $x=\pi$.
- Q2 plain $3\times 5$ row reduction: replaced by a two-parameter consistency problem ($a$, $h$) with onto/one-to-one, $\Col A$ as a plane, and the parametric solution.
- Q3 upper-triangular $T$ on $P_2$ with distinct eigenvalues: replaced by $T_c(p)=p(1-t)+c\,p'$, repeated eigenvalue, diagonalizable only for $c=0$.
- Q4 least-squares line and one-vector projection: replaced by least squares with dependent columns (line of solutions, shortest solution).
- Q5 $3\times 2$ SVD with distinct singular values: became Q6 slot; replaced by an SVD with a repeated singular value $9,9$ and a zero singular value.
- Q5 slot is now change of coordinates between the shifted bases $\{1,t\mp1,(t\mp1)^2\}$ of $P_2$ (Taylor-coefficient shortcut, fixed vectors).
- Q6 repeated-root IVP and one resonant particular solution; Q7 trial forms: replaced by Q7 complex-root resonance $e^t\sin 2t$ with an IVP and a trial form where $e^t$ alone is not resonant.
- Q8 $2\times 2$ spiral IVP: replaced by a coupled $3\times 3$ system (eigenvalues $-1$, $1\pm 2i$) with the decaying line and the plane $x_1+x_2-4x_3=0$ of solutions that decay as $t\to-\infty$.
- Q9 triangle wave: replaced by $f=0$ on $(-\pi,0)$, $x^2$ on $[0,\pi]$ (both $a_n$ and $b_n$, a jump at $\pi$, $\sum 1/n^2$ and $\sum(-1)^{n+1}/n^2$ from two points).

Mock 2:
- T/F (a) $A^2=B^2$, (b) idempotent eigenvalues, (d) trace--determinant decay, (f) continuous series at $\pm\pi$: repeated final-review items; (e) linearity of $L$: routine. Replaced by $\det A<0\Rightarrow$ diagonalizable; $A+B$ diagonalizable (false); $b>0$, $c\ge0$ decay (false at $c=0$); nonconstant periodic solution $\Rightarrow$ all periodic; half-wave symmetry kills even harmonics. Kept (c).
- Q2: kept (a), (b); added (c) consistency plane for $k=-1$ and the parametric solution for $k=2$.
- Q3 routine change of basis and $PCP^{-1}$: replaced by a transformation given in a basis (standard matrix, $C=[T]_{\mathcal B}$ read off, $A^8=16I$, $A^m$ scalar iff $4\mid m$).
- Q4: kept (a), (b); added (c) least squares from $R\hat{\vv x}=Q^{\mathsf T}\vv y$.
- Q5: kept (a); (b) now also asks for $M$ itself and $\Nul M^{\mathsf T}$ (trap: rows of $V^{\mathsf T}$).
- Q6 homogeneous IVP (routine): replaced by recovering $b,c,g$ from three solutions plus an asymptotic condition; the old resonant part is kept as (c).
- Q7: kept (a); old (b) spiral for $\bigl[\begin{smallmatrix}1&2\\-2&1\end{smallmatrix}\bigr]$ replaced by the companion system of $y''+2y'+5y=0$ (compare with the scalar method, rotation direction). Exam direction field redrawn for the new matrix.
- Q8 kept. Q9 kept; added (d) $g(x)=f(x)+f(-x)$ with a removable discontinuity at $0$.

Mock 3:
- T/F (a) $BA$ singular, (b) same characteristic polynomial: repeated final-review items; (d) positive definite invertible: routine; (g) real exponential solution: repeats practice final 1(f); (h) odd function has no cosines: routine; (f) Wronskian of arbitrary functions: close to practice final 1(e). Replaced by $A^{\mathsf T}A$ singular for $m<n$; eigenvalue $2+i$ of a $3\times3$ matrix; "for some $\vv b$" vs "for every $\vv c$"; $t^2,t^3$ cannot both solve one equation; $\tr A<0$ does not force decay; $|\sin x|$ has only even cosines. Kept (c), (e).
- Q3 routine change of basis and $PCP^{-1}$: replaced by diagonalization with eigenvalue $4$ of multiplicity two and a positive square root $B=\frac13(A+2I)$.
- Q4: kept (a); old (b) least-squares line (routine) replaced by the distance from $t^3$ to $P_2$ ($2\sqrt{14}/35$).
- Q5 kept. Q6: kept (a), (b); added (c) steady state and amplitude $5$. Q7: kept (a), (b); added (c) decaying and straight-line initial vectors. Q8: kept (a), (b); added (c) parameter $\alpha$ (decay iff $\alpha>-\frac12$, spiral iff $\alpha>0$); solution figure of the spiral added. Q9: kept (a)--(c); added (d) $g(x)=f(x)+f(x-\pi)$.

Mock 4:
- T/F (a) idempotent invertible, (b) $AB$ invertible, (c) spanning implies diagonalizable: routine; (h) midpoint at a jump: routine; (j) point changes do not change coefficients: repeats a final-review item. Replaced by $A^2=0\Rightarrow I+A$ invertible; $\lambda\mu$ eigenvalue of $AB$ (false); $I-2P$ orthogonal; bounded vs decaying (false); $x^2$ series at $\pi$. Kept (d)--(g), (i).
- Q2: kept (a), (c); old (b) block-triangular determinant (two $2\times2$ determinants) replaced by $\det(2I+J)=112$ for the $5\times5$ matrix.
- Q3, Q4, Q5, Q9 kept (Q9 solution adds the even/odd split shortcut).
- Q6 $L(y)=y''-2y'$ (routine): replaced by $y''+4y=8\cos^2t$ (hidden resonance), an unbounded IVP solution, and the boundedness condition $\omega\neq\pm1$ for $\cos^2(\omega t)$.
- Q7: kept (a), (b); added (c) first crossing of the $x_1$-axis at $t_1=\frac13\arctan\frac12$, point $\approx(1.97,0)$; solution figure added.
- Q8: kept (a), (c); old (b) matrix exponential $e^{At}=X(t)X(0)^{-1}$ (Nagle 9.8, outside the final) replaced by the IVP through $X(0)\vv c=\vv x(0)$ and the bounded initial vectors of the saddle; solution figure added.

No question repeats another mock's question or the practice final's.

### Verification

- Every answer was recomputed with sympy/numpy (scripts in the session scratchpad, `m1.py`, `m2.py`, `m34.py`): RREF and consistency conditions, characteristic polynomials, eigenvectors and ranks, change-of-coordinates matrices, least-squares and minimum-norm solutions, every SVD ($U\Sigma V^{\mathsf T}=A$, orthogonality), every ODE particular solution by substitution and every IVP by `dsolve`, every system solution by $\vv x'-A\vv x=\vv 0$, Fourier coefficients by symbolic integration and the point values by 3000--4000-term partial sums, and the True/False counterexamples ($|\sin x|$ coefficients numerically).
- `python3 -B scripts/ink_figures.py` on all eight files (one build at a time): all built.
- `python3 -B scripts/check_handout.py` on the eight files: 0 findings.
- Pages inspected at 55--70 dpi; every new or changed figure inspected at 160--240 dpi (mock 1 Q9 partial sums, mock 2 Q7 companion spiral, mock 3 Q8 spiral, mock 4 Q7 crossing and Q8 saddle). Fixed: a figure label on an arrow (mock 3), a saddle drawing whose curves hugged the stable line (mock 4), trajectories too small for the field (mock 2), and a caption that claimed $S_3(\pi)=\pi^2/2$ (mock 1).

### Not checked

- The exam figures of mock 3 Q8 and mock 4 Q7 direction fields are unchanged from the earlier version.
