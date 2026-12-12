# Packet Audit: MATH 110 Week 2 — Linear independence, span, bases, dimension (`2026-09-07-bases-dimension`)

- **Scope:** Week 2 (Notes Ch. 3–4, LADR 2A–2C, HW2; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 7–10`, `Prop. 8–17`, `Ex. 10–20`, `LADR 2.2–2.43`, `HW2 P1–P6`, `R1–R3`) preserve the verified packet structure and LADR 4e numbering (`2A–2C`).
- **Objectives:**
  1. Define linear combinations, span, linear independence, and bases (`Def. 7–8`), and prove unique coordinate representation (`LADR 2.28`).
  2. Prove the Linear Dependence Lemma (`Prop. 8`), reduction of spanning lists to bases (`Prop. 9`), the Steinitz exchange bound `len(independent) <= len(spanning)` (`Prop. 10`), and basis extension (`Prop. 11`).
  3. Prove basis length invariance (`Prop. 12`), define $\dim V$ (`Def. 10`), apply right-length basis tests (`Prop. 13`), prove subspace dimension bounds and complements (`Prop. 14`, `LADR 2.33`), and contrast $\dim_\RR\CC^n=2n$ with $\dim_\CC\CC^n=n$.
  4. Prove and apply $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$ (`Prop. 15–16`), the two-out-of-three complement criterion, and $\dim(\bigoplus U_k)=\sum\dim U_k$ (`Prop. 17`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-7`, `def-8`, `name-basis-unique-representation-ladr-2-28`, `prop-8`..`prop-11`, `def-9`, `fact-G1`..`fact-G3`), reduction/extension/$\FF_2$-vs.-$\RR$ examples -> `HW2 P1`, `HW2 P2`, `HW2 P3`.
  - Objective 3: Subsection 2.2 (`prop-12`, `def-10`, `prop-13`, `prop-14`, `name-every-subspace-has-a-complement`), $\CC^2$ over $\RR$/$\CC$, Taylor basis, and subspace-by-conditions examples -> `HW2 P4`, `HW2 P6`, `R2`, `R3`.
  - Objective 4: Subsection 2.2 (`prop-15`, `prop-16`, `name-complement-criterion`, `prop-17`, `ex-19`), Figure 1, plane-intersection and splitting examples -> `HW2 P5`, `R1`.
- **Prerequisites & Terminology:** Relies on Week 1 (`(W1)`–`(W3)`): subspaces, direct sums, and $\lambda v=0\implies\lambda=0$ or $v=0$. New terms: linear combination, span, finite-/infinite-dimensional, linearly independent/dependent, basis, coordinates, dimension, complement.
- **Provenance & Publication:** `HW2 P1`–`P6` (`LADR 2A.11, 2B.5, 2C.12` and standard Math 110 problems), `R1` (Practice Midterm 1 Q1), `R2`–`R3` (Midterm 1 review Ex. 1, 3). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 2 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract prose preserving all worked numbers (`v_1,v_2,v_3` dependence/span checks, `Ex. 19`); replaced `trivially` in `Prop. 14` proof with explicit reasoning; switched Figure 1 `\InkRegion[inkblue]` under blue plane $U$ to neutral `inkslate`, bumped `0.35pt` strokes to `0.5pt`, and upgraded `scriptsize` origin labels to `\footnotesize`; expanded `HW2 P1` and `HW2 P5` solutions into full steps.
  - SymPy verification: Verified `v_1-2v_2-v_3=0`, `(2,5,1)=2v_1+v_2`, `Ex. 19` intersection `(-1,0,1)` of `U` and `W`, `(2,3,5)=(2,3,2)+(0,0,3)`, `R1` decomposition `(0,1,1,0)+(2,0,2,0)=(2,1,3,0)`, and `R3` basis `x-1, x^2-2` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figure 1.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure after `Prop. 15–16` contrasting direct sum $U\oplus W$ in $\RR^2$ (unique $v=u+w$) against overlapping planes $U+W$ in $\RR^3$ ($U\cap W\neq\{0\}$, $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$), using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Rebuilt with two-pass `pdflatex` (`0` overfull boxes), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

Linked the bare `Week~1` with `\xweek{math110}{2026-08-31-sets-fields-subspaces}{Week~1}`. Rewrote the Prop.~10 caption so it states the exchange in one sentence (no trailing participle, and the old last line `$m\le n$.` is gone). Put a three-sentence ideabox immediately before the four-step exchange proof. No figure was added. `python -B scripts/verify_all.py` on this handout returned 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Restored the missing node name `(L0)` in the exchange-lemma figure (build had failed); label $W$ moved off the red line.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; the direct-sum equivalences are split over two aligned lines so they no longer overrun the margin.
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

- The first Motivation box (a list that reaches every vector exactly once) is now resolved right after the basis criterion, with the opening vectors $v_1,v_2,v_3$; the old resolution at Prop. 10 (which answered a different question) was rewritten as a plain remark.
- Removed forward references to Prop. 10 and Prop. 13 from the independence, span and extension method boxes; their content moved into the end-of-section Shortcuts (right-length shortcut now also covers "check independence instead of spanning" and "stop extending at $d$ vectors"; new "too many vectors" shortcut).
- Labelled the basis $1,x-a,\dots,(x-a)^n$ as Ex. 18 with a target and linked it; removed the source tag "Notes Ex. 18" from the example and the P6 hint.
- Fixed the malformed title "Complement criterion ... (Prop.~17]" to "Prop.~17: Complement criterion and dimension of a direct sum".
- Rewrote the three-lines caution so it names the mistake (inclusion--exclusion for three subspaces predicts 3) and shows the correct two-step count giving 2.
- Defined the axiom of choice where the existence of bases in general is mentioned (Zorn's lemma was undefined); clarified "direct exactly when independent" and the free-coefficient shortcut.
- Built with `python3 -B scripts/ink_figures.py handout.tex` and `pdflatex` twice for solutions (TEXINPUTS=.:templates//:), one build at a time; all exit 0. `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Every changed page rendered at 80 dpi and inspected (no overflow, split lists or stranded headings). No figure geometry changed. New numbers checked with sympy (nullspace and rank of the 2x3 matrix, inverse of the dual-basis matrix) or by hand (three-lines count 1+1-0+1-1=2; 3x+y=5(x)+(y-2x)). Cold read: every Motivation box is resolved by a \qlink sentence naming its concrete example; no forward references remain in the edited passages.

## Paragraph spacing (2026-12-11, lead)

- Removed the packet's own `\setlength{\parskip}{3pt}`, which overrode evan.sty's paragraph spacing; no other Math 110 handout sets it. Rebuilt with `ink_figures.py` and the pages viewed.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-07-bases-dimension` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-09-07-bases-dimension/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.
