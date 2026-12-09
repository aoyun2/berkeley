# Packet Audit: MATH 54 Week 9 — Orthogonality and Projections (`2026-10-19-orthogonality-projections`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (10 pp.), `solutions.pdf` (3 pp.).
  - Textbook & homework coverage: **Lay Sections 6.1–6.3**; HW8 (`6.1`: #1, 7, 9, 13, 17, 22, 23, 27, 30, 34; `6.2`: #5, 7, 9, 15, 17, 23, 24, 26, 27, 29, 32; `6.3`: #3, 7, 11, 15, 17, 22, 28, 30). Complete worked `\begin{steps}` solutions with verification checks for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Compute dot products, lengths, distances, and test orthogonality via $\vv u\cdot\vv v=0$ and Pythagoras (`thm-lay-6-1`, `thm-lay-6-2`, Figure 1, `P1`).
  2. Find orthogonal complements $W^\perp$, identify $(\Row A)^\perp=\Nul A$ and $(\Col A)^\perp=\Nul A^{\mathsf T}$, and verify $\dim W+\dim W^\perp=n$ (`thm-lay-6-3`, `prop-perp-dim`, Figure 2, `P2`, `P3`).
  3. Test orthogonal sets, compute projection coordinates along an orthogonal basis, and preserve lengths/dot products under matrices with orthonormal columns (`thm-lay-6-4`–`thm-lay-6-7`, `prop-square-orthogonal`, Figure 3, `P4`, `P5`, `P8`).
  4. Apply the Orthogonal Decomposition Theorem and Best Approximation Theorem (`thm-lay-6-8`–`thm-lay-6-10`, Figure 4, `P6`, `P7`), including the symmetric idempotent projection matrix $P=UU^{\mathsf T}$ ($P^2=P=P^{\mathsf T}$).
- **Pedagogical & Prose Revision (2026-12-05):**
  - Replaced three forced/formulaic `qbox`/`\revisit` wrappers (Sections 2.1, 2.3, 2.4) with direct motivating prose and a concrete $3\times 2$ orthonormal-column example; preserved illuminating `qbox`/`\revisit` in Sections 2.2 and 2.5.
  - Added explicit subspace-closure check for $W^\perp$ and final-exam $P^2=P=P^{\mathsf T}$ tie-in; upgraded all `P1`–`P8` solutions to full `\begin{steps}` derivations with verification checks.
- **Figure & Visual Audit (2026-12-05):**
  - 4 `tikzpicture` figures inspected at 96 DPI and 240 DPI: switched `inkblue` washes in Figures 2 and 4 to neutral `inkslate`, widened Figure 2(b) null-space boxes, rescaled Figure 3(b) and Figure 3 overall (`scale=0.82`), bumped sub-`0.5pt` strokes to `0.5pt+` / `\InkStroke`, and upgraded `<8pt` diagram labels to `\footnotesize`.
- **Verification Record (2026-12-05):**
  - SymPy verification of `Qbox 2`, `Revisit 2`, Section 2.4 $3\times 2$ $U$, Section 2.5 `Revisit`, `ex-project-nonorth`, and `P1`–`P5`, `P8` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Needspace before the This week section.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.
