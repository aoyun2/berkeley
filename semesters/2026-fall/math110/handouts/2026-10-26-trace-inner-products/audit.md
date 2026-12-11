# Packet Audit: MATH 110 Week 9 — Trace and inner products (`2026-10-26-trace-inner-products`)

- **Scope:** Week 9 (Notes Ch. 16–17, LADR 4e 8D & 6A, HW9; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Objectives:**
  1. Define the trace of a square matrix (`Def. 41`), prove $\tr(AB)=\tr(BA)$ and similarity/basis invariance (`Prop. 78`), and define the trace of an operator (`Def. 42`).
  2. Prove that over $\CC$, $\tr T$ equals the sum of the eigenvalues counted with algebraic multiplicity and appears as minus the $z^{n-1}$-coefficient of $\chi_T(z)$ (`Prop. 79`).
  3. Prove linearity of trace and deduce that $ST-TS=I$ has no solution on a nonzero finite-dimensional space (`Prop. 80`), plus the trace nilpotency test $\tr(T^k)=0$ ($k=1,\dots,n$).
  4. Define inner products and induced norms (`Defs. 43–44`), test candidate formulas for positivity and definiteness, and prove the Pythagorean theorem, single-vector orthogonal decomposition (`LADR 6.13`), Cauchy--Schwarz (`Prop. 82`), triangle inequality (`Prop. 81`), parallelogram equality, polarization identities (`Prop. 83`), and the Jordan--von Neumann converse.
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–3: Subsection 2.1 (`def-41`–`name-nilpotency-test-by-traces`), Method box (`How to list the Jordan forms...`), `Ex. 64` -> `HW9 P1`, `HW9 P2`, `HW9 P3`, `Tr1`, `Tr2`.
  - Objective 4: Subsection 2.2 (`def-43`–`prop-83`), Method boxes, `Ex. 65`–`Ex. 68`, Figures 1–2, Proofs section (`name-jordan-von-neumann`) -> `HW9 P4`, `HW9 P5`, `HW9 P6`, `HW9 P7`, `I1`.
- **Prerequisites & Terminology:** Relies on Weeks 3, 7, 8 (`(T1)`–`(T2)`): change of basis, similarity, projection direct sum $V=\nul P\oplus\range P$, upper-triangular complex bases, $\chi_T(z)$, and $2\times 2$ $\chi_A=z^2-(\tr A)z+\det A$. New terms: trace ($\tr A$, $\tr T$), commutator $[S,T]=ST-TS$, inner product, positivity, definiteness, conjugate symmetry, induced norm, orthogonality ($\perp$), angle, parallelogram equality, polarization identity.
- **Provenance & Publication:** `HW9 P1`–`P7` match Math 110 HW9, and `Tr1`–`Tr2`, `I1` provide extra exam practice on trace, minimal polynomials, and Cauchy--Schwarz. Per `handout-standard.md` §5b, MATH 110 homework solutions are included; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-12-05):**
  - Mathematical checks: Example matrices (`Ex. 64`, `Tr1`, `Tr2`), integral norms and orthogonalities (`HW9 P5`), and parallelogram/Cauchy--Schwarz inequalities verified in Python/SymPy (`python -B`).
  - Pedagogical & lint fixes: Replaced formulaic §2.1 and §2.2 `qbox`/`\revisit` wrappers with direct motivating prose and concrete examples; switched Fig. 2 `inkblue` region behind blue `u+v` vector to `inkslate`, bumped sub-`0.5pt` figure strokes to $\ge 0.50\text{pt}$, and upgraded `<8pt` diagram labels to `\footnotesize`; expanded all `solutions.tex` items into full-sentence `\begin{steps}` derivations.
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull boxes, `0` undefined refs); `python -B scripts/check_handout.py` returned `0 findings`; visual verification at 96 DPI and 240 DPI confirmed crisp rendering.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 synthesis figure after `Prop. 83` pairing the parallelogram law ($\|u+v\|^2+\|u-v\|^2=2\|u\|^2+2\|v\|^2$) with the Cauchy--Schwarz right-triangle decomposition ($u=\operatorname{proj}_v u+w$, $|\ip{u}{v}|=\|v\|\,\|\operatorname{proj}_v u\|\le\|u\|\,\|v\|$, equality iff $w=0$), using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Rebuilt with two-pass `pdflatex` (`0` overfull boxes), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Needspace before Def. 44 so its axiom list stays with its colon line.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- A figure caption no longer uses `orthogonal projection' (defined in Week 10); it names the decomposition $u=cv+w$.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
