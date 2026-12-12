# Mock Final 2 audit
## Changes (2026-12-11)
- Reordered to the practice-final slot order. Old Q1 -> Q2, old Q2 -> Q6, old Q3 -> Q4, old Q4 -> Q1, old Q5 -> Q3, old Q6 replaced.
- Q1 (An inner product with a cross term, 16): kept (a),(b),(d); replaced the easy part "T symmetric is W-self-adjoint" by: find every inner product making K self-adjoint (G = [[a,-a],[-a,c]], c>a). Added W-projection of e1 onto span(e2). Figure kept, caption rewritten.
- Q2 (Right inverses, 14): kept (a),(b),(d); eigenvalue part folded into (b); new (c): all right inverses are S + L(W, null T), and each complement of null T is the range of exactly one; (d) asks for that right inverse for span(1,x^2).
- Q3 (Ranks of powers, 16): kept (a)-(c); new (d): Jordan type of N^2 is (2,2,1,1,1) in both cases.
- Q4 (Splitting by coprime factors, 20): kept (a)-(c); old (d) (T^4 = I on R^3) replaced because the practice final already uses T^4 = I; new (d) T^3 = I on R^n, n - dim E(1,T) even.
- Q5 new (replaces old Q6 "A projection with a weighted inner product", too easy and overlapping final-review R10): which idempotents are orthogonal projections (self-adjoint/normal/norm-reducing), PQ orthogonal projection iff PQ = QP.
- Q6 (A symmetric random walk, 20): kept; (b) strengthened to complex eigenvalues; (d) now proves the 2^{-n} bound for every p with entries summing to 1; caution gives a non-symmetric counterexample (verified).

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
