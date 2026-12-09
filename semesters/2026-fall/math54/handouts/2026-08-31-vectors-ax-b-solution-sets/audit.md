# Packet Audit: MATH 54 Week 2 — Vector Equations; $Ax=b$; Solution Sets (`2026-08-31-vectors-ax-b-solution-sets`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (12 pp.), `solutions.pdf` (3 pp.).
  - Textbook coverage: **Lay Sections 1.3–1.5**; HW1 (`1.3`: 6, 7, 10, 13, 17, 19, 22, 24; `1.4`: 1, 2, 9, 11, 13, 14, 15, 19, 32, 34) and HW2 (`1.5`: 1, 6, 11, 15, 18, 24, 27, 28, 30, 38). Complete worked solutions for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Compute vector sums and scalar multiples in $\RR^n$, form linear combinations and $\spn\{\vv v_1,\dots,\vv v_p\}$, and translate between linear systems and vector equations (`prop-vector-eq`, Figures 1–2, `P1`, `P2`).
  2. Compute $A\vv x$ by columns and by the row--vector rule, link $A\vv x=\vv b$, vector equations, and augmented matrices (`thm-lay-1-3`), and test spanning of $\RR^m$ via pivots in every row (`thm-lay-1-4`, `thm-lay-1-5`, `P3`, `P4`, `P7`).
  3. Determine nontrivial solutions of $A\vv x=\vv 0$ (`prop-nontrivial`), write solution sets in parametric vector form, and relate $A\vv x=\vv b$ to $A\vv x=\vv 0$ as a parallel translate (`thm-lay-1-6`, Figure 3, `P5`, `P6`, `P8`).
- **Prerequisites & Final-Exam Links:** Builds on Week 1 (`fact-w1`–`fact-w3`: RREF, Existence & Uniqueness, pivot counting); prepares the span/homogeneous-translate picture used for $\Col A$, $\Nul A$, and bases.
- **Figure & Visual Audit (2026-12-05):**
  - 3 `tikzpicture` figures verified: switched `inkblue` grain/wash behind blue vectors/curves in Figures 1 and 2 to neutral `inkslate` for crisp 96 DPI contrast, and bumped grid/axis strokes to `0.5pt`.
- **Verification Record (2026-12-05):**
  - SymPy verification of `P1`, `P5`, and parametric vectors passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.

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

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.
