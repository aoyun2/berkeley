# Mock Final 3 audit
## Changes (2026-12-11)
- Q1 (A commutator operator on 2x2 matrices, 16): kept (a),(b),(d); added (c) trace inner product: T self-adjoint, closest matrix in null T to E12 is J/2, distance 1/sqrt2.
- Q2 (Annihilators of sums and intersections, 14): kept (a)-(c); old (d) (difference map on R^4) replaced because it repeats practice-final Q2; new (d) (U1+U2)^0 and (U1 cap U2)^0. Figure kept, caption rewritten.
- Q3 (A coupled recurrence, 16): kept; new (d) growth classification of A^n u0. The Jordan-chain figure was in the exam and showed the answer to (a); moved to the solutions after (a).
- Q4 new (replaces old Q3 "Complex weighted inner products and adjoints", which duplicated Mock 2's weighted adjoint question): normal iff T* = p(T), E(lambda,T) = E(conj lambda,T*), commuting with T => commuting with T*, normal + T^2 = T^3 => orthogonal projection, with counterexamples.
- Q5 new (replaces old Q6 rectangular SVD, too easy and overlapping Mock 1): singular values of T*, |det T| = product of singular values, s_n <= |lambda| <= s_1, golden-ratio example.
- Q6 (Two commuting symmetric matrices, 20): kept; added to (d) whether B is a polynomial in A (no) and A in B (q(z) = 9 - (z-1)(z-10)/18). Corrected the old key: it displayed AB with wrong entries (now [[14,22,-16],[22,41,-38],[-16,-38,44]], checked).
- Old key had a duplicated subsection heading; removed.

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
