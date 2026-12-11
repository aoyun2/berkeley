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
