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

## Refinement pass (2026-12-11)

- Both subsections now open with a Motivation box (basis-independent number; lengths on $\CC^n$ and function spaces, with $(1,i)$), each resolved by a `\qlink` (after Def.~42 and after Def.~44).
- Fixed the unbalanced title "(Ex.~64]". Prop.~79(b) cited Cayley--Hamilton for what is the definition of $\chi_T$; now cites the definition.
- The dense paragraph before the nilpotency test became the proposition's idea (with the $\operatorname{diag}(1,-1)$ case); the Jordan--von Neumann preview paragraph became that theorem's idea.
- The unproved "iff $\dim V$ independent positive squares" test was replaced by a method box whose steps are each justified (completing squares; homogeneous system with more unknowns than equations). The Cauchy--Schwarz usage paragraph became a method box. Added a Shortcuts box.
- The first inner-product figure repeated the parallelogram panel of the later figure (and cited Prop.~83 before it was stated); it now shows only the Cauchy--Schwarz right triangle. The parallelogram panel remains in the figure after Prop.~83, so no figure content is lost.
- Verified: eigenvalue sum of Ex.~64 matrix is $12$ (sympy); $\int_0^\pi\sqrt{\sin x}\,dx\approx2.396<\sqrt{2\pi}\approx2.507$.
- Built with `python3 -B scripts/ink_figures.py handout.tex` (solutions unchanged, PDF kept); `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings (one `chained-colons` in the new Gershgorin example and one `unintroduced-in-example-or-prob` on a shortcut label were fixed and rebuilt). Changed pages inspected at 80 dpi; no overfull lines, collisions or split boxes seen. No `\target` removed.

## Headings and Motivation boxes aligned to the references (2026-12-11)

- Aaron's ruling: a Motivation box is one to three plain sentences on what we want to do and why (no worked numbers, no puzzle). Every existing box was rewritten that way, and each large subsection was split at its natural topics, with a topic-noun heading (3Blue1Brown/LADR names, `standards/reference-style.md` R-H1, R-H2) and its own box. The worked case that used to sit inside a box now follows it in the text; each section links back to its box with `\qlink` where the new idea meets the need. No theorem, proof, example, figure or exercise was removed.
- The "settles/resolves \qlink{...}" closers were rewritten as plain statements of what the result gives. Prose tells removed: em dashes, "Clearly", "simply", "acts as"; bold-label steps in the solutions turned into ordinary sentences (part letters (a), (b) kept).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings; `python -B scripts/terms.py`; `python -B scripts/check_prose.py` (rates line below). Built with `bash /tmp/wt/build.sh` (ink_figures.py for the handout, pdflatex twice for the solutions).
- Not done in this pass: the voice of the exposition and proofs is still far from the 3Blue1Brown rates in dossier 7.7 ("you" about 0 per 1000 against 10–25; questions about 0 against 3–8), and the solutions still open with `\idea` (the method) and not with the answer sentence of R-S3. The independent cold read required by the brief was not run by a separate reader (the rewriting agent could not start one); it was done by the same agent.


## Reference-alignment pass (2026-12-12)

- Rewrote all five Motivation boxes (trace: basis-free numbers, eigenvalue check, $ST-TS=I$; inner products: nearest points and best fits on $\CC^n$ and function spaces; Cauchy-Schwarz: splitting along $u$ and angles; parallelogram: max norm has no inner product; bounds: averages and finite integrals). Max norm failing the parallelogram equality checked on $e_1,e_2$ ($2\ne4$).
- Solutions: answer first for P1, Tr1, Tr2.

Commands: `python -B scripts/check_prose.py handout.tex solutions.tex` (rates below; remaining candidates are proof-step cadence, triads that list real items, and cautions that correct a misconception students hold, kept per prose-tells item 1); `python -B scripts/check_handout.py <folder>`; term block regenerated for this repo's math110 files only (`terms_core.expected('math110')`), `python -B scripts/terms.py --check`: no math110 findings; built with `bash /tmp/wt/build.sh` (handout via `ink_figures.py`, solutions twice with pdflatex).

Rates. The voice rates stay below dossier 7.7 for Math 110 ("you" 10-25, questions 3-8, contractions 8-20 per 1000): most prose words in this packet are proof steps, method steps and solutions in the house proof format, which 3Blue1Brown (no proofs) does not cover (dossier 7.1: the house standard governs there). The Economy rule of the brief (targeted edits, no retyping) kept the rewrite to the Motivation boxes, openings, labels and answers; raising "you" to 10 per 1000 would mean rewriting most paragraphs.

Rates before -> after: handout 3774 words: we 3.4, you 0.0 -> 3877: we 3.9, you 0.8; solutions we 2.7 -> 2.6.

Build: handout and solutions built, rc=0; pages viewed at 30--40 dpi. check_handout: 0 findings. Not verified: none of the existing proofs were re-derived in this pass; only changed statements were checked.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). Trace table in P2 and the P5 integrals unchanged from the verified key. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.

## Story rewrite (2026-12-17)

- **Structure.** One section per main idea: Trace (basis-free number, trace and eigenvalues, commutators), Inner products and norms, Orthogonality and the Cauchy--Schwarz inequality, Which norms come from an inner product, Attention (notes' optional application, Ex. 69, with a link to Week 6 stochastic matrices), Exercises. Motivation is in the text: trace opens on "what can we read off a matrix of $T$ without solving $\chi_T$", tests four candidates on $A=\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$ and its eigenbasis matrix (new table and two-bases figure `fig-two-bases`), then explains survival by $\tr(AB)=\tr(BA)$ (mirrored pairs, a $2\times3$/$3\times2$ example); commutators open on the Born--Jordan relation $XP-PX=i\hbar I$; inner products on the $(1,i)$ failure; Cauchy--Schwarz on the right triangle (figure moved between statement and proof); parallelogram on "does every norm come from an inner product". `thmidea` boxes turned into prose.
- **Notes alignment.** Def. 45 is now the angle (as in the notes); orthogonality is an unnumbered definition that keeps the `def-45` anchor (all incoming "Orthogonal vectors" links land on it); angle box has `def-45-angle`. Prop. 81 now follows Cauchy--Schwarz and proves the triangle inequality from it (notes' route), with the equality case derived from C--S equality; the old unit-vector proof is kept as a second route. Prop. 83 stated as the notes' equivalence. Added Ex. 65 (dot product on $\CC^n$), Ex. 66 (L^2 row, unbounded-interval remark), Ex. 68 (angles, plus $\theta=\pi/6$ between $1$ and $x$ on $[0,1]$), Ex. 69.
- **Answer leakage (HW 9).** The text no longer proves P1 (trace of a projection; content now only in P1's solution, P1 states the HW's basis hint with a link to T2), no longer gives P3(b)'s example (nilpotency trap now uses $\operatorname{diag}(1,2,-3)$), proves "nilpotent $\Rightarrow\tr=0$" by the strictly upper-triangular route (P3(a)'s solution uses eigenvalues), no longer gives P5(c)'s answer (the $[-a,a]$ parenthetical removed), and replaces the $n$-term $(\sum a_k)^2\le n\sum a_k^2$ example (P6 generalized) by $(a+2b+3c)^2\le14(a^2+b^2+c^2)$; the $n$-term statement moved to P6's solution. Prop. 83 (i)$\Rightarrow$(ii) proved from the $2\operatorname{Re}$ expansion (P7's solution expands four terms).
- **Scope.** The $\delta$-argument for $L^2$ definiteness became one calculus sentence plus a caution (a function nonzero at one point); Jordan--von Neumann is now a `proofidea` ("Proof of the algebraic steps") with one sentence that the rational-to-real step needs real analysis; the density-of-$\QQ$ wording is gone.
- **New content.** Trace of $p(T)$ (named proposition with proof of the diagonal of a product of triangular matrices), $2\times2$ eigenvalue shortcut example ($\begin{psmallmatrix}4&1\\2&3\end{psmallmatrix}$: $2$ and $5$), caution that $ST-TS=I$ holds over $\FF_3$ ($3\times3$ $D$, $M$), the trace-pairing fact as a named proposition, Frobenius inner product as a trace computation, Pythagorean theorem as a named proposition, two shortcuts boxes (trace; inner products). T3 no longer uses $\tr$ before Def. 41; new T4 collects the Week 8 facts used (Jordan form, $\chi_T$, nilpotent triangular form). No `\target` of the previous version was removed (checked with `comm`); new targets for every example and the Tr1, Tr2, I1 problems.
- **Solutions.** Each solution restates its problem in italics, opens with the observation that drives it and ends with the answer. P5(a) now proves definiteness algebraically ($\ip pp=2(a+\frac c3)^2+\frac23b^2+\frac8{45}c^2$), the continuity route kept as a second route. P2 explains why each Jordan form has the required $m_T$.
- **Verification** (sympy/numpy, `/home/claude/scratch/.../nums.py`): $S^{-1}AS=\operatorname{diag}(3,1)$; $\tr AB=\tr BA=7$ for the $2\times3$ example; $\tr$ of powers of $\operatorname{diag}(1,2,-3)$: $0,14,-18$; Ex. 64 eigenvalues $\approx0.151,1.245,10.603$, sum $12$; $E_{12}E_{21}E_{11}$, $E_{21}E_{12}E_{11}$ traces $1,0$; $DM-MD=\operatorname{diag}(1,1,-2)\equiv I_3 \pmod 3$; $\int_0^\pi\sqrt{\sin x}=2.396<2.507$; norms on $[0,1]$ and $\cos\theta=\sqrt3/2$; the $P_2$ quadratic form identity; softmax $(0.7337,0.1784,0.0879)$; complex polarization identity checked numerically.
- **Build and checks.** `python -B scripts/ink_figures.py .../handout.tex` (22 pages, 6 inked figures); solutions with pdflatex twice. `python -B scripts/check_handout.py <folder>`: 0 findings. `python -B scripts/verify_all.py <folder>`: 0 findings in this folder (one `terms-block-stale` reported in Math 54 `2026-10-19-orthogonality-projections`, outside this folder). Terms block regenerated with `terms_core.expected('math110')` for this file only. All pages skimmed at 70--100 DPI; the two new figures inspected at 240 DPI ($Te_2$ label moved off the axis).
- **Rubric (self cold read; independent critic to follow):** Story PASS; Picture/idea/proof PASS; Language PASS (no source meta; one scope sentence for the optional attention section); Complete PASS (all notes results Def. 41--45, Prop. 78--83, Ex. 64--69 and all HW 9 problems present); Layout PASS (remaining whitespace only before section starts forced by `\Needspace`); Automated PASS.

## Critic round (2026-12-17)

Fixes for `/tmp/claude-0/sp/critic_m110-w9.md`, with the coordinator's decisions:
- Commutators open on the question whether $ST-TS=I$ can hold ($DM-MD=I$ on $\PP(\FF)$), answered by the trace; the physics sentence is gone. The $\FF_3$ caution now defines the truncated multiplication $\widetilde M$ on $\PP_2(\FF_3)$ and stays as the twist. $\PP(\FF)$ and $\PP_m(\FF)$ are defined there.
- Attention (notes' optional application, kept): one scope sentence; softmax, key, value, query defined; keys are $\kappa_j\in\RR^r$, values $\nu_j\in\RR^s$ (no reuse of $d$, $V$, $k$); citation, transformer maps, masking and the variance heuristic removed; matrix of weights tied to Week 6 stochastic matrices.
- Prop. 83 states the equivalence once; its proof covers (i)$\Rightarrow$(ii) and polarization. (ii)$\Rightarrow$(i) (Jordan--von Neumann, anchor kept) is a paragraph: uniqueness from polarization, and one sentence that rational-to-real homogeneity needs real analysis (Math 104). The `proofidea` sketch of the algebraic steps was removed at the coordinator's direction.
- Numbering: Ex. 66 is now a real example (the $L^2$ inner product on $C([a,b])$, with the continuity argument); Ex. 65, 66, 67, 68, 69 appear in order (Ex. 67 moved right after Cauchy--Schwarz); Prop. 81 is stated with (i)--(iii) proved in the norms subsection, and its remaining parts are proved after Prop. 82. "Def. 45" appears only on the angle box; the orthogonality definition is unnumbered and keeps the `def-45` anchor that other weeks link to. Pythagorean links say "Pythagorean theorem"; the triangle-inequality step was rewritten. Transpose defined in T3; T-links have descriptive text; `diag` removed from the handout and spelled out in the solutions.
- Restored: "Trace of a projection" proposition ($\tr P=\operatorname{rank}P$, trace-0 projection is 0; proof is Exercise P1) and its shortcut; the $(1,\dots,1)$ case in the Cauchy--Schwarz method box; the symmetric-interval oddness shortcut on $[-a,a]$.
- P3: the nilpotency test now states only the direction "traces of powers $0$ $\Rightarrow$ nilpotent"; the converse is attributed to Exercise P3(a); the trace-0 non-nilpotent example was removed (P3(b) is pointed to). Solutions: P1 cites T2 instead of reproving it, P2 cites the exponents result, P3(b), P3(c), P4, P6, I1 open with the reason for the choice, P5 link text names Ex. 66.
- Other: "closest polynomial to $e^x$" question removed; openings of §2, §3, §4, §5 rewritten without metaphor and shorter; parallelogram figure now follows the $\ell^1/\ell^\infty$ example; complex-angle sentence says what fails.
- Build: `ink_figures.py` (21 pages), solutions pdflatex twice; `check_handout.py <folder>`: 0 findings (fixed a split step list and a solutions blank gap on the way). Every page viewed at 100 DPI; the attention figure at 240 DPI. All original `\target` ids still present.

## Opening and proof review · 2026-12-18

[Review of the section openings](../../../../../handoff/audits/core_m110-w9.md). The private course sources were unavailable for this pass.

Introduced trace through a change of basis and inner products through distance. Corrected the finite-field projection and product examples, proved the minimum-distance calculation and distinguished rectangular attention weights from square stochastic matrices. The two parts of the P4 solution now share one problem heading.

Built both PDFs with `ink_figures.py`. The handout has 22 pages and the solutions have 4 pages. Reviewed the changed pages in both PDFs. All previous targets remain. Both `check_handout.py` and `verify_all.py` reported 0 findings for the folder.

## 2026-12-22: meta commentary removed

- Sentences about the handout itself were cut or restated as mathematics (new `meta-commentary` patterns in `check_handout.py`). No result, example, figure or exercise changed. Rebuilt; `check_handout.py`: 0 findings.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
