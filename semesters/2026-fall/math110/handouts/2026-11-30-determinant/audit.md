# Packet Audit: MATH 110 Week 14 — Determinant (`2026-11-30-determinant`)

- **Scope:** Week 14 (Notes Ch. 25, LADR 4e 9B–9C `pp. 346–369`, HW14; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF for Ch. 25 was **not present** in `c:\Users\aaron\OneDrive\Documents\Textbooks\`. All definitions, theorems, and numbering (`LADR 9.24`–`9.67`, plus `9C Ex. 2, 3, 5, 7, 8, 9, 14, 16, 17, 19`) were verified directly against `c:\Users\aaron\OneDrive\Documents\Textbooks\math 110.pdf` (Axler *Linear Algebra Done Right*, 4th ed., PDF pp. 367–390). No unverified Notes proposition/definition numbers were invented.
- **Objectives:**
  1. Define $m$-linear forms $V^{(m)}$ and alternating $m$-linear forms $V_{\mathrm{alt}}^{(m)}$ (`LADR 9.25, 9.27`), and prove vanishing on linearly dependent lists (`9.28`), $V_{\mathrm{alt}}^{(m)}=\{0\}$ for $m>\dim V$ (`9.29`), and slot-swap sign reversal (`9.30`).
  2. Define permutations and $\sign(\pi)=(-1)^N$ via inversions (`LADR 9.31–9.32`), prove transposition sign reversal (`9.34`), and derive the Leibniz basis formula (`9.36`) and $\dim V_{\mathrm{alt}}^{(\dim V)}=1$ (`9.37–9.38`).
  3. Define $\det T$ basis-independently via $\alpha_T=(\det T)\alpha$ (`LADR 9.40–9.41`) and $\det A$ via the Leibniz formula (`9.43–9.48`).
  4. Prove multiplicativity (`9.49`), invertibility criterion (`9.50`), eigenvalue condition (`9.51`), similarity invariance and basis independence (`9.52–9.53`), eigenvalue product (`9.55`), transpose/adjoint invariance (`9.56`), row/column operations (`9.57`), cofactor expansion, and block-triangular formula (`9C Ex. 2, 5`).
  5. Prove inner-product determinant identities (`9.58–9.60`), volume scaling $\vol(T(\Omega))=|\det T|\vol(\Omega)$ (`9.61`), Hadamard's inequality (`9.66`), Vandermonde formula (`9.67`), characteristic polynomial $\chi_T(z)=\det(zI-T)$ (`9.62–9.63, 9.65`), and Cayley--Hamilton over $\RR$ and $\CC$ (`9.64`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-ladr-9-25`..`cor-ladr-9-39`), LADR 9.26/9.33 examples, Figure 1 -> `HW14 P1`.
  - Objective 3–4: Subsection 2.2 (`def-ladr-9-41`..`thm-ladr-9-57`, cofactor & block-triangular text), Worked $4\times 4$ & Vandermonde examples -> `HW14 P2`, `HW14 P3`, `HW14 P4`, `HW14 P6`.
  - Objective 5: Subsection 2.2 (`thm-ladr-9-60`..`thm-ladr-9-64`), Figure 2 -> `HW14 P5`, `HW14 P7`, `HW14 P8`.
- **Prerequisites & Terminology:** Relies on Weeks 2–13 (`(T1)`–`(T8)`): linear dependence, matrix multiplication, dual bases, upper-triangular complex bases, Cayley--Hamilton over $\CC$, trace, QR/SVD/positive operators, and Week 13 complexification. New terms: $m$-linear form, alternating form, permutation, inversion, sign of permutation, minor/cofactor, characteristic polynomial (basis-free/real), Hadamard's inequality, Vandermonde matrix.
- **Provenance & Publication:** `HW14 P1`–`P2`, `P8` are author-constructed/standard Math 110 computations; `HW14 P3`–`P7`, `P8(c)` correspond directly to LADR 4e Exercises 9C `#3, 5, 7, 8, 9, 14, 16, 17, 19`. Per `handout-standard.md` §5b, MATH 110 homework solutions are included; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-11-30):**
  - Mathematical checks: All determinants, row reductions, Vandermonde check, characteristic polynomial, Cayley--Hamilton matrix products, and inverse determinants verified in Python/SymPy (`D_4` = 26, `V_3` = 12, `B` = -2, `A` charpoly `(z-1)(z^2-4z+5)`).
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull hboxes after wrapping Eqns. in `LADR 9.49`/`9.52`, `0` undefined refs); PyMuPDF page-break check `0` hits; 240 DPI visual verification of Figs. 1–2.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure after `thm-ladr-9-57` illustrating shear invariance ($v_2\mapsto v_2+cv_1$ at fixed base and height $h$, preserving $\det$) and column-swap orientation flip ($(v_1,v_2)\to(v_2,v_1)$, counterclockwise $+$ to clockwise $-$, negating $\det$), using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `ink guide arrow`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Section 0 prose & solutions pass: Kept 1 illuminating `qbox` (§2.1) closed cleanly with `\revisit` and replaced the §2.2 survey `qbox` with direct motivating prose; removed exclamation marks and fixed the `"Wait to count"` typo in LADR 9.34 proof; split the bundled $4\times 4$ & Vandermonde box into two standalone `example*` boxes; upgraded LADR 9.43–9.48 proof to `\begin{steps}`; bumped `figaxis` to `0.55pt`; smoothed all mid-sentence display splits and `psmallmatrix`-in-display quirks across `handout.tex` and `solutions.tex`.
  - Rebuilt both `handout.tex` and `solutions.tex` with two-pass `pdflatex` (`0` overfull), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

- `verify_all` was already clean. Existing figures already break the exposition, so no figure was added.
- Broke the cofactor and block-triangular discussion into short paragraphs. The formulas are unchanged.
- `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- The alternating-form figure (swap flips sign; additivity by shearing) now follows Prop. 9.28-9.30, the result it illustrates.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Refinement pass (2026-12-11)

- Notes numbering (Def.~58, Props.~128--135) added to result titles; Ex.~80 (determinant from the definition) and Ex.~81 (singular values, area, orientation) added from the notes. Meta intro ("this handout characterizes ...") and "collapses" rewritten.
- The garbled cofactor-expansion paragraph replaced by a theorem (cofactor expansion along any row or column; block-triangular determinants) with a five-step proof, and a method box for computing determinants by hand with edge cases. Row/column rules split into a list. Caution about dividing rows of $zI-A$ given a concrete matrix. Captions shortened below 220 characters.
- Nickname citations ("Prop.~Slot swaps(c)", "Prop.~Permutations(b)", "Theorem~Multiplicativity", "Definition~Sign") replaced by full result names with labelled parts (27 occurrences).
- Verified with numpy: $\det D=26$, Vandermonde $12$, HW P2 $=-2$, $\chi_A=z^3-5z^2+9z-5$.
- Build (2026-12-11): `python3 -B scripts/ink_figures.py` on the handout (pdflatex twice for solutions and plain packets), one build at a time; 0 overfull boxes in solutions; `python3 -B scripts/check_handout.py` 0 findings (terms-block-stale left for the lead). Pages rendered at 60 dpi and inspected; no collisions or cut-offs found on the changed pages.

## Headings and Motivation boxes aligned to the references (2026-12-11)

- Aaron's ruling: a Motivation box is one to three plain sentences on what we want to do and why (no worked numbers, no puzzle). Every existing box was rewritten that way, and each large subsection was split at its natural topics, with a topic-noun heading (3Blue1Brown/LADR names, `standards/reference-style.md` R-H1, R-H2) and its own box. The worked case that used to sit inside a box now follows it in the text; each section links back to its box with `\qlink` where the new idea meets the need. No theorem, proof, example, figure or exercise was removed.
- The "settles/resolves \qlink{...}" closers were rewritten as plain statements of what the result gives. Prose tells removed: em dashes, "Clearly", "simply", "acts as"; bold-label steps in the solutions turned into ordinary sentences (part letters (a), (b) kept).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings; `python -B scripts/terms.py`; `python -B scripts/check_prose.py` (rates line below). Built with `bash /tmp/wt/build.sh` (ink_figures.py for the handout, pdflatex twice for the solutions).
- Not done in this pass: the voice of the exposition and proofs is still far from the 3Blue1Brown rates in dossier 7.7 ("you" about 0 per 1000 against 10–25; questions about 0 against 3–8), and the solutions still open with `\idea` (the method) and not with the answer sentence of R-S3. The independent cold read required by the brief was not run by a separate reader (the rewriting agent could not start one); it was done by the same agent.


## Reference-alignment pass (2026-12-12)

- Rewrote all seven Motivation boxes (Leibniz 1693 and Cramer 1750, MacTutor "Matrices and determinants"; change of variables; eigenvalues as roots). The first box no longer names cofactor expansion before it is defined. Added an opening before the matrix determinant: $\det\begin{psmallmatrix}a&b\\c&d\end{psmallmatrix}=ad-bc$ read off signed area.
- Removed the metaphor "by hand" (box and method title).
- Solutions: answer first for P2 ($\det B=-2$, sympy).

Commands: `python -B scripts/check_prose.py handout.tex solutions.tex` (rates below; remaining candidates are proof-step cadence, triads that list real items, and cautions that correct a misconception students hold, kept per prose-tells item 1); `python -B scripts/check_handout.py <folder>`; term block regenerated for this repo's math110 files only (`terms_core.expected('math110')`), `python -B scripts/terms.py --check`: no math110 findings; built with `bash /tmp/wt/build.sh` (handout via `ink_figures.py`, solutions twice with pdflatex).

Rates. The voice rates stay below dossier 7.7 for Math 110 ("you" 10-25, questions 3-8, contractions 8-20 per 1000): most prose words in this packet are proof steps, method steps and solutions in the house proof format, which 3Blue1Brown (no proofs) does not cover (dossier 7.1: the house standard governs there). The Economy rule of the brief (targeted edits, no retyping) kept the rewrite to the Motivation boxes, openings, labels and answers; raising "you" to 10 per 1000 would mean rewriting most paragraphs.

Rates before -> after: handout 5214 words: we 2.1, you 0.0 -> 5426: we 2.4, you 0.2; solutions unchanged.

Build: handout and solutions built, rc=0; pages viewed at 30--40 dpi. check_handout: 2 findings: blank space before the Vandermonde example (p.13) and a figure-drought flag on pp.2--5. Page 5 holds the alternating-form figure, but it is embedded as an image, which the checker's vector-drawing count does not see. An extra opening paragraph before the multilinear-form definition was tried and removed for page fit; the cofactor-expansion display was split into two aligned rows (overfull by 4.5pt). Not verified: none of the existing proofs were re-derived in this pass; only changed statements were checked.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). P1 value -2, P2 minor, P8 A^2-4A+5I rechecked. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.

## 2026-12-17: story rewrite (3-gate loop)

- **Structure.** One section per main idea: Signed volume and alternating forms (signed area, permutations and their sign, $\dim\Alt^n(V)=1$), The determinant of an operator, Determinants of matrices (with Computing determinants), Eigenvalues and the characteristic polynomial, Volume, orientation, and singular values. Each opens from the problem (a basis-free factor by which $T$ multiplies signed volume, starting from $ad-bc$ and $\det(zI-A)$ as used earlier), with the first guess (signed volume of $Te_1,\dots,Te_n$) worked on the opening figure's numbers before the general basis formula.
- **Course conventions.** Notation follows the course notes: $\omega$, $\Alt^n(V)$, permutations as bijections $\sigma$ (linked to the Week 3 permutation matrices) with $\sgn\sigma$ via inversions, Leibniz formula $\sum_\sigma\sgn\sigma\,A_{\sigma(1),1}\cdots A_{\sigma(n),n}$; notes order Prop. 131 (basis independence) before Props. 132--133; $\det Q_\sigma=\sgn\sigma$ added. $\chi_T$ is no longer redefined: the theorem states that the earlier $\chi_T$ (Prop. 74, Def. 57) equals $\det(zI-A)$. $T_A$ notation removed.
- **Results split** into named boxes: Prop. 130 (multiplicativity, `thm-ladr-9-49`), Invertibility and eigenvalues (`thm-ladr-9-50`), Prop. 131 (`thm-ladr-9-52`), Prop. 132 (`thm-ladr-9-46`), Prop. 133 (new `prop-133`), Prop. 134 (`thm-ladr-9-55`), Transpose/dual/adjoint (`thm-ladr-9-56`), Row and column operations (`thm-ladr-9-57`), Prop. 135 (`thm-ladr-9-60`), Volume scaling (`thm-ladr-9-61`), Hadamard (new `name-hadamard`). All old targets kept. `thmidea` boxes folded into prose. Transpose proof now by reindexing Leibniz with $\sgn\sigma^{-1}=\sgn\sigma$; block-triangular proof now by the factorization $\begin{psmallmatrix}A_1&0\\0&I\end{psmallmatrix}\begin{psmallmatrix}I&A_1^{-1}B\\0&A_2\end{psmallmatrix}$, so the text no longer proves P3(b) the way the exercise asks. Volume scaling is a `proofidea` with one plain out-of-scope sentence (multivariable integration).
- **Figures.** Old swap panel (duplicate of the opening figure) dropped; property figure now shows additivity (triangle shifted by $v_2$, arrow drawn) and doubling a side (two congruent copies); shear figure keeps the shear panel only; strand figure redrawn for the positions convention (crossings recomputed: $(1.125,0.8)$; $(0.6k+0.75,0.32k)$, $k=1..4$).
- **Removed:** the LADR example of constructing multilinear forms (trace of products), outside the course notes; the recap paragraph; hints for routine P1, P2, P8. The bilinear $c^2$ caution merged into the "determinant is not linear" caution.
- **Exercises added** from Homework 13 (determinant problems): P9 ($ad-bc$ from Def. 58), P10 (Cassini), P11 ($|\det T|=s_1\cdots s_n$ via SVD), with full solutions. HW13 P6 ($\det(zI-T)=\chi_T$ via a Jordan basis) is proved in the text, as in the notes, so it is not repeated as an exercise.
- **Solutions** rewritten as walkthroughs (observation first, answer at the end), notation and links updated; P7, P8 unboxed so they can break across pages.
- **Verification.** sympy: $\det D=26$, minor $13$, Vandermonde $12$, $\det B=-2$, $\chi_A=z^3-5z^2+9z-5=(z-1)(z^2-4z+5)$, $(A-I)(A^2-4A+5I)=0$, $2.75$, Ex. 80 $=-2$, signs $(3,1,4,2)\to-1$, $(4,3,2,1)\to1$, $(2,3,4,5,1)\to N=4$, P1(b) $=-2$, Ex. 81 $\det=-6$, figure $\det=\pm3$, Cassini $A^n$ formula for $n\le14$, P4 identity on a sample $3\times3$.
- **Commands.** `python -B scripts/ink_figures.py .../handout.tex`; solutions `pdflatex` twice (0 overfull); terms block regenerated for this file only from `terms_core.expected('math110')`; `python -B scripts/check_handout.py <folder>`: 0 findings; `python -B scripts/verify_all.py <folder>`: 2 packets, 0 findings. Pages viewed at 100 dpi; changed figures at 240 dpi.
- **Rubric (self cold read; no separate critic available to this agent):** 1 Story PASS; 2 Picture-idea-proof PASS; 3 Language PASS; 4 Complete PASS (all Notes Ch. 25 results, Ex. 79--81, HW13 P5--P8 covered); 5 Layout PASS; 6 Automated PASS.
- **Cross-packet note.** Finals files link `thm-ladr-9-55` with text "transpose rule"/"determinant of the adjoint" and `thm-ladr-9-60` with "Hadamard's inequality"; those targets now land on Prop. 134 and Prop. 135. The transpose rule is `thm-ladr-9-56` and Hadamard is `name-hadamard`.

## 2026-12-17: critic round (Blunt Student findings, one round)

- **Core idea first (A1, brief "core idea" section).** Section 2 is now "Signed area and alternating forms" and opens with the course's reason: signed area in $\RR^2$ is linear in each vector and $0$ on equal vectors, and $\det T$ is the number by which $T$ multiplies every such function (notes, Ex. 79). The familiar formula $x_1y_2-x_2y_1$ and the standard basis $e_1,e_2$ are stated before use, and "slot" is defined. "Shear" no longer appears anywhere; the figure target was renamed `fig-add-multiple`.
- **Links and numbering (A2).** Every internal link to a numbered result now has a descriptive name plus its number, e.g. "swapping slots (Prop. 128(a))" or "every basis gives the same determinant (Prop. 131)"; solutions use the same names. Prop. 131 is now only basis independence. Products and similar matrices are a separate corollary (`cor-det-products`). T1 links the Linear Dependence Lemma (Prop. 8) and Prop. 13. T2 now links Prop. 27 (matrix of a composition).
- **Forward references and undefined symbols (A3–A6).** The "forces the minus sign" sentence is replaced by a remark after Prop. 128. Section 2.2 declares $e_1,\dots,e_n$ and $n$ before the $n$-slot expansion. It also explains why the sign must be read off the list: two sorting sequences of different parity would give contradictory signs. The 2.3 opener is rewritten. The existence proof in Prop. 129(b) is split into bullets ($n$-linear / pairing the terms / each pair cancels / nonzero), with $\tau$ defined as the transposition of $r,s$ and the pairing shown to be an involution.
- **Labeled results (A7, A14).** New boxes: "Determinant of a permutation matrix" (`prop-det-permutation-matrix`) and "Alternating means changing sign under every swap" (`prop-alt-iff-swap`). The "Leibniz formula is symmetric" sentence is removed.
- **Narration, metaphor, AI phrasing (A8, A9).** Removed the cofactor preview paragraph and the swap preview. Removed "First,"/"Next," outline sentences, "The plane suggests one", "carries information", "below each", "right bookkeeping", "play the role", "makes the product rule a two-line computation", "QR makes that precise", and "peels off". Solutions P3(b), P4, P6, P7(b), P11 rephrased.
- **Figures (A10).**
  - The additivity figure now has three panels. (a) is $\omega(v_1,v_2)+\omega(w_1,v_2)$ with the triangle under $v_1+w_1$ shaded and outlined in amber. (b) is $\omega(v_1+w_1,v_2)$ with that triangle moved up by $v_2$, its old position dotted, and an arrow marked $+v_2$. (c) is $\omega(2v_1,v_2)=2\,\omega(v_1,v_2)$.
  - Coordinates: diagonal $y=0.2586x$, cut at $(1.6,0.4138)$; triangles $(0,0),(1.6,0),(2.9,0.75)$ and that triangle $+ (0,1.35)$.
  - The signed-area figure now gives its values in the panel titles ($\omega(Te_1,Te_2)=2.75$, $\omega(Te_2,Te_1)=-2.75$), and the unit square is drawn as an unfilled outline.
- **Prerequisites (A11).** T1, T2, T4, T5, T7, T8 are now short bullets, one fact and one link each.
- **Volume scope (A12).** One plain sentence states that volume, its invariance under isometries, the axis-stretch factor, and the zero volume of a proper subspace come from multivariable integration and are used without proof. The heuristic "should" sentences are gone, and the Section 6 opening states the SVD picture. The Hadamard lead-in no longer claims "heights" before the proof.
- **Hints (A13, B).** All hints are now nudges (questions or one pointer). Nudges were added for P1, P2, and P8, restoring the lost hints.
- **Added content (A14).**
  - Example: one operator $Tp=(xp)'$ on $\PP_2(\RR)$ in the bases $1,x,x^2$ and $1,1+x,1+x+x^2$, both giving $\det T=6$ (sympy).
  - Corollary: $\tr T=\sum\lambda_k$ and $\det T=\prod\lambda_k$ over $\CC$.
  - Example: the diagonal rule for $3\times3$ (checked against Leibniz with sympy) and its failure for the $4\times4$ permutation matrix of $(2,1,4,3)$. The rule gives $-1$; $\det=1$ (sympy).
- **Restored section B.**
  - Restored to the text: the "Constructing multilinear forms" example, the bilinear $c^2$ caution, and signed volume in $\RR^3$ as an element of $\Alt^3(\RR^3)$ (after Prop. 132).
  - Restored to the solutions: the second route for P5(a).
- **Exercises not answered by the text (C).**
  - P9: the motivating expansion in 2.2 now uses $\omega(2e_1+e_3,e_2,e_1+e_3)=\omega(e_1,e_2,e_3)$ in $\RR^3$, not the $2\times2$ expansion.
  - P5(a): the conjugate-pair positivity sentence and "it is real" are removed from Prop. 134.
- **Solutions (A15).** P2 is split into three annotated displays. P3(a) and P8(a) are split into steps. P2, P3, P7, P8 are unboxed so they break across pages.
- **Nits (A16).** "Minor" now means $\det M_{ij}$. "Computing determinants" is its own section, so Section 4 has no lone subsection.
- **Checks.** sympy: the $\PP_2$ matrices and determinant $6$; the diagonal rule equals the $3\times3$ Leibniz expansion; the $4\times4$ rule gives $-1$ against $\det=1$; $\omega(2e_1+e_3,e_2,e_1+e_3)=1\cdot\omega(e_1,e_2,e_3)$. The terms block was regenerated for this file. `python -B scripts/ink_figures.py` succeeded, and the solutions compiled twice with 0 overfull lines. `python -B scripts/check_handout.py <folder>` reports 0 findings, and `python -B scripts/verify_all.py <folder>` reports 2 packets, 0 findings. All pages were viewed at 100 dpi and the two changed figures at 240 dpi.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
