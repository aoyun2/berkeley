# Packet Audit: MATH 54 Week 13 — Linear Systems and the Eigenvalue Method (`2026-11-16-linear-systems-eigenvalue-method`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (17 pp.), `solutions.pdf` (2 pp.).
  - Textbook & homework coverage: **Nagle Sections 9.1, 9.4–9.5**; HW12 (`Nagle 9.1`: #2, 4, 7, 12; `Nagle 9.4`: #1, 3, 7, 10, 14, 16, 21, 25, 31; `Nagle 9.5`: #12, 13, 17(a,b,c), 20, 25, 31, 35; plus `Nagle 4.5` linked to Week 12). Full `\begin{steps}` solutions with verification checks for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Convert higher-order ODEs, coupled springs, and mixing-tank models into first-order normal form $\vv x'=A(t)\vv x+\vv f(t)$ (`thm-nagle-9-2`, `prop-companion`, Figure 1, `P1`, `P2`).
  2. Test linear independence of vector functions and fundamental matrices via the Wronskian, existence/uniqueness, and Abel's formula (`name-wronskian-test`, `name-wronskian-solutions`, `thm-nagle-9-3`, `thm-nagle-9-4`, `prop-abel-formula`, `proof-existence`, `proof-abel-n`, `P3`, `P4`).
  3. Solve homogeneous constant-coefficient systems $\vv x'=A\vv x$ with distinct real eigenvalues or symmetric repeated eigenvalues (`thm-nagle-9-5`, `thm-nagle-9-6`, `ex-eig-2x2`, `ex-eig-3x3`, `ex-ivp-3x3`, `ex-sym-repeated`, `P5`, `P6`, `P8`), and handle defective repeated eigenvalues via generalized eigenvectors $(A-rI)\vv u_2=\vv u_1$ (`prop-double-eig-2nd`, `prop-u2-solvable-2x2`, `prop-triple-eig`, Figure 2, Figure 3, `P7`).
- **Pedagogical & Prose Revision (2026-12-05):**
  - Replaced redundant `qbox 1` + `\revisit` in Section 2.1 (normal form of mixing tanks) with direct motivating prose; retained Figure 1 and Section 2.3 phase-portrait motivation. Added direct verification checks to `P5`, `P6`, and `P7` in `solutions.tex`.
- **Figure & Visual Audit (2026-12-05):**
  - 3 `tikzpicture` figures inspected at 96 DPI and 240 DPI: switched Figure 1 `inkblue` water grain in tanks to neutral `inkslate` and converted tank/flow lines to `\InkStroke`; converted Figure 2 strokes to `\InkStroke`; rescaled Figure 3 panels internally (`scale=0.80` with scaled coordinates), bumped axis/trajectory strokes to `0.5pt+`, and upgraded `<8pt` labels to `\footnotesize`.
- **Verification Record (2026-12-05):**
  - SymPy verification of the Section 2.3 opening $2\times 2$ system, `ex-nonhom-ivp`, and `P3`, `P5`–`P8` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - `python -B scripts/check_handout.py`: `0 findings`.

## 2026-12-08 visual-pass repair
- Displayed the fundamental theorem and the integral comparison, rewrote the generalized-eigenvector sentences as ordinary prose, and escaped the raw ampersand in the bounds bullet so the packet compiles.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Prerequisite displays split over three lines (margin overflow); spring example moved after the companion-system theorem it applies; origin labels moved off trajectories.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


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

## Refinement pass (2026-12-11)

- Removed "Definition (...)" and "Why first-order normal form works:" labels; merged the two paragraphs that derived $A\vv u=r\vv u$ twice.
- The qlink after the Wronskian test now points at the question it answers (checking a single instant); the "used for ... earlier weeks" sentence says which statements follow.
- Caption: sink/source trajectories are tangent to the slow eigendirection $\vv u_1$ (was "direction $r_1$").
- New edge case: Example "A triple eigenvalue with a two-dimensional eigenspace" (target ex-triple-two-eigvecs): guessing $\vv u_1$ first can fail (the caution's $\vv e_3$), so choose $\vv u_2$ with $N\vv u_2\neq\vv 0=N^2\vv u_2$ and set $\vv u_1=N\vv u_2$; howto edge cases point to it and to the triple-chain proposition.
- Verified with numpy: eigenpairs of the $3\times3$ examples, $\det M=4$, $W(0)=-3$, the nonhomogeneous IVP, the $3\times3$ IVP constants $(0,1,-1)$, the symmetric repeated example, the defective example; solutions P1--P8 checked by hand and substitution.

- Build and checks (2026-12-11): built with `scripts/ink_figures.py` (handout; drills-solutions and cheat sheet as plain 2-pass) and `pdflatex` twice for solutions; `python3 -B scripts/check_handout.py` on every .tex in this folder: 0 findings (excluding terms-block-stale, regenerated by the lead). Changed pages viewed at 70--75 dpi; no overflow, collisions or split boxes found.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

- `solutions.tex`: each problem written in the form it needs (paragraph, display chain, case list or numbered steps); `\idea` lines and the closing check on every problem removed; every intermediate matrix and value kept. No answer changed.
- Verified every stated number with sympy against the handout problem statements.
- `python -B scripts/check_handout.py` on this folder: 0 findings. `bash build.sh` rc=0; pages inspected at 70 dpi.
- `python -B scripts/verify_all.py semesters/2026-fall`: 136 packets, 0 findings.

## 2026-12-18 revision

Use initial columns to test independence and handle repeated eigenvalues.

Rebuilt both PDFs with `python -B scripts/ink_figures.py` and inspected the rendered pages. Both `python -B scripts/check_handout.py` and `python -B scripts/verify_all.py` reported 0 findings for this folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 2 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
