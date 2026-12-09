# Packet Audit: MATH 54 Week 10 — Gram–Schmidt, Least Squares, Inner Product Spaces (`2026-10-26-gram-schmidt-least-squares`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (10 pp.), `solutions.pdf` (4 pp.).
  - Textbook & homework coverage: **Lay Sections 6.4–6.5, 6.7**; HW9 (`6.4`: #3, 7, 11, 15, 17, 20, 22; `6.5`: #3, 5, 11, 13, 17, 19, 22) and HW10 (`6.7`: #1, 3, 5, 7, 9, 13, 16, 18, 20, 23, 26, 28). Complete worked `\begin{steps}` solutions with verification checks for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Run the Gram–Schmidt process to construct orthogonal/orthonormal bases (`thm-lay-6-11`, `ex-gs-three`, `ex-gs-dependent`, Figure 1, `P1`, `P2`) and assemble $A=QR$ with $R=Q^{\mathsf T}A$ upper triangular (`thm-lay-6-12`, `ex-qr`, `P3`).
  2. Set up and solve normal equations $A^{\mathsf T}A\hat{\vv x}=A^{\mathsf T}\vv b$ and QR least squares $\hat{\vv x}=R^{-1}Q^{\mathsf T}\vv b$, characterize uniqueness via independent columns (`thm-lay-6-13`–`thm-lay-6-15`, Figure 2, `P4`, `P5`).
  3. Verify inner product axioms on $\RR^n$, $\PP_n$ (evaluation points and $L^2$ integrals), and $C[a,b]$, and apply best approximation, Cauchy–Schwarz, and triangle inequalities (`prop-ip-algebra`, `prop-ip-projection`, `thm-lay-6-16`, `thm-lay-6-17`, Figure 3, `P6`, `P7`, `P8`).
- **Pedagogical & Prose Revision (2026-12-05):**
  - Replaced forced `qbox`/`\revisit` wrappers in Section 2.2 (QR, folded directly into proof and prose) and Section 2.4 ($L^2$ projection, linked explicitly to Week 15 Fourier series); kept genuine motivating `qbox`/`\revisit` in Sections 2.1 and 2.3.
  - Upgraded `P1`–`P8` solutions to full `\begin{steps}` derivations with orthogonality, product $QR=A$, and normal-equation residual checks.
- **Figure & Visual Audit (2026-12-05):**
  - 3 `tikzpicture` figures inspected at 96 DPI and 240 DPI: switched `inkblue` grain/wash fills in Figures 1, 2, and 3 to neutral `inkslate`, added horizontal `ylabel style={rotate=-90}` in Figure 2(b), bumped thin strokes (`<0.5pt`) to `0.5pt+` / `\InkStroke`, and upgraded `<8pt` diagram labels to `\footnotesize`.
- **Verification Record (2026-12-05):**
  - SymPy verification of `ex-gs-three`, `ex-qr`, Section 2.3 line-fit least squares, `ex-ip-l2`, and `P1`–`P5`, `P7` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.

## 2026-12-08 visual-pass repair
- Rewrote the normal-equation decomposition sentence as ordinary prose.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.
