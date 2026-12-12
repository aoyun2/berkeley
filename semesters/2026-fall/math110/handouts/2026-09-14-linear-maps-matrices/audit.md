# Packet Audit: MATH 110 Week 3 — Linear maps, null space and range, matrices (`2026-09-14-linear-maps-matrices`)

- **Scope:** Week 3 (Notes Ch. 5–6, LADR 3A–3C, HW3; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `figures.tex`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 11–20`, `Prop. 18–27`, `Ex. 21–33`, `LADR 3.1–3.58`, `HW3 P1–P7`, `R1–R4`) preserve the verified packet structure and LADR 4e numbering (`3A–3C`).
- **Objectives:**
  1. Test linearity (`Def. 11`), verify the vector space and algebra rules for $\LL(V,W)$ (`Prop. 18–19`), and construct linear maps by specifying values on a basis (`Prop. 21`, Linear Map Lemma) or on direct summands (`Prop. 20`).
  2. Compute bases of $\nul T$ and $\range T$, apply the injectivity/surjectivity tests (`Prop. 22–23`), and prove and apply the Fundamental Theorem of Linear Maps / Rank--Nullity (`Prop. 24`, final-exam Bookwork B1) and its equal/unequal-dimension corollaries (`Prop. 25`).
  3. Construct the matrix $\MM(T,B,C)$ (`Def. 17`), prove $\MM(Tv)=\MM(T)\MM(v)$, $\MM(ST)=\MM(S)\MM(T)$ (`Prop. 27`), and $\dim\LL(V,W)=(\dim V)(\dim W)$ (`Prop. 26`).
  4. Factor $A=CR$ to prove column rank equals row rank (`LADR 3.56–3.58`), solve linear systems over $\FF$ and $\FF_2$, and model Markov chains with column-stochastic matrices (`Ex. 33`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-11`..`def-13`, `prop-18`..`prop-21`, `fact-H1`), shift/model/non-commuting examples -> `HW3 P4`.
  - Objective 2: Subsection 2.2 (`def-14`, `def-15`, `prop-22`..`prop-25`), Figure 1, differentiation/$P$-vs.-$N$ examples -> `HW3 P1`, `HW3 P2`, `HW3 P3`, `R2`, `R4`.
  - Objective 3–4: Subsection 2.3 (`def-16`..`def-20`, `prop-26`, `prop-27`, `name-column-rank-equals-row-rank`, `name-solution-set-of-a-linear-system`, `ex-28`, `ex-33`), Figure 2, $\FF_2$/Markov/rank-2 examples -> `HW3 P5`, `HW3 P6`, `HW3 P7`, `R1`, `R3`.
- **Prerequisites & Terminology:** Relies on Weeks 1–2 (`(W1)`–`(W4)`): subspaces, direct sums, bases, thinning/extending, dimension shortcuts, and product rule (`H1`). New terms: linear map, operator, restriction, null space/nullity, range/rank, matrix, coordinate column, permutation matrix, column/row rank, stochastic matrix.
- **Provenance & Publication:** `HW3 P1`–`P7`, `R1`–`R2` (Practice Midterm 1 Q3, Q4d), `R3`–`R4` (Midterm 1 review Ex. 2, 6). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 3 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract prose; cleared both baseline `check_handout.py` findings in `figures.tex:46` (`arrow-touches-box`, `arrow-leaves-box-border`) by adding `shorten <=3pt, shorten >=3pt` and `\InkLabel` halos while preserving all 3 `tikzpicture` environments (total figure count = 5 unchanged); switched Figure 2 `C`/`R` grain from `inkblue` to neutral `inkslate`, bumped `0.35pt`/`0.4pt`/`0.45pt` strokes to `0.5pt`, and upgraded `scriptsize` diagram labels to `\footnotesize`; expanded `R2`, `R3`, `R4` solutions into full step-by-step derivations.
  - SymPy verification: Verified `Ex. 28` & `Ex. 31` evaluation matrix times `(1,2,1,0)^T = (4,2i,0,-2i)^T`, `A=CR` rank-2 factorization, `Ex. 33` Markov powers and stationary vector `(1/4,1/2,1/4)^T`, `HW3 P5` matrix and null space, `HW3 P6` four solutions over $\FF_2$, and `R1` matrix in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–2.

## 2026-12-08 visual-pass repair

Inserted an ideabox immediately before the four-step proof that $\LL(V,W)$ is a vector space and that composition distributes. No figure was added. `python -B scripts/verify_all.py` on this handout returned 0 findings.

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


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.


## Clarity pass for study (2026-12-11)

- Rewrote the three Motivation resolutions in plain words, naming the concrete example each one answers; removed the forward references to Prop. 25 and Prop. 27 from them.
- Added the missing resolution of the Motivation's second expectation (no injective map $\RR^5\to\RR^2$) after Prop. 25.
- Defined Markov chain at the start of the stochastic-matrix paragraph.
- Exercise P3: replaced "Compare with Homework 2" by a link to Week 2, Exercise P6.
- Built with `python3 -B scripts/ink_figures.py handout.tex` and `pdflatex` twice for solutions (TEXINPUTS=.:templates//:), one build at a time; all exit 0. `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Every changed page rendered at 80 dpi and inspected (no overflow, split lists or stranded headings). No figure geometry changed. New numbers checked with sympy (nullspace and rank of the 2x3 matrix, inverse of the dual-basis matrix) or by hand (three-lines count 1+1-0+1-1=2; 3x+y=5(x)+(y-2x)). Cold read: every Motivation box is resolved by a \qlink sentence naming its concrete example; no forward references remain in the edited passages.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-14-linear-maps-matrices` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-09-14-linear-maps-matrices/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.
