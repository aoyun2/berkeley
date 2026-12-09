# Packet Audit: MATH 54 Week 7 — Coordinate Systems; Eigenvalues (`2026-10-05-coordinates-eigenvalues`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (12 pp.), `solutions.pdf` (2 pp.).
  - Textbook coverage: **Lay Sections 4.4, 4.6, 5.1–5.2**; HW6 (`4.4`: 1, 3, 7, 13, 15, 17, 19, 25, 36; `4.6`: 1, 5, 6, 9, 12, 13, 15) and HW7 (`5.1`: 3, 5, 7, 9, 13, 23, 24, 27–30, 34; `5.2`: 5, 7, 11, 13, 15, 18, 19, 24, 25). Complete worked solutions for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Prove unique representation (`thm-lay-4-8`), compute $[\vv x]_{\mathcal B}=P_{\mathcal B}^{-1}\vv x$, and use the coordinate isomorphism $\vv x\mapsto[\vv x]_{\mathcal B}$ (`thm-lay-4-9`, Figure 1, `P1`, `P2`).
  2. Compute and invert change-of-coordinates matrices $P_{\mathcal C\leftarrow\mathcal B}=P_{\mathcal C}^{-1}P_{\mathcal B}$ (`thm-lay-4-15`, Figure 2, `P3`).
  3. Test eigenvectors/eigenvalues, find eigenspaces $E(\lambda,A)=\Nul(A-\lambda I)$, read triangular eigenvalues (`thm-lay-5-1`), and prove independence of eigenvectors for distinct eigenvalues (`thm-lay-5-2`, Figure 3, `P4`, `P8`).
  4. Compute characteristic polynomials $\det(A-\lambda I)$ (`thm-lay-5-3`, `prop-charpoly-degree`), read multiplicities/trace/determinant, and prove similarity invariance (`thm-lay-5-4`, `P5`–`P7`).
- **Prerequisites & Final-Exam Links:** Builds on Weeks 1–6 (`fact-w1`–`fact-w6`); coordinates and the characteristic equation feed directly into diagonalization (Week 8) and differential-equation eigenvalue methods (Weeks 13–14).
- **Figure & Visual Audit (2026-12-05):**
  - 3 `tikzpicture` figures verified at 96 DPI and 240 DPI: bumped Figure 1 `scale=0.56` to `0.82` with `inkslate` wash; rescaled Figure 3 from `0.145/0.195` to `0.85` (with $\vv w=(2,2)$ for $\ge 10\text{ pt}$ arrow shaft); enlarged `scriptsize` (`5.0pt` subscript) labels in Figures 1–3 to `footnotesize`; bumped axis/grid strokes to `0.5pt`.
- **Verification Record (2026-12-05):**
  - SymPy verification of Figure 3 action and `P1`–`P7` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.

## 2026-12-08 visual-pass repair
- Put `\Needspace{20\baselineskip}` before Section 2 so the heading stays with the following text, and rewrote the two-eigenvector difference as an ordinary sentence.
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
