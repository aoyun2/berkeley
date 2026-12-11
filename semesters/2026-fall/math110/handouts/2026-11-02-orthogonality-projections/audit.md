# Packet Audit: MATH 110 Week 10 — Orthogonality, projections, and best approximation (`2026-11-02-orthogonality-projections`)

- **Scope:** Week 10 (Notes Ch. 18, LADR 4e 6B–6C, HW10; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Objectives:**
  1. Define orthonormal lists and bases (`Def. 46`), prove the Pythagorean coordinate norm identity, linear independence, Bessel's inequality, Fourier expansion, Parseval's identity (`Props. 84–86`), and Euler's Basel sum $\sum_{n\ge 1}1/n^2=\pi^2/6$.
  2. Prove and execute the Gram--Schmidt procedure (`Prop. 87`), prove existence/extension of orthonormal bases and Schur's complex upper-triangular orthonormal basis theorem (`LADR 6.35–6.38`).
  3. Prove and apply the Riesz representation theorem (`Prop. 88`) to compute representing vectors in orthonormal and non-orthonormal bases.
  4. Define orthogonal complements $U^\perp$ (`Def. 47`), prove $V=U\oplus U^\perp$, $\dim U^\perp=\dim V-\dim U$, $(U^\perp)^\perp=U$, and $(U\cap W)^\perp=U^\perp+W^\perp$ (`Props. 89–90`).
  5. Define the orthogonal projection $P_U$ (`Def. 48`), prove its nine characterizing properties and norm-reducing projector equivalence (`Props. 91–92`, `Norm-reducing idempotents`), prove the best-approximation theorem (`LADR 6.61`), and construct/apply the pseudoinverse $T^\dagger$ (`LADR 6.67–6.70`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-46`–`prop-87`, `prop-basel`), Method box (`How to run Gram--Schmidt`), `Ex. 70`, Figure 1 -> `HW10 P1`.
  - Objective 3: Subsection 2.1 (`prop-88`), Method box (`How to find the vector...`), Evaluation example -> `HW10 P6`.
  - Objective 4–5: Subsection 2.2 (`def-47`–`name-best-approximation`), Method boxes, `Ex. 71`, Normal-equations & Least-squares examples, Figures 2–3, Proofs section -> `HW10 P2`, `HW10 P3`, `HW10 P4`, `HW10 P5`, `HW10 P7`, `O1`, `O2`, `O3`.
- **Prerequisites & Terminology:** Relies on Weeks 2, 3, 7, 9 (`(T1)`–`(T3)`): inner product axioms, Cauchy--Schwarz, Pythagorean theorem, rank--nullity, dimension shortcuts, and upper-triangular matrices. New terms: orthonormal list/basis, Kronecker delta $\delta_{ij}$, Bessel's inequality, Parseval's identity, Gram--Schmidt procedure, Schur's theorem, Riesz representation, orthogonal complement $U^\perp$, orthogonal projection $P_U$, best approximation, normal equations, pseudoinverse $T^\dagger$, least-squares solution.
- **Provenance & Publication:** `HW10 P1`–`P7` match Math 110 HW10, and `O1`–`O3` provide exam practice on $L^2$ approximation, projections, and reflections. Per `handout-standard.md` §5b, MATH 110 homework solutions are included; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-12-05):**
  - Mathematical checks: Gram--Schmidt bases on $\PP_2(\RR)$ (`Ex. 70`, `HW10 P1`), best approximations (`Ex. 71`, `O1`), Riesz functional (`HW10 P6`), and least-squares solutions verified in Python/SymPy (`python -B`).
  - Pedagogical & lint fixes: Replaced formulaic §2.1 and §2.2 `qbox`/`\revisit` wrappers with direct motivating prose and concrete coordinate/projection checks; switched Figs. 1–2 `inkblue` plane regions behind blue vectors (`e_1, e_2, P_U v`) to `inkslate`, bumped sub-`0.5pt` figure strokes to $\ge 0.50\text{pt}$, and upgraded `<8pt` diagram labels to `\footnotesize`; expanded all `solutions.tex` items into full-sentence `\begin{steps}` derivations with sanity checks.
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull boxes, `0` undefined refs); `python -B scripts/check_handout.py` returned `0 findings`; visual verification at 96 DPI and 240 DPI confirmed crisp rendering.

## 2026-12-08 visual-pass repair

- Replaced the caption verb "kills" with "eliminates".
- Kept section 2 with the subsection that follows it, so the section heading is not the last line of the page.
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

- Props. 84-86 split into two boxes (84-85: norms and independence; 86: Bessel and Parseval, parts (c)-(d)) with the idea for each, so Bessel cited as Prop. 86(c) is now correct.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- The normal equations use the conjugate transpose $\overline A^{\mathsf T}$ written out, since the adjoint $A^*$ is defined in Week 11.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
