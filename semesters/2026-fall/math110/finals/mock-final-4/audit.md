# Mock Final 4 audit
## Changes (2026-12-11)
- Q1 replaces old Q4 "Recovering a map from inner products" (P_1, too easy, overlapping Mock 1): P_2 with the integral on [0,1], Riesz vector 30x^2-24x+3, max |p(1)| = 3, projection onto null(phi), minimum-norm interpolant 5x^2-5x+1 (norm 1/sqrt6).
- Q2 (Duals of a quotient and of a subspace, 14): kept; (d) adds deciding which of two integral functionals lie in U^0. Figure kept, caption rewritten.
- Q3 replaces old Q1 "Diagonalization over different fields" (2x2, too easy): real 4x4 with minimal polynomial (z^2+1)^2: T^{-1} as polynomial, Jordan form of T_C, Jordan form of T^2, no invariant complement, never normal.
- Q4 replaces old Q5 "A recurrence with repeated root" (too easy) with companion-matrix theory; the old recurrence (a_n = (n+1)2^n) is kept as part (d).
- Q5 (Translation on cubic polynomials, 14): kept old Q3 parts; new (d) every S-invariant subspace of P_3 is some P_k.
- Q6 replaces old Q6 "Commuting with a projection" (repeats the practice final's commutant question): rotation of R^3 (axis, angle pi/3), all four isometric square roots, Cayley transform.

## Format (all four mocks)

- Matched to the instructor's December 2 practice final (`../practice-final/`): same instruction box, six questions, points 16, 14, 16, 20, 14, 20 in that order, no per-part points, no cover score table or per-page footers. Slot kinds follow the practice final: Q1 inner-product computation, Q2 quotient/duality proof, Q3 structure computation with traps, Q4 multi-part theory proof (20), Q5 short proofs with a counterexample (14), Q6 spectral/SVD computation with a proof (20).
- Titles name the setting, not the method (practice-final style).
- Solutions: `\idea` first (how to find the argument), then per-part numbered steps, a `caution` beside the step for each tempting wrong approach (mechanism shown on the concrete case), every cited result an `\xlink` to its weekly-handout target with its name. `\nul`/`\range` throughout.
- Scope: weeks 1-14 packets (vector spaces through determinants, spectral theory, SVD, complexification).
- No question repeats the practice final or another mock (checked topic by topic: practice = complex least squares, quotient by constants + dual basis, R vs C Jordan, diagonalizability criterion with T^4=I, AB vs BA, commutant of a symmetric matrix).

## Verification (2026-12-11)

- Every computed number checked with sympy (scratch scripts `m1.py`-`m4.py`, `m3q6.py`, `cex.py` in the session scratchpad): Gram-Schmidt bases, Riesz vectors, adjoint matrices, Jordan forms and chains, A^n formulas (checked n=0..5), square roots, spectral projections, SVD factors, least-squares solutions, isometry square roots, Cayley transform.
- `python3 -B scripts/check_handout.py` on exam.tex and solutions.tex of all four mocks: 0 findings.
- Question numbering and point totals checked with the `check_finals.py` math110 regexes (6 questions, 100 points, matching solution headings). `check_finals.py` itself stops earlier on an unrelated cs61a link error.
- Built: exams with figures via `scripts/ink_figures.py`; solutions with pdflatex twice (`TEXINPUTS=.:templates//:`), 0 overfull boxes. Every page viewed at 70 dpi; the changed ink figure (mock 3 chain) at 240 dpi.
