# Packet Audit: MATH 54 Week 11 — Symmetric Matrices, SVD, and Second-Order ODEs (`2026-11-02-symmetric-svd-second-order`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (17 pp.), `solutions.pdf` (3 pp.).
  - Textbook & homework coverage: **Lay Sections 7.1, 7.4** and **Nagle Sections 4.2–4.3**; HW10 (`Lay 7.1`: #4, 6, 11, 18, 22, 23, 24, 25, 28, 30, 32; `Lay 7.4`: #1, 3, 7, 9, 14; `Nagle 4.2`: #1, 9, 14, 20, 21, 28, 30, 31) and HW11 (`Nagle 4.3`: #3, 8, 15, 17, 24, 25, 28, 31(a,b,d), 34). Full `\begin{steps}` solutions for `P1`–`P11` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Orthogonally diagonalize symmetric matrices $A=PDP^{\mathsf T}$ (`thm-lay-7-1`–`thm-lay-7-3`, `ex-repeated-sym`, Figure 1, `P1`, `P2`, `P3`).
  2. Construct full and reduced Singular Value Decompositions $A=U\Sigma V^{\mathsf T}$ including zero singular values, four fundamental subspaces, pseudoinverse $A^+$, and condition number (`thm-lay-7-9`, `thm-lay-7-10`, `prop-zero-sv`, `ex-svd-3x2`, Figures 2–3, `P4`, `P5`, `P6`).
  3. Solve homogeneous second-order constant-coefficient ODEs across distinct real, repeated real ($te^{rt}$), and complex conjugate ($e^{\alpha t}\cos\beta t, e^{\alpha t}\sin\beta t$) roots, test independence with Wronskians, and classify mass–spring damping regimes (`thm-nagle-4-1`, `lemma-nagle-4-1`, `thm-nagle-4-2`, `lemma-nagle-4-2`, Figures 4–6, `P7`–`P11`).
- **Pedagogical & Prose Revision (2026-12-05):**
  - Replaced mechanical `qbox`/`\revisit` wrappers in Sections 2.3 and 2.4 with direct motivating prose and standalone worked examples (`Distinct real roots and an IVP`, `Complex roots and damped oscillation`); kept illuminating geometry questions in Sections 2.1 and 2.2.
- **Figure & Visual Audit (2026-12-05):**
  - 6 `tikzpicture` figures inspected at 96 DPI and 240 DPI: scaled Figures 1 and 2 geometry coordinates internally so overall TikZ `scale >= 0.78`, switched `inkblue` shading to neutral `inkslate` in Figures 1, 2, and 6, added horizontal `ylabel style={rotate=-90}` in Figure 4, rescaled Figure 6 (`xscale=0.70`), bumped thin strokes to `0.5pt+` / `\InkStroke`, and upgraded `<8pt` diagram labels to `\footnotesize`.
- **Verification Record (2026-12-05):**
  - SymPy verification of `Revisit 1`, `ex-repeated-sym`, Section 2.2 SVD, `ex-svd-3x2`, and `P1`–`P3`, `P5`–`P9`, `P11` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.

## 2026-12-08 visual-pass repair
- Kept the Maclaurin-series definition in the sentence and displayed the series.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- (W2) cites the row-column rule for $XY=\sum_j(\text{col }j)(\text{row }j)$ (the earlier link pointed at the IMT); Gram-Schmidt step written inline in the repeated-eigenvalue example; Needspace before the wide-matrices paragraph and the second-order proof.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; "damping regimes" replaced by "damping cases".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- `crosses equilibrium' now says the mass passes its rest position (displacement $0$).
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.
- Layout: the Section 2 heading no longer sits alone at the bottom of page 2.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Refinement pass (2026-12-11)

- Removed the "Definition." scaffolding labels (symmetric matrix, singular values, linear independence/Wronskian) and the "the next paragraph checks" preview sentence.
- Every citation of "Lemma~1"/"Lemma~2" now names the result: "a zero Wronskian implies dependence", "real solutions from a complex solution".
- Moved the stray "(equivalently ... Nagle Ex.~1)" line out of the caution, dropped the source tag, and derived the complex form: $d_1e^{(\alpha+i\beta)t}+d_2e^{(\alpha-i\beta)t}$ with $c_1=d_1+d_2$, $c_2=i(d_1-d_2)$, real iff $d_2=\bar d_1$.
- Fixed the garbled first-zero remark in the damped example: $t=(\pi-\arctan 2)/3\approx 0.678$ (sympy).
- The diagonalizable-but-not-orthogonally-diagonalizable caution now says why (every eigenvector is a multiple of $(1,0)$ or $(1,1)$, dot product $1$).
- "Invertible Matrix Theorem, concluded" now says what the theorem is.
- Verified with numpy/sympy: all SVDs in the handout and solutions ($U\Sigma V^{\mathsf T}=A$, $U,V$ orthogonal), the pseudoinverse $A^+$, both orthogonal diagonalizations, P1--P11, and every ODE solution and initial condition (substitution).

- Build and checks (2026-12-11): built with `scripts/ink_figures.py` (handout; drills-solutions and cheat sheet as plain 2-pass) and `pdflatex` twice for solutions; `python3 -B scripts/check_handout.py` on every .tex in this folder: 0 findings (excluding terms-block-stale, regenerated by the lead). Changed pages viewed at 70--75 dpi; no overflow, collisions or split boxes found.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

- `solutions.tex`: each problem written in the form it needs (paragraph, display chain, case list or numbered steps); `\idea` lines and the closing check on every problem removed; every intermediate matrix and value kept. No answer changed.
- Verified every stated number with sympy against the handout problem statements.
- `python -B scripts/check_handout.py` on this folder: 0 findings. `bash build.sh` rc=0; pages inspected at 70 dpi.
- `python -B scripts/verify_all.py semesters/2026-fall`: 136 packets, 0 findings.

## 2026-12-17 review of symmetric matrices, singular values and second-order equations

- The first [independent review](../../../../../handoff/briefs/critic_m54-w11.md) covered the incoming draft. The [second review](../../../../../handoff/briefs/critic_m54-w11-round2.md) covered the revision. Each report records findings before corrections. Private lecture files were unavailable for a separate comparison.
- Added a starting problem before the generated prerequisites. Reworked the orthonormal basis argument, the treatment of repeated eigenvalues, and the real hypothesis in P4. Explained how to complete the two bases when a singular value vanishes or the dimensions differ.
- Computed the shortest of several least-squares minimizers. Derived the condition number bound and the projection bound for error at rank at most $k$. Used a real nonzero leading coefficient for the auxiliary equation, distinguished the zero solution and handled zeros in the Wronskian and reduction of order arguments.
- Checked the worked initial data and differential equations by substitution, the third-order determinant, the Wronskian and the pseudoinverse by exact arithmetic. All eleven exercise labels and the original targets remain. The linked textbook exercise numbers point to the corresponding method in the packet.
- Rebuilt both PDFs. Both folder checks reported 0 findings. Inspected all 27 handout and four solution pages, each of the eight figures at 240 dpi, and the changed pages after moving the labels in the spectral decomposition and initial value figures. Checked all 227 PDF link annotations.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
