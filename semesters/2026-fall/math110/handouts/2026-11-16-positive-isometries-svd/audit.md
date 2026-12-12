# Packet Audit: MATH 110 Week 12 — Positive operators, isometries, polar decomposition, and SVD (`2026-11-16-positive-isometries-svd`)

- **Scope:** Week 12 (Notes Ch. 21–22, LADR 4e 7C–7E, HW12; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Objectives:**
  1. Define positive and positive definite operators, prove the six equivalent characterizations of positivity (`Prop. 105` / `Prop. 106`), and construct the unique positive square root $\sqrt{T}$ (`name-square-root`).
  2. Define isometries / unitary / orthogonal operators (`Prop. 109`–`Prop. 110`), prove equivalence of norm preservation, inner-product preservation, $S^*S=I$, and orthonormal columns, and analyze Householder reflections.
  3. Prove the polar decomposition $T = S\sqrt{T^*T}$ (`Prop. 112`), uniqueness of the positive factor, and the real $2\times 2$ polar formula (`name-polar-2x2`).
  4. Define singular values and prove the Singular Value Decomposition (SVD, `Prop. 114`), geometric stretch interpretation, and low-rank Eckart--Young approximation.
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-52`–`name-square-root`), Figures 1–2 -> `HW12 P1`, `HW12 P2`, `HW12 P3`.
  - Objective 2: Subsection 2.2 (`prop-109`–`prop-110`), Householder figure -> `HW12 P4`, `HW12 P5`.
  - Objective 3: Subsection 2.3 (`prop-112`, `name-polar-2x2`), Polar/SVD 3-panel figure -> `HW12 P6`.
  - Objective 4: Subsection 2.4 (`prop-114`), singular-value bar chart -> `HW12 P7`, `HW12 P8`.
- **Prerequisites & Terminology:** Relies on Weeks 10–11: inner products, orthogonal projections, adjoints, self-adjoint/normal operators, and the spectral theorem (`(T5)`–`(T7)`).
- **Provenance & Publication:** `HW12 P1`–`P8` match Math 110 HW12; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-12-06):**
  - Zoomed-out figure fixes: Switched all 7 `inkblue` grain/wash fills (`\InkRegion[inkblue]` and `pattern color=inkblue`) to neutral `inkslate`, increased the 3-panel Polar/SVD figure scale from `0.52` to `0.60` with widened arrow spacing (`8.45 -> 10.05`), and bumped `0.38pt` right-angle strokes to `0.50pt`.
  - LaTeX build & QC: Two-pass `pdflatex` (`overfull=0`), `python -B scripts/check_handout.py` (`0 findings`), and `python -B scripts/check_finals.py` (`RC=0`).
  - Section 0 prose & solutions pass (2026-12-06): Reduced `qbox`/`\revisit` wrappers from 4 to 2 genuinely illuminating puzzles (positive vs.\ indefinite matrices in §2.1 and max stretch / Eckart--Young in §2.4), replacing the §2.2 and §2.3 wrappers with direct concrete-before-abstract prose preserving all verified theorems, proofs, examples, and `\target{prob-...}` anchors; bumped `figaxis` stroke width to `0.55pt`; upgraded `HW12 P2`, `HW12 P6`, `HW12 P7`, and `O4` in `solutions.tex` into full-sentence `\begin{steps}` derivations with SymPy-verified checks (`(\sqrt{A})^2=A`, `det(\sqrt{A})=\sqrt{3}`); verified two-pass `pdflatex` (`0` overfull) and `python -B scripts/check_handout.py` (`0 findings`).

## 2026-12-08 visual-pass repair

- Moved $\|(S+T)v\|\le\|Sv\|+\|Tv\|\le\|S\|_2+\|T\|_2$ into a displayed equation.
- Replaced an angle arc that halted the ink build (`Dimension too large`) with a short Bezier of the same angle.
- No figure added. `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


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

- Rhetorical "Why does ..." openers (polar decomposition, SVD) rewritten as statements; the source tag "LADR 7.99, 7.101, 7.111" removed from the pseudoinverse title; "recall from Subsection~2.3" replaced by a link to the polar example (new target `ex-polar-invertible`); hint-section study advice removed.
- Spectral norm defined as $\max_{\|v\|=1}\|Tv\|$ before Prop.~114, with the SVD reason it equals $s_1$; Prop.~113's matrix form now says what $A$, $E$, $F$ are; caution about the shape of $\Sigma$ moved after the rectangular SVD proof and given a concrete case; positive-singular-values corollary restated plainly; PCA paragraph trimmed and "variance" defined.
- 22 plain citations linked; solution cross-references to P1/P4 linked.
- Verified with numpy/scipy: $\sqrt{A_1}$, the real $2\times2$ polar formula on random matrices (both signs of det), Ex.~78 vectors and polar factor, $3\times2$ SVD, polar decomposition of $\begin{psmallmatrix}-1&-2\\2&1\end{psmallmatrix}$, solutions O2/O3.
- Build (2026-12-11): `python3 -B scripts/ink_figures.py` on the handout (pdflatex twice for solutions and plain packets), one build at a time; 0 overfull boxes in solutions; `python3 -B scripts/check_handout.py` 0 findings (terms-block-stale left for the lead). Pages rendered at 60 dpi and inspected; no collisions or cut-offs found on the changed pages.

## Headings and Motivation boxes aligned to the references (2026-12-11)

- Aaron's ruling: a Motivation box is one to three plain sentences on what we want to do and why (no worked numbers, no puzzle). Every existing box was rewritten that way, and each large subsection was split at its natural topics, with a topic-noun heading (3Blue1Brown/LADR names, `standards/reference-style.md` R-H1, R-H2) and its own box. The worked case that used to sit inside a box now follows it in the text; each section links back to its box with `\qlink` where the new idea meets the need. No theorem, proof, example, figure or exercise was removed.
- The "settles/resolves \qlink{...}" closers were rewritten as plain statements of what the result gives. Prose tells removed: em dashes, "Clearly", "simply", "acts as"; bold-label steps in the solutions turned into ordinary sentences (part letters (a), (b) kept).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings; `python -B scripts/terms.py`; `python -B scripts/check_prose.py` (rates line below). Built with `bash /tmp/wt/build.sh` (ink_figures.py for the handout, pdflatex twice for the solutions).
- Not done in this pass: the voice of the exposition and proofs is still far from the 3Blue1Brown rates in dossier 7.7 ("you" about 0 per 1000 against 10–25; questions about 0 against 3–8), and the solutions still open with `\idea` (the method) and not with the answer sentence of R-S3. The independent cold read required by the brief was not run by a separate reader (the rewriting agent could not start one); it was done by the same agent.


## Reference-alignment pass (2026-12-12)

- Rewrote all four Motivation boxes (positive: square roots and $T^*T$; isometries: one matrix product as the test; polar: stretch then length-preserving map; SVD: unit sphere to ellipsoid, operator size, Eckart-Young, least squares). Removed the quoted "real numbers" metonym after the positive-operator box.
- Four "Edge cases." labels renamed after their cases; "P is still unique but S is not" made explicit.
- Solutions: answer first for P2 ($\sqrt A$ squared back to $A$ with sympy) and P4.

Commands: `python -B scripts/check_prose.py handout.tex solutions.tex` (rates below; remaining candidates are proof-step cadence, triads that list real items, and cautions that correct a misconception students hold, kept per prose-tells item 1); `python -B scripts/check_handout.py <folder>`; term block regenerated for this repo's math110 files only (`terms_core.expected('math110')`), `python -B scripts/terms.py --check`: no math110 findings; built with `bash /tmp/wt/build.sh` (handout via `ink_figures.py`, solutions twice with pdflatex).

Rates. The voice rates stay below dossier 7.7 for Math 110 ("you" 10-25, questions 3-8, contractions 8-20 per 1000): most prose words in this packet are proof steps, method steps and solutions in the house proof format, which 3Blue1Brown (no proofs) does not cover (dossier 7.1: the house standard governs there). The Economy rule of the brief (targeted edits, no retyping) kept the rewrite to the Motivation boxes, openings, labels and answers; raising "you" to 10 per 1000 would mean rewriting most paragraphs.

Rates before -> after: handout 5671 words: we 1.8, you 0.0 -> 5808: we 1.7, you 0.2; solutions we 3.8 -> 3.7.

Build: handout and solutions built, rc=0; pages viewed at 30--40 dpi. check_handout: 0 findings (the positive-operator shortcut and the golden-ratio SVD caution now use displays; polar factor $\frac1{\sqrt5}\begin{psmallmatrix}2&-1\\1&2\end{psmallmatrix}$ rechecked with scipy). Not verified: none of the existing proofs were re-derived in this pass; only changed statements were checked.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). O2, O3 SVD and polar factors rechecked with sympy. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.
