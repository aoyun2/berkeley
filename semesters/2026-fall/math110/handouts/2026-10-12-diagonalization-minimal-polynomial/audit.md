# Packet Audit: MATH 110 Week 7 — Diagonalizability and the minimal polynomial (`2026-10-12-diagonalization-minimal-polynomial`)

- **Scope:** Week 7 (Notes Ch. 12–13, LADR 5C, 5D, 5B, HW7; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, auxiliary fragments `computations.tex`, `exam-practice.tex`, `exam-solutions.tex`, `gcd-worked.tex`, `interpolation.tex`, `relations.tex`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 33–36`, `Prop. 59–68`, `Ex. 53–60`, `F1–F11`, `LADR 5.14–5.67`, `HW7 P1–P7`, `M1–M5`, `M9`) preserve the verified packet structure and LADR 4e numbering (`5B–5D`).
- **Objectives:**
  1. Characterize upper-triangular matrices via invariant flags (`Def. 33`, `Prop. 59`), identify eigenvalues as diagonal entries (`Prop. 60`), and prove upper-triangularization over $\CC$ (`Prop. 61`) and split-minimal-polynomial equivalence (`LADR 5.40, 5.44`).
  2. Characterize diagonalizability via $\bigoplus E(\lambda_i,T)=V$ and $\sum\dim E(\lambda_i,T)=\dim V$ (`Def. 34`, `Prop. 62–63`), and apply the Gershgorin Disk Theorem (`LADR 5.66–5.67`).
  3. Compute $T^kv$ in closed form via eigenmodes (`Prop. 64`) for Markov chains, spectral gaps, PageRank, and Fibonacci sequences.
  4. Define the minimal polynomial $m_T$ (`Def. 35–36`), prove divisibility $q(T)=0\iff m_T\mid q$ (`Prop. 65`), roots equal eigenvalues (`Prop. 66`), $\deg m_T\le\dim V$ (`Prop. 67`, final-exam Bookwork B3), and diagonalizability $\iff m_T$ splits into distinct linear factors (`Prop. 68`) via Lagrange eigenspace projections (`F9`).
  5. Apply minimal-polynomial properties (`F1–F11`: polynomial inverses, block matrices, similarity/transpose/dual invariance, shifts/scalings/inverses, cyclic vectors, real vs. complex, repeated roots via $\gcd(p,p')$, odd-dimensional real operators) and compute $m_A$ and $A^k$ (`Methods 1–7`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-33`, `prop-59`..`prop-61`, `ex-54`), Figure 1, differentiation and rotation counterexample -> `HW7 P2`, `M2`.
  - Objective 2: Subsection 2.2 (`def-34`, `prop-62`, `prop-63`, `name-gershgorin-disk-theorem`, `ex-55`), Figure 2 (Gershgorin disks), repeated-eigenvalue examples -> `HW7 P1`, `HW7 P5`, `HW7 P6`, `M1`.
  - Objective 3: Subsection 2.3 (`prop-64`), Markov chain, spectral gap, PageRank, and Fibonacci examples -> `M9`.
  - Objective 4–5: Subsection 2.4 (`def-35`, `def-36`, `prop-65`..`prop-68`, `F1`–`F11`, `Methods 1–7`), Figure 3 (Lagrange interpolation), worked examples for all 7 methods and $A^k$ -> `HW7 P3`, `HW7 P4`, `HW7 P7`, `M3`, `M4`, `M5`.
- **Prerequisites & Terminology:** Relies on Weeks 1–6 (`(T1)`–`(T10)`): rank--nullity, dimension shortcuts, polynomials in $T$, division algorithm, Fundamental Theorem of Algebra, change of basis, quotient operator. New terms: upper-triangular/diagonal matrix, diagonalizable, eigenbasis, geometric multiplicity, Gershgorin disk, eigenmode, spectral gap, minimal polynomial, annihilate, cyclic vector, companion matrix.
- **Provenance & Publication:** `HW7 P1`–`P7`, `M1`–`M5`, `M9` (standard Math 110 / LADR 5B–5D problems). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 4 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract prose; removed forward reference to $m_A$ in Subsection 2.2 method box; replaced `the same argument` / `is clear` in `Prop. 60`, `Def. 36`, `LADR 5.40`, and `F11` with explicit steps; switched Figure 1 `\InkRegion[inkblue]` to neutral `inkslate`; fixed Figure 2 (`scale=0.52` $\to$ `0.65`, `pattern color=inkblue` $\to$ `inkslate`, and upgraded `scriptsize`/5pt subscript labels to `\footnotesize`); bumped `0.35pt`/`0.42pt` strokes to `0.5pt` and upgraded Figure 3 `scriptsize` labels to `\footnotesize`; expanded `HW7 P2`, `HW7 P5`, `HW7 P6`, `HW7 P7`, `M3`, `M4`, `M5`, and `M9` solutions into full step-by-step derivations.
  - SymPy verification: Verified Gershgorin eigenvalues of `A = [[-3+3i,3,0],[2,2+4i,2],[0,2,7-i]]`, `Prop. 64` Markov chain `P^k p_0`, Method 2/3/4/5/6 minimal polynomials, `A^5 = [[9,20],[-5,-11]]` and `[[41,40],[40,41]]`, `HW7 P3` factorization, `HW7 P6` minimal polynomial `(x-2)^2(x-3)`, `M1` minimal polynomials, and `M9` `A^-1` and `A^3 = 27A+10I` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–3.

## 2026-12-08 visual-pass repair

- Rephrased the F7 orbit caption so it renders as one line. The previous last line was the widow "mT (F7)."
- Moved the cubic formula above the local max and the simple-root label left of the crossing at $-2$, both with `\InkLabel`.
- No figure added. `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Needspace before Prop. 61 reduced from 26 to 16 lines so the theorem no longer leaves a third of a page empty.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- P1 states its matrices and questions directly instead of referring to Homework 6.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Monic and nilpotent are defined where they first appear.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
