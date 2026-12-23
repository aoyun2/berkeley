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

## 2026-12-16: story rewrite (motivation in the text, split subsections, new figures)

What changed in `handout.tex`
- Section 2 is now twelve subsections, each starting from the equation or computation that needs the idea: $Tv=w$ for systems, $Dp=2x$ and the recurrence $S^2=S+I$ (linear maps, algebra of maps); "two values determine $T$" (linear map lemma, then Prop. 20 as its direct-sum form); solutions of $Tv=w$ as one solution plus $\nul T$ (null space, range, injectivity); the dimension count on $D$ and on $T(x,y)=x+y$ (rank--nullity); pigeonhole for finite sets (Prop. 25); Ex. 28 before Def. 16--17; coordinates and $\MM(Tv)=\MM(T)\MM(v)$ before Def. 19; the wrong entrywise guess on $N=R_{-\pi/2}P$ before Def. 20; two predictions for $\dim\nul A$ before column rank = row rank; the 100-click question before stochastic matrices.
- Motivation boxes and `thmidea` boxes removed; their content is in the prose before each result.
- Added (nothing removed; every HEAD `\target` id, example, result, proof step, exercise and hint is present): one-line linearity test with $T(0)=0$ and linear combinations; conjugation over $\RR$ versus $\CC$; evaluation and Fourier-coefficient maps; values on a non-standard basis, and on a list that does not span; operator built from two lines; solutions of $Tv=w$; rank--nullity for a restriction and rank of a product; the caution that Prop. 25(a) fails in infinite dimension; three conditions with two independent; basis-order caution for $\MM(T)$; the map $L_A$; permutation matrices; rank of a map = rank of its matrix; a system over $\RR$ with one free unknown; the $\FF_2$ caution; closed form $p_k$ for Ex. 33 with its plot; row-stochastic convention caution.
- New figures: linear versus shifted map on $\RR^2$; $P$, $R_\theta$, $N$ on the unit square; solution sets of $x+y=c$; convergence of $p_k$. Kept: the $D$ basis-split figure, $P$ versus $N$, the coordinate square, the $A=CR$ figure, the three-page graph.
- `solutions.tex`: citations use descriptive link text; P2(a), P5(b), P5(c), P6 state the reason for each claim.

Finishing pass (after the drafting was interrupted)
- Proof-end squares placed on the last line of each proof (`\qedhere`), no stranded squares.
- Displays for four stretched lines (dependent-list example, the dimension count opening Rank--nullity, $S(p)=p(1)-p(0)$, the check in Ex. 31).
- $A=CR$ figure: `row $i$` label in black on the amber band, $C$ moved below its box (a column rule crossed the letter), formula line lowered.
- Two sentences reworded to literal statements (vector entries; the two predictions for $\dim\nul A$).

Verification
- Content check against HEAD: `comm` on `\target{...}` and `\label{...}` ids, handout and solutions: none missing. Exercises and Hints sections identical to HEAD (`diff`). Environment counts HEAD -> now: examples 25 -> 33, propositions 11 -> 16, theorems 2 -> 2, definitions 3 -> 9 (split, none dropped).
- sympy: $P^kp_0=(\tfrac14+2^{-k-1},\tfrac12,\tfrac14-2^{-k-1})$ for $k=1,\dots,7$ and $p_3=(5/16,1/2,3/16)$; $CR=A$ with rank 2; $\MM(T)(1,2,1,0)^{\mathsf T}=(4,2i,0,-2i)$; $S_\sigma^3=I_3$; $T(a,b)=(a+b,2a-2b)$; $\MM(S)\MM(D)$ and $\MM(D)\MM(S)=I_3$; Ex. 30 $=(46,67)$.
- Build: `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-09-14-linear-maps-matrices/handout.tex` (9 inked figures, 30 pages); solutions built with pdflatex twice (3 pages).
- Gate 3: all 30 pages read at 100 DPI, the four new figures and the $A=CR$ figure at 240 DPI; after the fixes all pages skimmed again at 72 DPI and the $A=CR$ figure at 240 DPI. No overflow, no touching brackets, no text on a box-title line, no split figure.
- `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-14-linear-maps-matrices`: 0 findings. `check_prose.py handout.tex`: 45 heuristic candidates (cadence and repetition counts on math-heavy sentences and the unchanged exercise labels), none acted on.
- Rubric: story and motivation, definitions before use, linked citations, figures after the math, completeness against HEAD: pass. Not done: a fresh-context Blunt Student critic round (no Agent tool in the finishing pass); the cold read was done on the rendered pages.

## 2026-12-16: Blunt Student fix round (critic findings 1--23 and the three lost items)

Restored from HEAD
- Method box "How to multiply matrices and use them to evaluate a map" (after the proof of Prop. 27).
- The dependent-conditions sentence in the box "How to compute the dimension of a subspace by rank--nullity", linked to the example with three conditions.
- $I_nM=M$ for $M\in\FF^{n,p}$ in Prop. 27(b) and its proof.

Critic items
- 1, 20: the closing sentence of the Markov subsection claimed convergence for stochastic matrices in general. Replaced by the permutation-matrix example (moved here from the matrix-product subsection, target `ex-permutation-matrices` kept), a second example whose iterates $e_2,e_3,e_1,\dots$ do not converge, and a caution on non-convergence and non-unique stationary distributions ($I_n$); one sentence says the convergence question needs eigenvalues.
- 2: Null space and range opens with $Tu=Tv\iff T(u-v)=0$ only; the dimension identity is no longer asserted before rank--nullity; $\range T$ is not used before Def. 14/15.
- 3: the matrix subsection works the $3\times2$ array of $T\colon\RR^2\to\PP_2(\RR)$ before Def. 16/17; Ex. 28 now follows the definition and the method box; $m,n$ stated as $\dim W,\dim V$.
- 4: solution vector $p\to v_0$ (and $x_0$ for systems, figure label included); matrix entries $m_{jk}\to b_{jk}$; antiderivative map $S\to J$; permutation operator $S_\sigma\to Q_\sigma$; one clause separates the stochastic matrix $P$ from the projection $P$. Left as they are: $S$ for the backward shift and for an arbitrary map (the exercises use $S$), $T$ for the map of each example.
- 5: proof of Prop. 27(a) names the three bases and the sizes of both matrices.
- 6: the first subsection starts from the three equations $Tv=w$ and their common property; "linear map" is defined once (Def. 11). New prerequisite (W5) defines $\PP(\FF)$, $\PP_m(\FF)$ and $\dim\PP_m(\FF)=m+1$; sequences are described where the shift first appears.
- 7: H1 (product rule) and its proof moved to the end of Prerequisites, target `fact-H1` kept.
- 8, 17, 21: language-model paragraph, Cayley sentence and Fourier-coefficient bullet removed (all three were added in the 2026-12-16 rewrite, none is in HEAD).
- 9: the generated terms list is unchanged (it is produced by `scripts/terms.py`); (W5) adds the missing polynomial spaces.
- 10: Consequences opens with $\dim\range T=\dim V-\dim\nul T$ and derives the two statements from that equation.
- 11: Rank opens with a worked $3\times3$ system counted by columns and by rows (both give $\dim\nul A=1$), the same matrix as the $A=CR$ example.
- 12: solution-set proposition: the two steps that repeated the proposition on $Tv=w$ are one step that cites it.
- 13: the null-space check is a displayed sentence under the existence method box.
- 14: Prop. 20 is introduced by the problem it solves ($Tu=3u$ on $\spn((1,1))$, $Tu=u$ on $\spn((1,-1))$).
- 15, 16, 18, 19: the $\FF_2$ check and count are separate sentences; Ex. 27 uniqueness reworded; the six cross-sentence pointers repeat their noun; the caution after Prop. 25 names and links the statement.
- 22: first shortcut carries the shape check, third the row-count option.
- 23: underbrace display replaced by sentences; solution-set figure redrawn at 1.2 cm per unit with each line labelled at its lower end; inline `psmallmatrix` replaced by displays; `\@secpenalty=0` in the preamble removes the half-empty pages before subsections 2.2 and 2.5.
- Exercise R2 cites Exercise P1(b) as a link.

Verification
- `\target{...}` ids of HEAD against the current file (`comm -23`): none missing.
- sympy: $\nul A=\spn((-2,1,0))$ and rank $2$ for $A=\begin{psmallmatrix}1&2&0\\2&4&1\\3&6&1\end{psmallmatrix}$; $Q_\sigma e_1=e_2$, $Q_\sigma^2e_1=e_3$, $Q_\sigma^3=I_3$, $Q_\sigma(\frac13,\frac13,\frac13)^{\mathsf T}=(\frac13,\frac13,\frac13)^{\mathsf T}$; the two columns of $\MM(R_{-\pi/2})\MM(P)$; rank $2$ of the $\FF_2$ coefficient rows.
- Build: `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-09-14-linear-maps-matrices/handout.tex` (9 inked figures, 31 pages). `solutions.tex` unchanged in this round.
- `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-14-linear-maps-matrices`: 0 findings. `verify_all.py` on the packet: no finding in this packet (one `terms-block-stale` in a Math 54 packet).
- Gate 3: all 31 pages read at 62 DPI contact sheets, the solution-set figure at 240 DPI. Remaining: about a third of p. 27 and of p. 28 is empty, before the list of Markov terms and before the convergence plot; two rebuilds with different `\Needspace` values did not move those breaks.
- Not run: a fresh-context second critic round.

## 2026-12-17: core-idea openings and vocabulary pass

- Rewrote the openings of `Linear maps` (preserving vector-space operations determines $T$ on a basis), `Null space and range` ($\nul T$ as directions lost, $\range T$ as outputs that survive), `Rank--nullity` (lost vs. surviving basis directions), `The matrix of a linear map` (coordinate dependence before the first example), and `Stochastic matrices and Markov chains` (matrix repetition $p\mapsto Pp$ across three states $A,B,C$, removing the outside web-surfer story and adding the forward link to Week 6 PageRank); `Ex. 33` changed to `longexample`.
- Verification: `python -B scripts/ink_figures.py` synced 9 inked figures; `check_handout.py` and `verify_all.py` on this folder: 0 findings; changed pages rendered and inspected via `pymupdf`.

## Recheck of the section openings, 2026-12-17

- Derive matrix multiplication and rank from linear maps and clarify Markov iteration.
- Compared the current sources with the week 3 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
