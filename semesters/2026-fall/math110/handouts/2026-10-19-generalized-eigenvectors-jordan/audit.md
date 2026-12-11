# Packet Audit: MATH 110 Week 8 — Generalized eigenvectors and Jordan form (`2026-10-19-generalized-eigenvectors-jordan`)

- **Scope:** Week 8 (Notes Ch. 14–15, LADR 4e 8A–8C, HW8; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Objectives:**
  1. Define generalized eigenvectors, generalized eigenspaces $G(\lambda,T)$, and nilpotent operators (`Def. 37`, `Def. 39`), and prove stabilization of the null-space chain $\nul T^n=\nul T^{n+1}$ (`Props. 69–70`, `LADR 8.4–8.5`).
  2. Prove linear independence of generalized eigenvectors for distinct eigenvalues (`Prop. 72`) and the Generalized Eigenspace Decomposition $V=\bigoplus_i G(\lambda_i,T)$ over $\CC$ (`Prop. 73`).
  3. Distinguish algebraic and geometric multiplicities (`Def. 38`), prove Cayley--Hamilton over $\CC$ (`Prop. 74`), determine the exponents of $m_T$, and read $\dim G(\lambda,T)$ from an upper-triangular diagonal (`LADR 8.31`).
  4. Construct Jordan chain bases for nilpotent operators (`Prop. 75`), assemble the Jordan normal form over $\CC$ (`Prop. 76`), count Jordan blocks from $\dim\nul(T-\lambda I)^k$ differences (`Prop. 77`), compute powers of Jordan blocks, and construct square roots of $I+N$ and invertible complex operators (`LADR 8.39–8.41`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-37`–`prop-73`), Figures 1–2 -> `HW8 P3`, `G2`, `G3`, `G5`.
  - Objective 3: Subsection 2.1 (`def-38`–`name-ladr-8-31-diagonal-of-a-triangular-matrix`), Method box, `Ex. 61` & non-triangular $3\times 3$ example -> `HW8 P2`, `HW8 P6`, `G4`.
  - Objective 4: Subsection 2.2 (`def-39`–`name-ladr-8-41-square-roots`), Method boxes, `Ex. 62`, `Ex. 63`, Figures 3–4 -> `HW8 P1`, `HW8 P3(c)`, `HW8 P4`, `HW8 P5`, `HW8 P7`, `G1`.
- **Prerequisites & Terminology:** Relies on Weeks 2–7 (`(T1)`–`(T11)`): rank--nullity, dimension shortcuts, polynomial division/factorization, Fundamental Theorem of Algebra, upper-triangular matrices, block diagonal matrices, change of basis, and minimal polynomial. New terms: generalized eigenvector, generalized eigenspace, algebraic vs. geometric multiplicity, characteristic polynomial $\chi_T$, nilpotent operator, nilpotency index, chain (top, bottom, length, height), Jordan block $J_k(\lambda)$, Jordan normal form, Jordan basis.
- **Provenance & Publication:** `HW8 P1`–`P7` match Math 110 HW8 and `G1`–`G5` provide final-exam practice on Jordan bases, commuting operators, and multiplicity counting. Per `handout-standard.md` §5b, MATH 110 homework solutions are included; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-12-05):**
  - Mathematical checks: All example matrices (`Ex. 61`, `B`, `C`, `A_ex`, `G1`), Jordan basis similarity checks $S^{-1}AS=J$, and nullity rank computations verified in Python/SymPy (`python -B`).
  - Pedagogical & lint fixes: Replaced formulaic §2.2 `qbox`/`\revisit` wrapper with direct $3\times 3$ concrete motivation; resolved `vague-reference` (`the dimension test` $\to$ `this dimension test`) and replaced metaphor (`survives`); switched Fig. 2 `inkblue` grain behind blue `$w$` to `inkslate` and upgraded `<8pt` diagram labels to `\footnotesize`; expanded all `solutions.tex` items into full-sentence `\begin{steps}` derivations with sanity checks.
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull boxes, `0` undefined refs); `python -B scripts/check_handout.py` returned `0 findings`; visual verification at 96 DPI and 240 DPI confirmed crisp rendering.

## 2026-12-08 visual-pass repair

- The Shortcuts frame was unbreakable and left about 320pt empty at the bottom of the page. It now breaks, the "Why" enumeration stays with its lead-in, and the LADR 8.18 proof keeps its steps together.
- No figure added. `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Fixed a minipage that sat on the same line as the $G(\lambda)$-as-a-range bullet; Needspace before the proof of Prop. 72; solutions: G1 may break between steps 2 and 3.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- The note on the power $n=\dim V$ is ordinary text instead of a caution.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
