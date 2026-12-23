# Packet Audit: MATH 110 Week 13 — Complexification; normal operators on a real space (`2026-11-23-complexification-real-normal`)

- **Scope:** Week 13 (Notes Ch. 23–24, HW13; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF for Ch. 23–24 was **not present** in `c:\Users\aaron\OneDrive\Documents\Textbooks\` (only `math 110.pdf` = Axler *Linear Algebra Done Right*, 4th ed. was present). Accordingly, no unverified Notes definition/proposition numbers (`Def. 55+` or `Prop. 117+`) were invented; LADR 4e numbering (`LADR 7.31`, `LADR 7.56`) is cited where directly verified in `math 110.pdf`, and core theorems use descriptive titles.
- **Objectives:**
  1. Define and compute with the complexification $V_{\CC}=V\oplus iV$, conjugation $\overline{u+iv}=u-iv$, and complexified linear map $T_{\CC}(u+iv)=Tu+iTv$.
  2. Prove $\dim_{\CC}V_{\CC}=\dim_{\RR}V$, $\MM(T_{\CC},B)=\MM(T,B)$, conjugate-pair symmetry of non-real eigenvalues, and $m_{T_{\CC}}=m_T$.
  3. Guarantee a $1$- or $2$-dimensional $T$-invariant real subspace for every operator on a finite-dimensional real space (and deduce existence of a real eigenvalue in odd dimension).
  4. Complexify a real inner product $\ip{\cdot}{\cdot}_{\CC}$, verify $(T_{\CC})^*=(T^*)_{\CC}$, and prove that complexification preserves self-adjointness, normality, and isometries.
  5. Prove and apply the Real Normal Spectral Theorem (block-diagonal orthonormal basis of $1\times 1$ real blocks and $2\times 2$ blocks $\begin{psmallmatrix}a_j&-b_j\\b_j&a_j\end{psmallmatrix}$) and the canonical block form of real orthogonal operators ($\pm 1$ and $R_{\theta_j}$).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-complexification`..`thm-tc-spectrum`), Concrete complexifications & non-normal $2\times 2$ examples -> `HW13 P1`, `HW13 P2`.
  - Objective 3: Subsection 2.1 (`thm-real-1-2-invariant`, `cor-odd-real-eig`), Figure 1 -> `HW13 P1`, `HW13 P4`.
  - Objective 4: Subsection 2.2 (`def-ip-c`, `prop-ip-c`) -> `HW13 P3`, `HW13 P8`.
  - Objective 5: Subsection 2.2 (`lem-2x2-normal`, `prop-normal-perp`, `thm-real-normal-spectral`, `cor-real-isometry`), Worked $3\times 3$ block-diagonalization, Figure 2 -> `HW13 P5`, `HW13 P6`, `HW13 P7`.
- **Prerequisites & Terminology:** Relies on Weeks 2–12 (`(T1)`–`(T11)`): direct sums, matrices, minimal polynomials, generalized eigenspaces, real/complex inner products, Gram--Schmidt, adjoints, Complex & Real Spectral Theorems, isometries, and trace. New terms: complexification ($V_{\CC}$, $T_{\CC}$, $\ip{\cdot}{\cdot}_{\CC}$), complex conjugate $\overline{w}$, skew-adjoint operator ($T^*=-T$, introduced in `HW13 P6`), rotoreflection.
- **Provenance & Publication:** `HW13 P1`–`P8` are author-constructed/standard Math 110 problems aligned with Ch. 23–24 and LADR Ch. 7B/7D (`publish_solutions` policy for MATH 110 allows homework solutions per `handout-standard.md` §5b; `math110/index.html` links both Handout and Solutions).
- **Acceptance Record (2026-11-30):**
  - Mathematical checks: All matrix spectra, eigenvectors, orthogonality checks, and block diagonalizations verified in Python/SymPy (`A = [[4,-5],[2,-2]]`, `M = [[1,-1,2],[1,1,-2],[-2,2,1]]`, `N = [[0,3,4],[5,0,0],[0,4,-3]]`, `O = (1/9)[[4,1,8],[7,4,-4],[-4,8,1]]`).
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull hboxes, `0` undefined refs); PyMuPDF page-break check `0` hits; 240 DPI visual verification of Figs. 1–2 (`inkdot` markers, non-overlapping block annotations).
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure after `thm-tc-spectrum` illustrating complexification $V_{\CC}=V\oplus iV$, conjugation reflection $u+iv\mapsto u-iv$, and conjugate-pair action $T_{\CC}(\overline{w})=\overline{T_{\CC}w}$ pairing $(\lambda,w)$ with $(\overline{\lambda},\overline{w})$ (strokes $\ge 0.5\text{pt}$, `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `inkdot`, `\footnotesize` labels).
  - Section 0 prose & solutions pass: Kept 1 illuminating `qbox` (§2.1) closed cleanly with `\revisit` and replaced the §2.2 `qbox` and rhetorical `Why?` prompt with direct motivating prose; removed exclamation mark in §2.1 example; bumped `figaxis` to `0.55pt`; smoothed all mid-sentence display splits in `handout.tex` and `solutions.tex` into fluent full-sentence `\begin{steps}` derivations with SymPy-verified sanity checks.
  - Rebuilt both `handout.tex` and `solutions.tex` with two-pass `pdflatex` (`0` overfull), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

- `verify_all` was already clean. The longest figure-free stretch is four pages, so no figure was added.
- Broke the $\RR^2$/$\RR^3$ orthogonal classification into short paragraphs. Theorem statements and computed numbers are unchanged.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Needspace before two proofs so step 2 does not start a page alone.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- The orientation note on swapping basis vectors is ordinary text instead of a caution.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Refinement pass (2026-12-11)

- The course notes for this week are now available (`Math110_Fall2026_LectureNotes_4Sept2026_pdf.txt`, Defs.~55--57, Props.~117--127). Result titles now carry those numbers; this replaces the earlier note that the numbers were unavailable.
- Coverage added from the notes: Prop.~120's $E(\lambda,T_\CC)=E(\lambda,T)_\CC$ and $G(\lambda,T_\CC)=G(\lambda,T)_\CC$ (statement and proof); Prop.~121 (an operator on $V_\CC$ is a complexification iff it commutes with conjugation), with proof; Def.~57 (characteristic polynomial of a real operator) and a proposition that it is real, has degree $\dim V$ and satisfies Cayley--Hamilton, with an example; Prop.~124's "not self-adjoint" form of the hypothesis and its converse; Prop.~125's $T^*$-invariance of $U$ and $(T|_U)^*=(T^*)|_U$.
- Nickname citations ("Prop.~Dimension", "Theorem~Spectrum(a)", "Lemma~$2\times2$ normal", "Props.--Theorem") replaced by full result names with labelled parts (46 occurrences in handout and solutions). Undefined "irreducible" and figure label "$L_k$"/"$L_1$" removed; preview narration rewritten; justification added that $M|_{q_1^\perp}$ has no real eigenvalue in the $3\times3$ example. Solutions: P2 linked to a nonexistent "Block diagonal matrices" fact; now Prop.~68.
- Verified with numpy: $M$ normal, $Q^{\mathsf T}MQ$, eigenvalues $1,1\pm3i$; $N$ and $O$ block forms; $A^2-2A+5I=0$ for the new example.
- Build (2026-12-11): `python3 -B scripts/ink_figures.py` on the handout (pdflatex twice for solutions and plain packets), one build at a time; 0 overfull boxes in solutions; `python3 -B scripts/check_handout.py` 0 findings (terms-block-stale left for the lead). Pages rendered at 60 dpi and inspected; no collisions or cut-offs found on the changed pages.

## Headings and Motivation boxes aligned to the references (2026-12-11)

- Aaron's ruling: a Motivation box is one to three plain sentences on what we want to do and why (no worked numbers, no puzzle). Every existing box was rewritten that way, and each large subsection was split at its natural topics, with a topic-noun heading (3Blue1Brown/LADR names, `standards/reference-style.md` R-H1, R-H2) and its own box. The worked case that used to sit inside a box now follows it in the text; each section links back to its box with `\qlink` where the new idea meets the need. No theorem, proof, example, figure or exercise was removed.
- The "settles/resolves \qlink{...}" closers were rewritten as plain statements of what the result gives. Prose tells removed: em dashes, "Clearly", "simply", "acts as"; bold-label steps in the solutions turned into ordinary sentences (part letters (a), (b) kept).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings; `python -B scripts/terms.py`; `python -B scripts/check_prose.py` (rates line below). Built with `bash /tmp/wt/build.sh` (ink_figures.py for the handout, pdflatex twice for the solutions).
- Not done in this pass: the voice of the exposition and proofs is still far from the 3Blue1Brown rates in dossier 7.7 ("you" about 0 per 1000 against 10–25; questions about 0 against 3–8), and the solutions still open with `\idea` (the method) and not with the answer sentence of R-S3. The independent cold read required by the brief was not run by a separate reader (the rewriting agent could not start one); it was done by the same agent.


## Reference-alignment pass (2026-12-12)

- Rewrote all four Motivation boxes; the eigenvalue and invariant-subspace sections now open on the running matrix $A$ (eigenvalues $1\pm2i$, checked) and a rotation of $\RR^3$ instead of stating the result; removed "this is what ..." (significance tell); "keeps no line fixed" -> "sends no line into itself".

Commands: `python -B scripts/check_prose.py handout.tex solutions.tex` (rates below; remaining candidates are proof-step cadence, triads that list real items, and cautions that correct a misconception students hold, kept per prose-tells item 1); `python -B scripts/check_handout.py <folder>`; term block regenerated for this repo's math110 files only (`terms_core.expected('math110')`), `python -B scripts/terms.py --check`: no math110 findings; built with `bash /tmp/wt/build.sh` (handout via `ink_figures.py`, solutions twice with pdflatex).

Rates. The voice rates stay below dossier 7.7 for Math 110 ("you" 10-25, questions 3-8, contractions 8-20 per 1000): most prose words in this packet are proof steps, method steps and solutions in the house proof format, which 3Blue1Brown (no proofs) does not cover (dossier 7.1: the house standard governs there). The Economy rule of the brief (targeted edits, no retyping) kept the rewrite to the Motivation boxes, openings, labels and answers; raising "you" to 10 per 1000 would mean rewriting most paragraphs.

Rates before -> after: handout 5506 words: we 2.0, you 0.0 -> 5625: we 2.0, you 0.2; solutions unchanged.

Build: handout and solutions built, rc=0; pages viewed at 30--40 dpi. check_handout: 0 findings (the orthonormal-basis step now uses a display). Not verified: none of the existing proofs were re-derived in this pass; only changed statements were checked.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). Corrected two errors found with sympy: P5 printed N q_3 = (-2,5,-14)/3 (now (2,5,-14)/3) and an expansion of chi_N whose first terms did not give the stated cubic (now z*z(z+3) + 5(-3(z+3)-16)). P7 and P1 rechecked. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.

## 2026-12-17: story rewrite (complexification, real normal operators, real isometries)

- **Structure.** Five sections, each opening with its main idea in notation: Complexification (space, operator), Eigenvalues of the complexification (with Prop. 121 and Def. 57 as subsections), Invariant subspaces of real operators, Normal operators on a real inner product space (complexified inner product, Prop. 124, Prop. 125, Prop. 126), Isometries of a real inner product space (Prop. 127, new "Isometries of R^3" proposition `name-isometries-r3`). The story starts from the matrix A = sqrt5 R_theta (no real eigenvalue, eigenvalues 1 +- 2i over C) and follows the proof of the real spectral theorem (Prop. 102), replacing each of its three steps for normal operators. All `thmidea` boxes folded into prose before the statements.
- **Added.** Derivation of the scalar-multiplication rule and of T_C from C-linearity; the associativity axiom check; conjugation properties with proof; spanning half of the conjugate-basis argument (Prop. 122); orthogonality of the eigenvectors in Prop. 124(b); eigenvalue/multiplicity and uniqueness clause of Prop. 126 with proof; caution on the sign of b under reordering; the plane is independent of the eigenvector multiple; R^2 classification without determinants and an R^3 classification by dim E(1,S) (3x3 determinants are next week, so the old `det O = +1` argument was replaced); new figure (C/sqrt2 is the rotation by pi/4 in the coordinates of (v,u): circle vs. ellipse).
- **Exercises.** The actual HW13 Problems 1--4 (lecture-notes homework PDF; Problems 5--8 are determinant problems and belong to the determinant week) are now P1--P4 with targets `prob-HW13-P1..P4`. The eight earlier author problems are kept as O1--O8 (`prob-O1..O8`); old P2(c) was the same statement as HW13 P2 and is merged into P2. The ids `prob-HW13-P5..P8` were dropped: only this packet's solutions linked to them, and keeping them on author problems would point a future `HW13-P5` link at the wrong problem. HW13 P1--P2 restate notes Props. 117--119, which the handout proves because the rest of the week uses them. Hints kept only for O4, O5, O8.
- **Removed from the text.** The old skew-symmetric caution (it stated O6(a)); replaced by a caution on M having no eigenbasis. "Irreducible" in T3, "yields", "tag", label `P_1`, the shaded background of the conjugation figure.
- **Solutions.** Rewritten as walkthroughs, answer at the end of each part; O5 finds m_N from the orbit of e_2 (no 3x3 determinant); O7 classifies by dim null(O - I) and the trace.
- **Verification.** sympy/numpy (scratch `check.py`, `fig.py`): A, C, M, N, O, J eigen-data; C u = u - v, C v = u + v; CC^T and C^TC; Q^T M Q, Q^T N Q, Q^T O Q; N^3 e_2 = -3N^2e_2 + 15Ne_2 + 125e_2 and det[e_2,Ne_2,N^2e_2] = 100; ellipse points (cos t + 2 sin t, sin t) on the ellipse with semi-axes 1+sqrt2 and sqrt2-1 rotated by 22.5 deg.
- **Build/checks.** `python -B scripts/ink_figures.py .../handout.tex` (5 inked figures); solutions `pdflatex` twice, 0 overfull; `python -B scripts/verify_all.py <packet>`: 0 findings; `python -B scripts/terms.py --check`: 0 findings (term block regenerated for this file only). Pages viewed at 100 dpi, changed figures at 240 dpi.
- **Rubric (author cold read; independent critic pending).** 1 Story PASS; 2 Picture/idea/proof PASS; 3 Language PASS (check_prose candidates are proof-step cadence and repeated math phrases); 4 Complete PASS; 5 Layout PASS; 6 Automated gate PASS.

## 2026-12-17 (round 2): critic fixes and core-idea leads

- **Core idea first.** Each section now opens with the course's own reason: a real operator may have no eigenvalue, so extend it to V_C where it has one and bring the information back (Section 2); T_C keeps the algebraic information of T (Section 3); a non-real eigenvalue of T_C gives back an invariant plane (Section 4); T normal => T_C normal => orthonormal eigenbasis of T_C, whose conjugate pairs give the 2x2 blocks (Section 5); S_C is an isometry, so its eigenvalues have |lambda| = 1, forcing the blocks +-1 and R_theta (Section 6, now the notes' proof of Prop. 127). "Shear" removed (the matrix is written).
- **Examples changed so no exercise is worked in the text.** Running matrix A = [[1,-4],[1,1]] (not of P4's form; eigenvector (2i,1)^T derived from the second row where it first appears); the 2x2 example C is replaced by a 3x3 non-normal C = [[1,-2,-1],[1,2,1],[-1,0,1]] with an invariant plane inside R^3 (m_C from the orbit of e_2, real eigenvector (1,0,-1), w = (i,1,-1)); the 3x3 normal example is now M = I + K with K(1,2,2)^T = 0 and Q = (1/3)[[1,2,2],[2,-2,1],[2,1,-2]], which does not block-diagonalize N (O5) or O (O7).
- **Figures.** Figure 1 redrawn for the new A. The orbit figure now answers "what does A do to the plane": p_k = (A/sqrt5)^k v, coordinates (cos k theta, sin k theta), image under (x,y) -> xv+yu = (2x,y) is the ellipse x1^2/4 + x2^2 = 1 (stated and shown, with the map drawn between the panels; all drawn points labelled). Block figure redrawn: panel (a) is Q^T M Q at full size with the blocks on the diagonal and labels in place; panel (b) labels q_1 and shows two vectors of q_1^perp turned by the same theta (why any orthonormal basis gives the same block).
- **Restored.** V_C = V (+) iV in Prop. 117 with proof; negating e_2 in Prop. 124 (conjugation by diag(1,-1)); rotation vs reflection of R^2 by det S = +-1 with eigenvalues e^{+-i theta} (plus a shortcut); skew-symmetric caution with a direct proof; T1 justification; T3 "m_T splits over C" with the Fundamental Theorem of Algebra link.
- **Other critic items.** Proposition 123 step 3 now shows the computation (via the factor i, not O3's route); U_C identified as the complexification of U before it is used; walls split (Section 3 opening, Section 5 opening, 5.3 prelude, Theorem 126 eigenvalue step, M example step 2); pronoun and positional references removed; metaphors removed ("copies", "stands for a copy", "split off", "halve"); exercise labels explained in one line; T9 link named; solutions P3(a)(b), O1(a), O6(b) reason-first with the answer at the end; O4 wording fixed; O5 independence shown without a 3x3 determinant.
- **Verification.** sympy: new A (eigenvectors, A^2 - 2A + 5I = 0, Au = u - 2v, Av = 2u + v, AA^T != A^TA); C (charpoly (x-2)(x^2-2x+2), e_2 orbit relation, w, x, Cu = u - v, Cv = u + v, P^{-1}CP, CC^T, C^TC); M (normal, MM^T, Q^T Q = I, Q^T M Q, Mq_2, Mq_3); Q^T N Q not block diagonal; p_k coordinates.
- **Checks.** `ink_figures.py` (5 figures), solutions pdflatex x2; `verify_all.py` on the packet: 0 findings; `check_handout.py`: 0 findings; `terms.py --check`: 0 findings. All pages viewed at 100 dpi, the three redrawn figures at 240 dpi.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
