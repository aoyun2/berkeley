# Packet Audit: MATH 110 Week 14 — Determinant (`2026-11-30-determinant`)

- **Scope:** Week 14 (Notes Ch. 25, LADR 4e 9B–9C `pp. 346–369`, HW14; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF for Ch. 25 was **not present** in `c:\Users\aaron\OneDrive\Documents\Textbooks\`. All definitions, theorems, and numbering (`LADR 9.24`–`9.67`, plus `9C Ex. 2, 3, 5, 7, 8, 9, 14, 16, 17, 19`) were verified directly against `c:\Users\aaron\OneDrive\Documents\Textbooks\math 110.pdf` (Axler *Linear Algebra Done Right*, 4th ed., PDF pp. 367–390). No unverified Notes proposition/definition numbers were invented.
- **Objectives:**
  1. Define $m$-linear forms $V^{(m)}$ and alternating $m$-linear forms $V_{\mathrm{alt}}^{(m)}$ (`LADR 9.25, 9.27`), and prove vanishing on linearly dependent lists (`9.28`), $V_{\mathrm{alt}}^{(m)}=\{0\}$ for $m>\dim V$ (`9.29`), and slot-swap sign reversal (`9.30`).
  2. Define permutations and $\sign(\pi)=(-1)^N$ via inversions (`LADR 9.31–9.32`), prove transposition sign reversal (`9.34`), and derive the Leibniz basis formula (`9.36`) and $\dim V_{\mathrm{alt}}^{(\dim V)}=1$ (`9.37–9.38`).
  3. Define $\det T$ basis-independently via $\alpha_T=(\det T)\alpha$ (`LADR 9.40–9.41`) and $\det A$ via the Leibniz formula (`9.43–9.48`).
  4. Prove multiplicativity (`9.49`), invertibility criterion (`9.50`), eigenvalue condition (`9.51`), similarity invariance and basis independence (`9.52–9.53`), eigenvalue product (`9.55`), transpose/adjoint invariance (`9.56`), row/column operations (`9.57`), cofactor expansion, and block-triangular formula (`9C Ex. 2, 5`).
  5. Prove inner-product determinant identities (`9.58–9.60`), volume scaling $\vol(T(\Omega))=|\det T|\vol(\Omega)$ (`9.61`), Hadamard's inequality (`9.66`), Vandermonde formula (`9.67`), characteristic polynomial $\chi_T(z)=\det(zI-T)$ (`9.62–9.63, 9.65`), and Cayley--Hamilton over $\RR$ and $\CC$ (`9.64`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-ladr-9-25`..`cor-ladr-9-39`), LADR 9.26/9.33 examples, Figure 1 -> `HW14 P1`.
  - Objective 3–4: Subsection 2.2 (`def-ladr-9-41`..`thm-ladr-9-57`, cofactor & block-triangular text), Worked $4\times 4$ & Vandermonde examples -> `HW14 P2`, `HW14 P3`, `HW14 P4`, `HW14 P6`.
  - Objective 5: Subsection 2.2 (`thm-ladr-9-60`..`thm-ladr-9-64`), Figure 2 -> `HW14 P5`, `HW14 P7`, `HW14 P8`.
- **Prerequisites & Terminology:** Relies on Weeks 2–13 (`(T1)`–`(T8)`): linear dependence, matrix multiplication, dual bases, upper-triangular complex bases, Cayley--Hamilton over $\CC$, trace, QR/SVD/positive operators, and Week 13 complexification. New terms: $m$-linear form, alternating form, permutation, inversion, sign of permutation, minor/cofactor, characteristic polynomial (basis-free/real), Hadamard's inequality, Vandermonde matrix.
- **Provenance & Publication:** `HW14 P1`–`P2`, `P8` are author-constructed/standard Math 110 computations; `HW14 P3`–`P7`, `P8(c)` correspond directly to LADR 4e Exercises 9C `#3, 5, 7, 8, 9, 14, 16, 17, 19`. Per `handout-standard.md` §5b, MATH 110 homework solutions are included; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-11-30):**
  - Mathematical checks: All determinants, row reductions, Vandermonde check, characteristic polynomial, Cayley--Hamilton matrix products, and inverse determinants verified in Python/SymPy (`D_4` = 26, `V_3` = 12, `B` = -2, `A` charpoly `(z-1)(z^2-4z+5)`).
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull hboxes after wrapping Eqns. in `LADR 9.49`/`9.52`, `0` undefined refs); PyMuPDF page-break check `0` hits; 240 DPI visual verification of Figs. 1–2.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure after `thm-ladr-9-57` illustrating shear invariance ($v_2\mapsto v_2+cv_1$ at fixed base and height $h$, preserving $\det$) and column-swap orientation flip ($(v_1,v_2)\to(v_2,v_1)$, counterclockwise $+$ to clockwise $-$, negating $\det$), using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `ink guide arrow`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Section 0 prose & solutions pass: Kept 1 illuminating `qbox` (§2.1) closed cleanly with `\revisit` and replaced the §2.2 survey `qbox` with direct motivating prose; removed exclamation marks and fixed the `"Wait to count"` typo in LADR 9.34 proof; split the bundled $4\times 4$ & Vandermonde box into two standalone `example*` boxes; upgraded LADR 9.43–9.48 proof to `\begin{steps}`; bumped `figaxis` to `0.55pt`; smoothed all mid-sentence display splits and `psmallmatrix`-in-display quirks across `handout.tex` and `solutions.tex`.
  - Rebuilt both `handout.tex` and `solutions.tex` with two-pass `pdflatex` (`0` overfull), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

- `verify_all` was already clean. Existing figures already break the exposition, so no figure was added.
- Broke the cofactor and block-triangular discussion into short paragraphs. The formulas are unchanged.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- The alternating-form figure (swap flips sign; additivity by shearing) now follows Prop. 9.28-9.30, the result it illustrates.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
