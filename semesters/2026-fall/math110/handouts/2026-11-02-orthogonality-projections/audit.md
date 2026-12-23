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

## Refinement pass (2026-12-11)

- Prerequisites: the terms list had been generated inside (T2)'s nested list; (T2)'s parts are now an itemize so the list sits at the end of the T-list where `scripts/terms.py` places it. (T1) now links rank--nullity (Prop.~24, was mislabelled Prop.~20); (T3) links Props.~59 and 61 (was Prop.~60). Inner-product rules displayed; "orthogonal" defined.
- Forward references removed: the norm-reducing idempotent result now precedes Prop.~91 (its last step cites Def.~48 directly), the caution after Prop.~91 no longer cites Prop.~92(h), projector/idempotent defined before use.
- Pseudoinverse restructured into a proposition (restriction is a bijection), a definition, an algebraic-properties proposition and a least-squares theorem, each with numbered proof steps. New example with both obstacles at once ($b\notin\range T$ and $\nul T\ne0$), checked with numpy `pinv`: $T^\dagger(1,3)=(1,1)$. Least-squares shortcut corrected (normal equations characterize all least-squares solutions; $A^\dagger b$ is the minimum-norm one).
- Meta/vague fixes: "Next, ..." narration, "see Exercise P1" (now a link), the Schur forward pointer, "orthonormal norm criterion", double parenthesis, unclosed caption parenthesis.
- Solutions: P7 cited a nonexistent "Prop.~91(A)"; now cites Prop.~91 and Prop.~89 with the dimension argument written out. O3 cited Prop.~91 for $P_U^2=P_U$ (now Prop.~92(g)).
- Verified with sympy/numpy: Ex.~70 ($\|w_3\|^2=1/180$), Ex.~71, the degree-5 $L^2$ projection of $\sin$ (coefficients 0.987862, -0.155271, 0.005643; endpoint error 0.0160 vs Taylor 0.5240), the caution sum $(7/2,3/2,2)$, Riesz example, $U^\perp$ example, both least-squares examples.
- Build (2026-12-11): `python3 -B scripts/ink_figures.py` on the handout (pdflatex twice for solutions and plain packets), one build at a time; 0 overfull boxes in solutions; `python3 -B scripts/check_handout.py` 0 findings (terms-block-stale left for the lead). Pages rendered at 60 dpi and inspected; no collisions or cut-offs found on the changed pages.

## Headings and Motivation boxes aligned to the references (2026-12-11)

- Aaron's ruling: a Motivation box is one to three plain sentences on what we want to do and why (no worked numbers, no puzzle). Every existing box was rewritten that way, and each large subsection was split at its natural topics, with a topic-noun heading (3Blue1Brown/LADR names, `standards/reference-style.md` R-H1, R-H2) and its own box. The worked case that used to sit inside a box now follows it in the text; each section links back to its box with `\qlink` where the new idea meets the need. No theorem, proof, example, figure or exercise was removed.
- The "settles/resolves \qlink{...}" closers were rewritten as plain statements of what the result gives. Prose tells removed: em dashes, "Clearly", "simply", "acts as"; bold-label steps in the solutions turned into ordinary sentences (part letters (a), (b) kept).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings; `python -B scripts/terms.py`; `python -B scripts/check_prose.py` (rates line below). Built with `bash /tmp/wt/build.sh` (ink_figures.py for the handout, pdflatex twice for the solutions).
- Not done in this pass: the voice of the exposition and proofs is still far from the 3Blue1Brown rates in dossier 7.7 ("you" about 0 per 1000 against 10–25; questions about 0 against 3–8), and the solutions still open with `\idea` (the method) and not with the answer sentence of R-S3. The independent cold read required by the brief was not run by a separate reader (the rewriting agent could not start one); it was done by the same agent.


## Reference-alignment pass (2026-12-12)

- Rewrote all six Motivation boxes (Gram's 1879 least-squares series expansions, checked against MacTutor "Jorgen Pedersen Gram"; Riesz: functional as a vector; projections: approximation problems and data fitting; pseudoinverse: data fitting).
- Solutions: answer first for P2, P6, O1 (values taken from the existing verified steps; P2 vectors re-checked by dot product).

Commands: `python -B scripts/check_prose.py handout.tex solutions.tex` (rates below; remaining candidates are proof-step cadence, triads that list real items, and cautions that correct a misconception students hold, kept per prose-tells item 1); `python -B scripts/check_handout.py <folder>`; term block regenerated for this repo's math110 files only (`terms_core.expected('math110')`), `python -B scripts/terms.py --check`: no math110 findings; built with `bash /tmp/wt/build.sh` (handout via `ink_figures.py`, solutions twice with pdflatex).

Rates. The voice rates stay below dossier 7.7 for Math 110 ("you" 10-25, questions 3-8, contractions 8-20 per 1000): most prose words in this packet are proof steps, method steps and solutions in the house proof format, which 3Blue1Brown (no proofs) does not cover (dossier 7.1: the house standard governs there). The Economy rule of the brief (targeted edits, no retyping) kept the rewrite to the Motivation boxes, openings, labels and answers; raising "you" to 10 per 1000 would mean rewriting most paragraphs.

Rates before -> after: handout 4928 words: we 3.9, you 0.0 -> 5069: we 3.7, you 0.2; solutions we 8.3 -> 8.2.

Build: handout and solutions built, rc=0; pages viewed at 30--40 dpi. check_handout: 4 findings: blank space before Ex.~70 (p.8) and Ex.~71 (p.17), split steps p.9, caption widow p.18; three were present before this pass, and the p.8 gap comes from the longer Motivation boxes moving Ex.~70. The line-after-display at the end of the Basel proof was fixed with a local \postdisplaypenalty. Not verified: none of the existing proofs were re-derived in this pass; only changed statements were checked.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). Gram--Schmidt values, O1 minimum 1/180 and O2 distance sqrt5 unchanged; checks kept. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.

## 2026-12-17: story rewrite (3-gate loop)

- Structure: each main idea is now its own section with a heading that names it, opening with the idea stated in notation: Orthonormal bases (with the subsection Parseval's identity for functions and Euler's sum), The Gram--Schmidt procedure, The Riesz representation theorem, Orthogonal complements, Orthogonal projections and best approximation (subsections Projectors; Properties of $P_U$ and how to compute it; The Riesz representation theorem, seen geometrically), Least squares and the pseudoinverse. Every `thmidea` box was folded into the prose before the result or into the opening of its proof.
- Story: Gram's 1879 least-squares series problem motivates orthonormal bases (first guess $a_k=\ip v{v_k}$ fails on $v_1=(1,0)$, $v_2=(1,1)$, $v=(4,2)$ because of the cross term); Riesz/Fr\'echet 1907 motivates Prop.~88 (worked on $p\mapsto p(1)$ with the basis of Ex.~70, giving $6x-2$); Legendre 1805 / Gauss 1809 motivate best approximation (the sum of one-line projections $(\frac72,\frac32,2)$ fails, the projection is $\frac13(7,2,5)$); Moore 1920 / Penrose 1955 motivate the pseudoinverse; the line fit through $(0,1),(1,0),(2,2)$ opens least squares.
- Added: Prop.~88 stated with $\Gamma_V$ (conjugate-linear bijection, real-linear isomorphism) and the dimension-count proof; $\Gamma_V(U^\perp)=U^0$ with the annihilator dimension formula; Bessel equality case; existence/extension of orthonormal bases and Schur's theorem as boxed results with proofs; basic properties of $U^\perp$ as a proposition with proofs; the $\ell^2$ remark and the Legendre/Hermite remark from the notes; the projection onto the $y$-axis as an orthogonal projector; normal equations $\overline A^{\mathsf T}Ax=\overline A^{\mathsf T}b$ as a proposition with proof; Hints section (P4, P7).
- New figures: perpendicular feet versus coordinates for $v=(4,2)$ in a slanted and an orthonormal basis (replaces the generic panel); level lines of $\psi(x,y)=x+2y$ with its Riesz vector $(1,2)$; the least-squares line with its residuals. Redrawn: Gram--Schmidt step 3, $V=U\oplus U^\perp$ (now labelled $u$, $w$, no forward reference to $P_U$), best approximation (caption corrected), $\sin$ versus $T_5$, pseudoinverse diagram. Coordinates checked by hand computation (lines $x+2y=0,5$, right-angle marks).
- Removed from the text because they are graded exercises proved verbatim: $(U\cap W)^\perp=U^\perp+W^\perp$ (was in Prop.~90; now only in P4) and the norm-reducing-idempotent characterization (now only P7; its target `name-norm-reducing-idempotents` moved to P7 so links resolve). Prop.~91(b) keeps the equivalence with $\nul P=U^\perp$. The Riesz example moved from $[-1,1]$ to $[0,1]$ so it no longer computes P1's first two vectors. Prop.~92 and best approximation stay: they are course-notes results (P5 asks to reprove them).
- Every existing `\target` kept (checked with `comm` against the previous source); every `\ilink` resolves.
- Solutions rewritten as walkthroughs: problem restated, first observation, steps, answer at the end of each part. P7 is in a `prob` box; P6 builds its own orthonormal basis; P3's check integrand corrected to $1-2x-3x^2$.
- Verification: sympy/numpy (`verify.py` in scratch): coordinates $(2,2)$ of $(4,2)$; Gram--Schmidt on $\RR^3$ and Ex.~70 ($\|w_3\|^2=1/180$); Riesz vectors $6x-2$ and $(1,-i)$; wrong guess $(\frac72,\frac32,2)$ with residual dots $-2,-\frac32$ and distance $\sqrt{30}/2$; $P_Uv=\frac13(7,2,5)$, distance $\frac43\sqrt3$; Ex.~71; $P_{\PP_5}(\sin)$ coefficients $0.987862,-0.155271,0.005643$, max error $0.01598$ at $\pm\pi$, Taylor error $0.52404$; least squares $(\frac12,\frac12)$ with residual $(\frac12,-1,\frac12)$; `pinv` gives $(1,1)$; $\|x\|^2=\frac13$ on $[0,1]$.
- Commands: terms block regenerated for this file only (`terms_core.expected('math110')`); `python -B scripts/ink_figures.py .../handout.tex`; solutions `pdflatex` twice (0 overfull); `python -B scripts/check_handout.py <folder>`: 0 findings; `python -B scripts/verify_all.py <folder>`: 0 findings. All pages rendered at 100 DPI and changed figures at 240 DPI and inspected.
- Rubric: 1 Story PASS; 2 Picture, idea, proof PASS; 3 Language PASS (cold read by the rewriting agent; an independent critic review follows); 4 Complete PASS; 5 Layout PASS, with one known soft spot: the Prop.~92 box cannot fit under the Projectors subsection, so p.~16 ends about a quarter blank after the heading of 6.2; 6 Automated gate PASS.
- Open: week 9 labels orthogonality as Def.~45, but in the course notes Def.~45 is the angle and Def.~46 is orthogonality; this packet keeps Def.~46 for orthonormal lists (the notes introduce them right after Def.~46). Not changed here, since week 9 is outside this task.

## 2026-12-17: critic round (independent critic, one round)

- History cut to the problem each person was solving: no dates, nationalities or priority notes (Gram, Legendre); the Riesz/Fréchet infinite-dimensional statement is removed, and §4 now opens from the finite-dimensional question "is there $v$ with $p(1)=\int_0^1pv$ for all $p\in\PP_1(\RR)$?"; Moore and Penrose are named for the problem they solved (one best solution for every matrix: the shortest least-squares solution), with no mention of the four conditions.
- Euler's sum (in the course notes as a Parseval application): the trigonometric proof is removed; the computation is now the short "Optional example: Parseval's identity for $f(x)=x$" at the end of the Gram--Schmidt section (targets `sec-basel`, `ex-bessel-x`, `prop-basel` kept), ending with one plain scope sentence.
- Restored as stated and proved results: "Norm-reducing idempotents are orthogonal projections" ($P=P_U\iff\|Pv\|\le\|v\|$; target `name-norm-reducing-idempotents` back on it); $(U\cap W)^\perp=U^\perp+W^\perp$ in Prop.~90; the pointwise-error caution for the $\sin$ example (at $x=\frac12$: Taylor error $1.5\times10^{-6}$, projection error $4.7\times10^{-3}$); both directions of "an orthogonal list is independent iff every vector is nonzero"; "nonzero" in Schur's theorem.
- New named result "Subtracting the expansion leaves an orthogonal vector" (`name-residual-orthogonal`), cited by name in Bessel, Gram--Schmidt, Prop.~89 and Prop.~92(i) (no more "proof of Prop.~86, Step~3").
- Exercise overlap: the §5 opener now uses $U=\spn((1,2,2))$, $v=(3,0,3)$. Ex.~70 is the course notes' worked example (linked from other packets), so O1 was changed instead: it now asks for the best approximation of $x^4$ (answer $\frac45x-\frac15$, minimum $\frac4{225}$, checked with sympy). The pointer from Ex.~70 to Exercise P1 is removed.
- Added: Schur motivation (diagonal shows eigenvalues; orthonormal coordinates), method box "How to find an orthonormal basis that makes $\MM(T)$ upper-triangular", worked example $A=\begin{pmatrix}1&1\\-1&3\end{pmatrix}$ giving $\begin{pmatrix}2&-2\\0&2\end{pmatrix}$ (checked), caution that the rotation of $\RR^2$ has no upper-triangular matrix; method box "How to compute $T^\dagger b$" with $A^\dagger=(\overline A^{\mathsf T}A)^{-1}\overline A^{\mathsf T}$ for independent columns (invertibility proved); how to find the normal vector $n=(-1,1,1)$; the $\sin$ projection's normal equations with $\ip{\sin x}{x^k}$ for $k=1,3,5$ (sympy-checked).
- Order and wording: the basis-free Riesz proof is now §5.1 (uses only Prop.~89); §7 opens with a sentence, not an ungrounded display; best-approximation argument no longer repeated in the intro; ℓ² remark moved after Schur; walls of text split; bare link texts renamed by content (e.g. "$V=U\oplus U^\perp$ (Prop.~89)", "the null-space test (Prop.~91(b))"); theorem title "Best approximation: $P_Uv$ is the point of $U$ closest to $v$"; Hints section removed (both hinted facts are now proved in the text); exercises open with "P1--P7 are the homework; O1--O3 are additional practice."
- Figures redrawn: perpendicular feet (labels at \footnotesize, panel spacing), Gram--Schmidt (one $w_3$, label clear of the arrow), best approximation (competitor $u$ moved to $(-0.6,3.9,0)$ so $v-P_Uv$, $v-u$, $P_Uv-u$ labels separate; right-angle mark recomputed), Riesz level lines (axes labelled, no guide past $v$, black $\nul\psi$ label), pseudoinverse diagram (no $\nul T$ arrow to $\range T$, larger labels, $b$ box clear of the arrow). All inspected at 240 DPI.
- Layout: heading Needspace lowered in the preamble (sections open with one lead line), one Needspace relaxed around the best-approximation box, normal-equations example made breakable, basic-properties proof merged into three steps. Largest blank gap on any page except the last is now 14% of the text height (measured by script); solutions now 4 pages with no gap over 13%.
- Checks: `python -B scripts/check_handout.py <folder>`: 0 findings. `python -B scripts/verify_all.py <folder>`: the only finding is `terms-block-stale` in `math54/.../2026-10-26-gram-schmidt-least-squares/handout.tex`, a file another task is editing (outside this folder); this packet's terms block is current. All targets of the previous source kept; all `\ilink`s resolve. Pages rendered at 100 DPI, changed figures at 240 DPI.

## Opening and proof review · 2026-12-18

[Review of the section openings](../../../../../handoff/audits/core_m110-w10.md). The private course sources were unavailable for this pass.

Introduced orthogonality through coordinate calculations and best approximation. Corrected Gram–Schmidt after a dependent input, justified the distinction between finite and infinite expansions, and gave two routes to a minimum-norm least-squares solution.

Built both PDFs with `ink_figures.py`. The handout has 25 pages and the solutions have 4 pages. Reviewed the changed pages in both PDFs. All previous targets remain. Both `check_handout.py` and `verify_all.py` reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 4 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
