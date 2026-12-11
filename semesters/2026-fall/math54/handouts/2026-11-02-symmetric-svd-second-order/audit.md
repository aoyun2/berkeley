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
