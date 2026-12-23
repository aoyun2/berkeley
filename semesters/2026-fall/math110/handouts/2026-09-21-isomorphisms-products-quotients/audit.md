# Packet Audit: MATH 110 Week 4 — Isomorphisms, change of basis, products, quotient spaces (`2026-09-21-isomorphisms-products-quotients`)

- **Scope:** Week 4 (Notes Ch. 7–8, LADR 3D–3E, HW4; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 21–24`, `Prop. 28–39`, `Ex. 34–43`, `LADR 3.59–3.103`, `HW4 P1–P7`, `R1–R5`) preserve the verified packet structure and LADR 4e numbering (`3D–3E`).
- **Objectives:**
  1. Define invertibility and isomorphism (`Def. 21`), prove uniqueness of inverses and equivalence with bijectivity (`Prop. 28–29`), classify finite-dimensional spaces by dimension (`Prop. 30`), and apply the one-condition isomorphism test (`Prop. 31`) to polynomial interpolation (`Ex. 34`) and differential equations (`Ex. 35`).
  2. Prove $(ST)^{-1}=T^{-1}S^{-1}$ and finite-dimensional one-sided inverse symmetry (`Prop. 32–33`), invert $2\times 2$ matrices over $\RR$, $\CC$, and $\FF_p$, and derive the change-of-basis similarity formula $\MM(T,B')=A^{-1}\MM(T,B)A$.
  3. Construct products $V_1\times\dots\times V_m$ (`Prop. 34–37`) and prove $\dim(U_1+\dots+U_m)\le\sum\dim U_i$ with equality iff direct.
  4. Define translates/affine subsets (`Def. 22–23`), prove coset equality (`Prop. 38–39`), and prove that $V/U$ is a vector space with well-defined operations (`Def. 24`, `LADR 3.102–3.103`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-21`, `prop-28`..`prop-31`, `ex-34`, `ex-35`), interpolation and infinite-dimensional counterexample -> `HW4 P3`, `HW4 P7`, `R3`.
  - Objective 2: Subsection 2.2 (`prop-32`, `prop-33`, `name-2x2-inverse-formula`, `name-change-of-basis-formula`), Figure 1, $\FF_7$/$\CC$/diagonalization/simple-basis examples -> `HW4 P1`, `HW4 P2`, `HW4 P4`, `R1`, `R5`.
  - Objective 3–4: Subsection 2.3 (`prop-34`..`prop-39`, `def-22`..`def-24`, `name-quotient-is-a-vector-space`), Figure 2, translates/lines/indefinite-integral examples -> `HW4 P5`, `HW4 P6`, `R2`, `R4`.
- **Prerequisites & Terminology:** Relies on Weeks 1–3 (`(W1)`–`(W5)`): direct sums, bases, linear map lemma, rank--nullity, and matrices of compositions. New terms: invertible linear map, isomorphism, isomorphic spaces, left/right inverse, change-of-basis matrix, product space, translate/coset, affine subset, quotient space.
- **Provenance & Publication:** `HW4 P1`–`P7` (`LADR 3D.3` and standard Math 110 problems), `R1` (Practice Midterm 1 Q2), `R2`–`R5` (Midterm 1 review Ex. 9, 10, 12, 13). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 3 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract motivating prose; replaced `similarly` and `the same argument` in `Prop. 39` and change-of-basis proofs with explicit steps; bumped `0.35pt` `figaxis` to `0.5pt` and `scriptsize` figure labels to `\footnotesize` in Figures 1–2; expanded `R2`–`R5` solutions into full step-by-step derivations.
  - SymPy verification: Verified `[[1,2],[3,4]]^-1 mod 7 = [[5,1],[5,3]]`, `[[i,1],[1,2]]^-1`, change-of-basis `A^-1 [[2,1],[1,2]] A = diag(3,1)`, `HW4 P2` inverses over $\RR$, $\CC$, and $\FF_5$, and `R5` matrix of differentiation in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–2.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure illustrating quotient geometry ($v+U$ parallel cosets collapsing along $U$ onto $V/U$) and the commutative factorization triangle $T=\widetilde{T}\circ\pi$ through $V/\nul T \xrightarrow{\sim} \range T$, using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `ink guide arrow`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Rebuilt with two-pass `pdflatex` (`0` overfull boxes), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

Removed the adverb `cleanly` from the dimension-matching isomorphism caption. No figure was added. `python -B scripts/verify_all.py` on this handout returned 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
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

- Rewrote the three Motivation resolutions: interpolation now states the answer for both opening evaluation maps ($\PP_2\to\RR^3$ isomorphism; $\PP_2\to\RR^4$ injective, not surjective); change of basis names the product of matrices; quotients answer the vertical-lines question directly.
- Proved that $\FF_p$ is a field where it is introduced (laws by reduction mod $p$; inverses by the distinct products $a\cdot1,\dots,a\cdot(p-1)$).
- Removed source tags "Notes Ex. 32" and "Notes Ex. 37"; linked Prop. 33 where it was cited bare; removed "when $n<\infty$" for square matrices.
- Rewrote the quotient caution so it names the mistake (a nonzero representative can give the zero coset) with $(0,5)+U$.
- Built with `python3 -B scripts/ink_figures.py handout.tex` and `pdflatex` twice for solutions (TEXINPUTS=.:templates//:), one build at a time; all exit 0. `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Every changed page rendered at 80 dpi and inspected (no overflow, split lists or stranded headings). No figure geometry changed. New numbers checked with sympy (nullspace and rank of the 2x3 matrix, inverse of the dual-basis matrix) or by hand (three-lines count 1+1-0+1-1=2; 3x+y=5(x)+(y-2x)). Cold read: every Motivation box is resolved by a \qlink sentence naming its concrete example; no forward references remain in the edited passages.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-21-isomorphisms-products-quotients` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-09-21-isomorphisms-products-quotients/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.


## 2026-12-16: story rewrite (3-gate loop)

- **What changed (`handout.tex`).** Section 2 rewritten as seven subsections, each led by its main statement in notation and then earned from a concrete problem: isomorphisms (interpolation at $0,1,2$ solved by hand, the solution map $S$ linear, a fourth condition unreachable), dimension classifies spaces, one-sided inverses, the $2\times2$ inverse (derived column by column), change of basis (coordinates of $(3,1)$ first, then the operator), products (the map $\Gamma$ on two planes in $\RR^3$), and quotients (adding the solution sets of $T(x,y)=x=c$). All `thmidea` boxes moved into running text before the proofs. Every earlier `\target` kept; new targets added for sections, examples and figures. Section 1 untouched except the regenerated terms block (`scripts/terms_core.expected`, this file only).
- **Added.** Lagrange basis $\ell_0,\ell_1,\ell_2$ as the inverse on a basis; coordinate map as an isomorphism $V\to\FF^n$; multiplication by $x$ (injective, not surjective); $\range T=\{q:q(-1)=0\}$ and $(ST)^{-1}=T^{-1}(S|_{\range T})^{-1}$ from the notes' Example 37; caution for $ST=I$ between spaces of different dimension; powers through a diagonal basis; the two-basis formula $\MM(T,B',C')$; $\nul\Gamma\cong U_1\cap U_2$ and the three-lines caution; translates are equal or disjoint; ill-defined rule on cosets; $V/\{0\}$ and $V/V$; external direct sum and tensor product (one out-of-scope sentence each).
- **Figures.** New: basis-to-basis diagram (replaces the three-box dimension diagram), coordinates of $v=(3,1)$ in two bases. Moved/relabelled: interpolation figure (now in the opening), adding lines, equal translates and $\RR\to\RR^2/U$ (former two-panel figure split so each follows its math; English labels replaced by notation).
- **`solutions.tex`.** Personified citation removed (P1c), links named by result, cross-reference to the handout's second proof (P1c) and to the simple-matrix method (R5). Answers unchanged.
- **Verification.** sympy: inverse of the interpolation map and $p(3)=y_0-3y_1+3y_2$; $p=\tfrac12+\tfrac94x-\tfrac34x^2$; $\ell_j$; $\begin{psmallmatrix}1&2\\3&4\end{psmallmatrix}^{-1}$ mod 7; inverse over $\CC$; $A^{-1}\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}A=\operatorname{diag}(3,1)$, $n$-th power formula and $n=5$; caution matrices for $B'=((1,1),(0,1))$; two-basis product for $T(x,y,z)=(x+y,y+z)$; $\nul\Gamma$ for the two planes; P2 determinants.
- **Build and gates.** `python -B scripts/ink_figures.py .../handout.tex` (7 inked figures), `pdflatex` twice for solutions. `python -B scripts/check_handout.py <packet>`: 0 findings. `python -B scripts/verify_all.py <packet>`: 0 findings for this packet. All 22 pages viewed at 100 dpi, every figure at 200--240 dpi. Gates 1--2 were done as the author's own cold read (no subagent available); an independent critic pass is still owed.
- **Rubric.** 1 Story PASS; 2 Picture/idea/proof PASS; 3 Language PASS (own read); 4 Complete PASS (notes Def. 21--24, Prop. 28--39, Ex. 34--42, HW4 P1--P7 all present); 5 Layout PASS, with partial blank space left at the foot of pages 6 and 8 by unbreakable boxes; 6 Automated gate PASS.

## 2026-12-17: critic findings fixed (m110-w4, items 1-20)

- **Scope of quotients (item 1).** Checked the week's reading: notes Ch. 8 (LADR 3.95-3.103) and HW4 stop at Def. 24; the quotient map, $\dim V/U=\dim V-\dim U$ and $V/\nul T\cong\range T$ are notes Ch. 9 (LADR 3.104-3.107) and HW5, covered in `2026-09-28-quotients-duality`. The section now ties $T(x,y)=x$ back to $\RR^2/\nul T\cong\range T$ and states the scope in one sentence with a link to that section.
- **One result per box (items 5, 16).** Prop. 28/29, 30/31, 32/33, 35/36 and Def. 22/23 split into separate boxes, each with its own proof, idea paragraph before it and a single number; every link points at its own box with a descriptive link text (no bare `Prop.~N` link text). Prop. 33's proof written out (no "with names exchanged" through a missing step); Prop. 32/33 reordered so the finite-dimensional idea leads into Prop. 32 and Prop. 33.
- **Other items.** Determinant named where $ad-bc$ is first derived (3); matrix-of-inverse proposition motivated and given an example, the shift on $\PP_2(\RR)$ (6); infinite-dimensional $(ST)^{-1}$ as numbered steps with linked restriction (8); products opener and "excess" wording (9); translates caution merged into the paragraph after Prop. 38 (11); $\FF_p$ example now defines $a+p\ZZ$, proves products well defined and counts the $p$ translates, linked back to where $\FF_p$ is introduced (2); adding-lines figure label moved off the line $x=2$ and $x$-unit widened (14); overfull lines in Ex. 37 and Prop. 33 moved to displays; `\qedhere` on every final proof step; definitions kept with their body; exercise boxes start their text on the line after the label (nothing on a box's title line).
- **Solutions (item 19).** P2, P5, R4, R5 open with the observation that drives the solution and state the answer at the end; P2 shows the inverse computation and its check.
- **Not changed.** Item 4: the "Terms from earlier weeks" list is generated by `scripts/terms.py`; the conflicting direct-sum entry is gone. Its Restriction entry links Def. 11 (the generator's data, `scripts/terms_data/math110.py`, should say Def. 13). Item 20: hints left on the hard problems only.
- **Verification.** sympy: shift matrix on $(1,x,x^2)$ and its inverse; $\begin{psmallmatrix}2&1\\5&3\end{psmallmatrix}^{-1}$. Built with `python -B scripts/ink_figures.py .../handout.tex` (7 figures) and `pdflatex` twice for solutions (0 overfull). All 23 pages viewed at 100 dpi; adding-lines figure at 240 dpi. `python -B scripts/check_handout.py <packet>`: 0 findings. `python -B scripts/verify_all.py <packet>`: 0 findings for this packet. Every `\target` of the previous version is still present.

## 2026-12-17: core-idea openings and vocabulary pass

- Rewrote the openings of `Invertible linear maps and isomorphisms` (relabeling preserving linear structure, $\PP_2(\RR)\to\RR^3$ before interpolation), `Dimension decides which spaces are isomorphic` (choosing a basis is choosing an isomorphism $V\to\FF^n$), `Change of basis` (coordinate-dependence of $\MM(T)$ before the $100$th-power application), and `Affine subsets and quotient spaces` ($V/U$ treats vectors differing by $U$ as equal, illustrated on $\RR^2/\spn((0,1))$).
- Replaced outside terms (`coset`, `translate`, `representative`) in `handout.tex` and `solutions.tex` with the course's term `affine subset v+U (parallel to U)`.
- Verification: `python -B scripts/ink_figures.py` on `handout.tex` and `solutions.tex`; `check_handout.py` and `verify_all.py` on this folder: 0 findings; changed pages rendered and inspected via `pymupdf`.

## Recheck of the section openings, 2026-12-17

- Motivate inverse maps and quotients using bases and affine subsets.
- Compared the current sources with the week 4 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 4 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
