# Mock Final 1 audit
## Changes (2026-12-11)
- Q1 (Polynomials as vectors, 16): kept; added the maximum of p'(1) over unit p (Cauchy-Schwarz, answer 2*sqrt6) and D*(x^2)=x with the matrix of D* in 1,x,x^2 vs M(D)^T.
- Q2 (Passing to a quotient, 14): kept (a) quotient operator + U^0 T'-invariant and (d) counterexample; replaced the easy divisibility-only part by m_T | m_{T|U} m_{T/U} and the new theorem (c): T|U and T/U diagonalizable with no common eigenvalue => T diagonalizable. Old (b) annihilator part folded into (a).
- Q3 (One eigenvalue, two block sizes, 16): kept; (d) now also asks for S with S^2 = A (S = sqrt2(I + N/4 - N^2/32)).
- Q4 (A symmetric matrix and its quadratic form, 20): kept (a),(b); added to (c) the min-max statement for every plane W (dimension count), and to (d) all four self-adjoint square roots of A+2I.
- Q5 replaced (too easy): old "A dual map and its fibers" -> "Writing a functional in terms of others" (same topic, dual maps): span criterion via range T' = (null T)^0, independence <=> surjectivity, Simpson's rule on P_3.
- Q6 (A singular matrix and its least-squares solutions, 20): kept (a)-(c); added (d) all isometries S with A = S sqrt(A^T A) (exactly two; zero singular value).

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
