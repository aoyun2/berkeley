# Packet Audit: MATH 54 Week 3 — Linear Independence; Linear Transformations (`2026-09-07-independence-linear-transformations`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (12 pp.), `solutions.pdf` (3 pp.).
  - Textbook coverage: **Lay Sections 1.7–1.9**; HW2 (`1.7`: 1, 6, 10, 13, 21, 24, 26, 33, 36, 38; `1.8`: 2, 5, 7, 11, 17, 24, 26, 29, 31; `1.9`: 2, 6, 13, 15, 19, 21, 23, 25, 32, 33) and HW3 (`1.8`: 41, 44). Complete worked solutions for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Test linear independence via $A\vv x=\vv 0$ and pivot columns (`prop-indep-columns`), characterize dependent sets (`thm-lay-1-7`), and apply $p>n$ and $\vv 0$-membership criteria (`thm-lay-1-8`, `thm-lay-1-9`, `P1`–`P3`).
  2. Verify linearity, apply the superposition principle (`prop-lin-props`), and visualize linear maps via unit-square deformation (Figure 1, `P6`, `P8`).
  3. Construct the standard matrix $A=[\,T(\vv e_1)\ \cdots\ T(\vv e_n)\,]$ (`thm-lay-1-10`, $\RR^2$ geometric table), and characterize one-to-one and onto via pivots (`thm-lay-1-11`, `thm-lay-1-12`, Figure 2, `P4`, `P5`, `P7`).
- **Prerequisites & Final-Exam Links:** Builds on Weeks 1–2 (`fact-w1`–`fact-w5`); the one-to-one/onto pivot dichotomy merges into the Invertible Matrix Theorem in Week 4 and underpins basis and rank arguments.
- **Figure & Visual Audit (2026-12-05):**
  - 2 `tikzpicture` figures verified: switched `inkblue` wash behind `figblue` basis/image vectors in Figure 1 to neutral `inkslate`, and bumped thin strokes (`0.38pt–0.45pt`) to `0.5pt`.
- **Verification Record (2026-12-05):**
  - SymPy verification of `P1`, `P2`, `P5`, and standard matrices passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.
- **Figure Addition (2026-12-06):**
  - Added 2-panel hand-inked **Linear transformation grid deformation** figure in §2.3 (p. 7) illustrating column-image action ($\vv a_1=A\vv e_1, \vv a_2=A\vv e_2$) for linearly independent columns (deformed 2D grid) vs.\ dependent columns (unit square collapsed to a 1D line $\spn\{\vv a_1\}$). Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

## 2026-12-08 visual-pass repair
- Moved the $-\vv a_2$ label up off the parallelogram stroke. Both flagged `2` samples were that subscript.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.
