# Packet Audit: MATH 54 Week 5 — Determinants; Vector Spaces; Null & Column Spaces (`2026-09-21-determinants-vector-spaces`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (14 pp.), `solutions.pdf` (3 pp.).
  - Textbook coverage: **Lay Sections 3.2–3.3, 4.1–4.2**; HW4 (`3.2`: 2, 3, 5, 9, 15, 19, 20, 23, 24, 27, 29, 31; `3.3`: 3, 5, 9, 11, 21, 27, 29, 30; `4.1`: 2, 3, 6, 7, 10, 11, 20, 23, 28, 32) and HW5 (`4.2`: 1, 5, 9, 13, 15, 17, 24, 25, 31, 32, 36, 38, 40, 43, 46). Complete worked solutions for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Track determinant changes under row operations (`thm-lay-3-3`), test invertibility via $\det A\ne 0$ (`thm-lay-3-4`), and apply $\det A^{\mathsf T}=\det A$ and $\det(AB)=\det A\det B$ (`thm-lay-3-5`, `thm-lay-3-6`, `P1`–`P3`).
  2. Solve systems with Cramer's rule (`thm-lay-3-7`), invert via $\adj A$ (`thm-lay-3-8`), and compute areas/volumes and linear scaling $|\det A|$ (`thm-lay-3-9`, `thm-lay-3-10`, Figure 1, `P4`, `P5`).
  3. Verify vector space and subspace axioms (`prop-axiom-consequences`, `prop-subspace-vs`, `thm-lay-4-1`, `P6`).
  4. Construct and test membership in $\Nul A$, $\Col A$, $\Row A$, and abstract $\ker T$, $\operatorname{range}T$ (`thm-lay-4-2`, `thm-lay-4-3`, `prop-ker-range`, Figure 2, `P7`, `P8`).
- **Prerequisites & Final-Exam Links:** Builds on Weeks 1–4 (`fact-w1`–`fact-w4`); $\det(A-\lambda I)$ and $\Nul(A-\lambda I)$ directly power eigenvalues and eigenspaces in Weeks 7–8.
- **Figure & Visual Audit (2026-12-05):**
  - 2 `tikzpicture` figures verified: switched 3D parallelepiped and $\Nul A$/$\Col A$ box washes to neutral `inkslate`, and bumped thin strokes (`0.35pt–0.48pt`) to `0.5pt`.
- **Verification Record (2026-12-05):**
  - SymPy verification of `P1`, `P3`, `P7`, `P8` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.
- **Figure Addition (2026-12-06):**
  - Added 3-panel hand-inked **Row/column operation effects on oriented area ($\det$)** figure in §2.1 (p. 2) showing (a) scaling a side by $k$, (b) swapping vectors reversing orientation ($-\det$), and (c) shearing preserving base and altitude $h$. Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Section heading names the topics; the invertibility chain is split over two lines so it no longer overruns the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.
