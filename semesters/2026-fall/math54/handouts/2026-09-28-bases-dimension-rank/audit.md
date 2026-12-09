# Packet Audit: MATH 54 Week 6 — Bases, Dimension, and the Rank Theorem (`2026-09-28-bases-dimension-rank`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (10 pp.), `solutions.pdf` (2 pp.).
  - Textbook coverage: **Lay Sections 4.3, 4.5**; HW5 (`4.3`: 3, 5, 13, 15, 20, 23, 24, 26, 29, 31, 41, 44) and HW6 (`4.5`: 1, 3, 9, 11, 17, 18, 22, 24, 25, 27, 33, 35, 44, 45). Complete worked solutions for `P1`–`P7` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Define bases in abstract vector spaces, extract bases via the Spanning Set Theorem (`thm-lay-4-4`, `thm-lay-4-5`), and find bases for $\Col A$, $\Row A$, and $\Nul A$ from one RREF (`thm-lay-4-6`, `thm-lay-4-7`, Figure 1, `P1`, `P3`, `P4`).
  2. Prove dimension invariance (`thm-lay-4-9`, `thm-lay-4-10`) and extend independent sets to bases (`thm-lay-4-11`, `P6`).
  3. Apply the Basis Theorem (`thm-lay-4-12`) and the Rank Theorem ($\operatorname{rank}A+\dim\Nul A=n$, `thm-lay-4-14`, `thm-imt-continued`, Figure 2, `P2`, `P5`, `P7`).
- **Prerequisites & Final-Exam Links:** Builds on Weeks 1–5 (`fact-w1`–`fact-w4`); the Basis Theorem and Rank Theorem ($\dim\Nul(A-\lambda I)=n-\operatorname{rank}(A-\lambda I)$) are essential for coordinate systems and diagonalizability in Weeks 7–8.
- **Figure & Visual Audit (2026-12-05):**
  - 2 `tikzpicture` figures verified: bumped box border strokes (`0.42pt–0.45pt`) to `0.5pt`; colored matrix entries and Rank Theorem arrows render cleanly.
- **Verification Record (2026-12-05):**
  - SymPy verification of `P1`, `P2`, `P3`, `P6` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.
- **Figure Addition (2026-12-06):**
  - Added 2-panel hand-inked **Standard vs.\ $\mathcal{B}$-coordinate grids** figure in §2.1 (p. 2) reading $\vv x=(5,2)$ in the standard orthogonal grid vs.\ the skewed basis grid $\mathcal{B}=(\vv b_1,\vv b_2)$ with $[\vv x]_{\mathcal{B}}=(3,1)$ and $\vv x=P_{\mathcal{B}}[\vv x]_{\mathcal{B}}$. Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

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
