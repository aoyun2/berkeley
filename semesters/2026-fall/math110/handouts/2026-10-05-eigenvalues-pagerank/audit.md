# Packet Audit: MATH 110 Week 6 — Invariant subspaces, eigenvalues and eigenvectors, PageRank (`2026-10-05-eigenvalues-pagerank`)

- **Scope:** Week 6 (Notes Ch. 11, LADR 4, 5A, HW6; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 30–32`, `Prop. 52–58`, `Ex. 48–52`, `LADR 4.8–4.16, 5.2–5.52`, `HW6 P1–P7`, `R1–R3`, `E1`) preserve the verified packet structure and LADR 4e numbering (`4, 5A`).
- **Objectives:**
  1. Define $T$-invariant subspaces, restriction $T|_U$, and quotient operator $T/U$ (`Def. 30`), and relate $1$-dimensional invariant subspaces to eigenvectors/eigenvalues (`Def. 31–32`, `LADR 5.4, 5.7`).
  2. Prove the polynomial division algorithm (`LADR 4.8–4.11`), the Fundamental Theorem of Algebra (`Prop. 52`, with analytic lemmas `K1–K2` proved at the end), and factorization over $\CC$ and $\RR$ (`LADR 4.14–4.16`).
  3. Prove that every operator on a finite-dimensional complex space has an eigenvalue (`Prop. 53`, without determinants) and that eigenvectors for distinct eigenvalues are linearly independent (`Prop. 54–55`).
  4. Compute eigenvalues and eigenspaces of $2\times 2$ matrices via $\chi_A(\lambda)=\det(\lambda I-A)$ (`Prop. 56`) and of operators via polynomial relations/leading terms (`Ex. 52`).
  5. Prove $\|Px\|_1\le\|x\|_1$, $|\lambda|\le 1$, and $\lambda=1$ for stochastic matrices (`Prop. 57`), and prove existence, uniqueness, and geometric convergence of damped PageRank (`Prop. 58`, final-exam Blueprint 4).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-30`..`def-32`, `name-one-dimensional-invariant-subspaces`, `name-ladr-5-7-four-ways-to-say-lambda-is-an-eigenvalue`, `ex-49`), Figure 1 -> `HW6 P1`, `HW6 P6`, `R2`.
  - Objective 2: Subsection 2.2 (`name-division-algorithm`, `prop-52`, `name-factorization`, `fact-K1`, `fact-K2`), $x^3-1$ factorization example -> underpins complex eigenvalues.
  - Objective 3: Subsection 2.3 (`name-polynomial-of-operator`, `name-rules-for-p-of-T`, `prop-53`, `prop-54`, `prop-55`), rotation and $\sin kx$ examples -> `HW6 P2`, `R1`, `R3`.
  - Objective 4: Subsection 2.4 (`prop-56`), complex/repeated/transpose/$xp'$ examples -> `HW6 P3`, `HW6 P4`, `HW6 P5`.
  - Objective 5: Subsection 2.5 (`prop-57`, `prop-58`, `fact-K3`), Figure 2, three-page web and Google matrix examples -> `HW6 P7`, `E1`.
- **Prerequisites & Terminology:** Relies on Weeks 1–5 (`(W1)`–`(W4)`): dimension bounds, linear dependence lemma, finite-dimensional invertibility, $2\times 2$ determinant, stochastic matrices, and induced quotient maps. New terms: invariant subspace, restriction/quotient operator, eigenvalue, eigenvector, eigenspace, characteristic polynomial ($2\times 2$), stationary distribution, damping parameter, PageRank, Google matrix.
- **Provenance & Publication:** `HW6 P1`–`P7`, `R1`–`R3` (Midterm 2 review P3, P7, T/F), `E1` (PageRank by hand). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 5 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract motivating prose preserving all worked computations; replaced `is clear` in `K3` and `HW6 P6` with explicit justifications; bumped `0.35pt`/`0.45pt` strokes in Figure 1 to `0.5pt` and `scriptsize` diagram labels in Figures 1–2 to `\footnotesize`; upgraded `R3` solution into full step-by-step derivations.
  - SymPy verification: Verified `A=[[2,1],[1,2]]` eigenpairs, `A_1, A_2, A_3` in `HW6 P5`, stationary distribution `(2/5,1/5,2/5)` and PageRank `(14/39,10/39,15/39)` (Fig. 2 / `E1`), `(15/39,14/39,10/39)` (text example), and `HW6 P7` stationary vector `(1/3,1/3,1/3)` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–2.

## 2026-12-08 visual-pass repair

`verify_all` was already 0 findings. Between the fundamental-theorem figure and the PageRank figure there was a stretch of more than five pages with no `tikzpicture`, so one figure was added after the rotation example: $e_1$, $Re_1=e_2$, and $R^2e_1=-e_1$ are dependent, with two lines on why $p(T)$ turns that count into an eigenvalue. Split the Prop.~53 idea box, the Bolzano--Weierstrass and minimum steps, the transition-matrix paragraph, and the stationary-distribution example. Rebuilt; `python -B scripts/verify_all.py` on this handout returned 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Label $q(it)=1-t^2$ set in scriptsize inside the disk, clear of the imaginary axis and the circle.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; "stationary regime" replaced by "in the long run" in the solutions.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- `Trace and determinant' shortcut renamed `Sum and product of the eigenvalues' (trace is defined in Week 9); `counted with multiplicity' replaced by `a repeated root counted twice'.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
