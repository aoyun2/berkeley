# Packet Audit: MATH 110 Week 5 — Quotient maps, isomorphism theorems, dual spaces (`2026-09-28-quotients-duality`)

- **Scope:** Week 5 (Notes Ch. 9–10, LADR 3E–3F, HW5; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 25–29`, `Prop. 40–51`, `Ex. 43–47`, `LADR 3.104–3.133`, `HW5 P1–P7`, `R1–R2`, `E1`) preserve the verified packet structure and LADR 4e numbering (`3E–3F`).
- **Objectives:**
  1. Define the quotient map $\pi\colon V\to V/U$ (`Def. 25`), prove $\dim(V/U)=\dim V-\dim U$ and construct coset bases (`Prop. 40`), and prove the First Isomorphism Theorem $V/\nul T\cong\range T$ (`Prop. 41`).
  2. Prove the universal property of induced quotient maps (`Prop. 42`: $T(U_1)\subseteq U_2$), the Second Isomorphism Theorem $U/(U\cap W)\cong(U+W)/W$ (`Prop. 43`), and the Third Isomorphism Theorem $(V/W)/(U/W)\cong V/U$ (`Prop. 44`).
  3. Define linear functionals, the dual space $V'$, and the dual basis (`Def. 26–27`), prove coordinate extraction (`Prop. 45`), and prove that the evaluation map $j_V\colon V\to V''$ is injective and a natural isomorphism in finite dimensions (`Prop. 46, 48`).
  4. Define the dual map $T'\colon W'\to V'$ (`Def. 28`, `Prop. 47`) and annihilator $U^0$ (`Def. 29`), prove $\dim U+\dim U^0=\dim V$ (`LADR 3.125–3.126`), and prove $\nul T'=(\range T)^0$, $\range T'=(\nul T)^0$, and $\MM(T',C',B')=\MM(T,B,C)^{\T}$ (`Prop. 49–51`, final-exam Bookwork B2).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-25`, `prop-40`, `prop-41`), Figure 1 (`tikzcd`), $\RR^3/\spn((1,1,0))$ and integration examples -> `HW5 P1`, `R1`.
  - Objective 2: Subsection 2.2 (`prop-42`..`prop-44`), well-definedness and polynomial quotient examples -> `HW5 P2`.
  - Objective 3: Subsection 2.3 (`def-26`, `def-27`, `prop-45`, `prop-46`), dual-basis examples in $\RR^2$ and $\PP_1(\RR)$ -> `HW5 P3`, `HW5 P4`, `HW5 P7`, `E1`.
  - Objective 4: Subsection 2.4 (`def-28`, `def-29`, `prop-47`, `prop-48`, `prop-49`..`prop-51`, `name-ladr-3-125-dimension-of-the-annihilator`), Figure 2, annihilator and Markov-reward examples -> `HW5 P5`, `HW5 P6`, `R2`.
- **Prerequisites & Terminology:** Relies on Weeks 1–4 (`(W1)`–`(W5)`): basis extension, linear map lemma, rank--nullity, isomorphisms, matrices, and quotient spaces. New terms: quotient map, natural isomorphism, linear functional (covector), dual space, dual basis, double dual, dual map, annihilator.
- **Provenance & Publication:** `HW5 P1`–`P7` (`LADR 3F.1` and standard Math 110 problems), `R1`–`R2` (Practice Midterm 2 Q1, Q2), `E1` (dual basis computation). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 4 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract prose; eliminated the forward reference to $T'$ in `Prop. 48` by moving `Prop. 48` (`\target{prop-48}` preserved) to Subsection 2.4 right after `T'` is defined; removed metaphor (`survives`) and `obvious`; cleared the baseline `check_handout.py` `label-on-line` finding on p3 (`'‹'` / `\cong`) by shifting `\cong` (`yshift=-4pt`) and `\Tt` (`yshift=2pt`) clear of the `tikzcd` arrow shaft; bumped `0.35pt`/`0.42pt` strokes to `0.5pt` and `scriptsize` labels in Figure 2 to `\footnotesize`.
  - SymPy verification: Verified dual bases of `((1,2),(0,1))` and `((1,1),(1,-1))`, `E1` expansion `psi = 4 phi_1 + 2 phi_2`, `HW5 P6` annihilator `spn((1,-1,1))`, and `Ex. 46` matrix transpose in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–2.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure after `Def. 29` visualizing linear functionals $\varphi\in V'$ as parallel level lines $\varphi(v)=-1,0,1,2$ with $\ker\varphi$ through $0$, contrasting $U\subseteq\ker\varphi\iff\varphi\in U^0$ against $U\not\subseteq\ker\psi\iff\psi\notin U^0$, using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Rebuilt with two-pass `pdflatex` (`0` overfull boxes), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

`verify_all` was already 0 findings. Pages 1--8 had no `tikzpicture` (the factorization diagram is `tikzcd`), so one figure was added before Prop.~43: $U=\spn((1,0))$ meets each parallel coset of $W=\spn((1,1))$ once, with two lines on why $U/(U\cap W)$ matches $(U+W)/W$. Split the long integration example, the double-dual injectivity argument, and the Markov reward paragraph. Rebuilt; `python -B scripts/verify_all.py` on this handout returned 0 findings.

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

- Rewrote the four Motivation resolutions with the concrete opening objects: $\RR^3/\nul T\cong\RR^2$ for $T(x,y,z)=(x+y,y+z)$; the two rules on $\RR^2/\spn((1,1))$; the dual basis $x,\,y-2x$ of $(1,2),(0,1)$ with $3x+y=5\varphi_1+\varphi_2$; and $\nul A'=\{0\}$, $\range A'=\{a_1-2a_2+a_3=0\}$ for the opening $2\times3$ matrix (new numbers checked with sympy).
- The Second Isomorphism Theorem summary became a worked example ($\spn(e_1,e_2)/\spn(e_2)\cong\RR^3/\spn(e_2,e_3)$, dimension 1, with bases).
- Removed forward references: Prop. 42 from the quotient-isomorphism method box (replaced by the reason), Prop. 49 from the dual-map method box (covered by the resolution after Prop. 49), and the annihilator dimension formula from "Basic properties" (the consequence now follows the formula's proof).
- Removed the source tag "Notes Ex. 36" (surjectivity of $D$ now proved inline) and the remark about other books' notation $V^*$.
- Solutions P1: replaced the "(Check: 4=2+2)" tag with a sentence; "well-defined" replaced by the plain statement.
- Built with `python3 -B scripts/ink_figures.py handout.tex` and `pdflatex` twice for solutions (TEXINPUTS=.:templates//:), one build at a time; all exit 0. `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Every changed page rendered at 80 dpi and inspected (no overflow, split lists or stranded headings). No figure geometry changed. New numbers checked with sympy (nullspace and rank of the 2x3 matrix, inverse of the dual-basis matrix) or by hand (three-lines count 1+1-0+1-1=2; 3x+y=5(x)+(y-2x)). Cold read: every Motivation box is resolved by a \qlink sentence naming its concrete example; no forward references remain in the edited passages.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-28-quotients-duality` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-09-28-quotients-duality/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.

## Story rewrite completed (2026-12-17)

- Finished the interrupted rewrite. The handout now has one section per main idea: the quotient map and First Isomorphism Theorem (opens on $T(x,y)=(x+y)(2,1)$ with a two-panel figure of translates of $\nul T$ sent to points of $\range T$), maps between quotients (figure of $x-y$ against $x$ on the cosets of $\spn((1,1))$), the Second and Third Isomorphism Theorems (motivated by the dimension identity), the dual space (coordinate-functional opening with a level-line figure), the double dual, the dual map, and annihilators with $\nul T'$, $\range T'$. Every `thmidea` box became prose before its result; new examples got targets; all HEAD targets, results, proofs, examples and problems are still present (checked by diffing `\target` ids against HEAD).
- Restored two problem statements that the interrupted draft had changed: R1 is again $E(p)=(p(1),p'(1))$ (as its solution assumes), and P7 again assumes $V$ finite-dimensional.
- Prose fixes: "numerator space" replaced by the literal statement for $X/Y$; the Third Isomorphism Theorem motivation rewritten with explicit vectors $v,v'$; W3 cited for "same dimension implies isomorphic"; self-citation removed inside Prop. 45; annihilator-figure caption rewritten (no personification, $w$ explained) and given `fig-annihilator`; the $w$ label moved off the stipple (checker `label-on-ink` finding).
- Solutions: kept the four `\boldsymbol` answers in R1; P7 cited `prop-43` as "Dual dimension", now `def-26`; P5 rewritten in the handout's dual-basis notation $\varphi_k,\psi_j$; bare "P4(b)" and "rank--nullity" references are now links (Prop. 45, Prop. 24); P1(b) names the First Isomorphism Theorem; a line-skip guard keeps the wide tildes of $\widetilde E$ clear of the line above.
- Verification: sympy rechecked the Markov reward example ($Pp=(0.7,0.3)$, $f^\T Pp=1.6$, $P^\T f=(1.2,2)$), the dual basis matrix inverse, the coordinates $(4,1,7)=4(1,1,0)-3e_2+7e_3$, $\nul A=\spn((1,-2,1))$ and rank 2, both annihilators. Figure coordinates for the opening figure checked against $x+y=c$, $c=-1,0,1,2$ and images $c(2,1)$.
- Build: `python -B scripts/ink_figures.py` on handout.tex and solutions.tex (exit 0; 19 and 3 pages). `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-28-quotients-duality`: 0 findings. Every page skimmed at 100 DPI; the changed figure page (15) and solutions page 2 inspected at 240/600 DPI. Rubric cold read: no forward references, every cited result linked, no metaphors in the edited passages.

## Critic fixes, m110-w5 (2026-12-17)

Baseline for "nothing lost": commit 972bba9. Every `\target` id of 972bba9 and of HEAD is still present (checked with `comm` on the sorted id lists), and all 10 problems remain.

- **Answer leakage (critic 1).** All exercises and propositions are kept. The text no longer proves an exercise in the exercise's own words: Prop. 42 states only the existence of $\Tt\colon V/U\to W$ for $U\subseteq\nul T$, and a sentence points to Exercise P2 for uniqueness and $\nul\Tt$ (no exercise is cited as the source of a fact). Prop. 45 is proved by a different route (independence plus $\dim V'=n$; coefficients by evaluation; $R(v)=\sum\varphi_j(v)v_j$ equals $I$ by the linear map lemma). Prop. 46 injectivity uses a coordinate functional of an arbitrary basis (P7's solution extends $v$ to a basis); the 10-line exchange argument for infinite bases became the same 3-line coordinate argument. Prop. 47 is proved pointwise. Prop. 49 is proved by reversing one arrow at a time ($E_{jk}'$ sends $\psi_j$ to $\varphi_k$) and linearity of $T\mapsto T'$ (P5's solution computes $(T'\psi_j)(v_k)$). The surjectivity of a nonzero functional is proved by dimension ($\range\varphi\subseteq\FF$, $\dim\FF=1$). New examples replace the copies of exercises: annihilator of $\spn((1,2,0),(0,1,1))$ (was P6's $U$, and over $\QQ^3$ with a sign flip), $T(x,y)=x+4y$, $\ell(t)=-2t$ (was R2(d)), $\psi=x+3y=7\varphi_1+3\varphi_2$ (was E1's $\psi$). Shortcuts and P2's hint no longer cite or solve exercises.
- **Kept on purpose (critic 4):** R1 stays $E(p)=(p(1),p'(1))$ and P7 stays finite-dimensional, as corrected to match their solutions.
- **Coset (2):** W5 now defines coset and representative (linked to Week 4 Def. 22); §2 uses "coset" throughout.
- **Markov (3):** new §9 "The dual map of a Markov chain" with a two-state chain figure, both ways of computing the mean reward, the $k$-step identity, the row convention (matrix renamed $Q$), and the payoff: $\one^{\T}P=\one^{\T}$ plus Prop. 51 gives $x\ne0$ with $Px=x$ (new proposition `name-stochastic-fixed-vector`, worked example $x=(5,1)^{\T}$), with forward links to Week 6 `sec-pagerank` and `prop-57`.
- **Solutions (5):** spoiler openers removed; each solution restates its problem in italics and states the answer at the end of its part; R2(a) now says why $\varphi\circ T$ is linear; `\LL` defined in solutions.tex.
- **Naturality (6):** motivation rewritten as a return to the double dual; new example `ex-naturality-matrix` shows $T''\circ j=j\circ T$ on a shear and the failure of $v\mapsto v^{\T}$ unless $A=A^{\T}$.
- **Prop. 46 (7):** caution now names the trap ($j_V$ not surjective for $\PP(\RR)$; existence proof beyond scope).
- **Theorem 49/50/51 (8, 9):** items reordered and named by what they say; the second proof of $(\nul T)^0\subseteq\range T'$ moved after the proof as a construction of the preimage, with its reason; the recap paragraph cut to two sentences.
- **Other items:** §3 opening grounds $U_1,U_2$ and handles the target-$W$ case as $U_2=\{0\}$ (10); iso maps renamed $\alpha,\beta$, composable maps use $Z$ (11); dual-basis figure redrawn wider with the path $v_1+v_2+v_2$ and the remark that $v_1$ lies on $\varphi_2=0$ (12); collapse figure labels match by $c$ and no longer touch the axis (13); annihilator figure without $w$, $2w$ and stipple, $U$ drawn as the level line, new $\RR^2$ text before it (14); Third Isomorphism paragraph proves $U/W$ is a subspace before use and the induction remark links Week 7 Prop. 67 (15); section leads define their symbols (16); $\dim\FF=1$ (17); polynomial-quotient example rewritten (18); infinite-quotient bullets named (19); shortcuts rewritten (20); proofs end with `\qedhere` (no floating QED gaps), Prop. 45 statement compacted (21); double-dual opening rewritten with both bases spelled out (22); summary figure arrows labeled $\nul T\mapsto(\nul T)^0$, $\range T\mapsto(\range T)^0$, placed after the theorem, `fig-dual-summary`, caption names Prop. 50 (23).
- **Restored:** "changing $v_2$ can change $\varphi_1$" (caution, basis $(1,0),(1,1)$ gives $\varphi_1=x-y$) and the old dual-map opening question (now `name-dual-map-questions`, answered by Prop. 49 and the row-rank corollary).
- **Verification:** sympy: $Pp=(0.7,0.3)$, $f^{\T}Pp=8/5$, $P^{\T}f=(6/5,2)$, $f^{\T}P^kp=((P^{\T})^kf)^{\T}p$ for $k=1,2,3$, $P(5,1)^{\T}=(5,1)^{\T}$; null spaces of $(1,2,0),(0,1,1)$ and of $(1,2,3)$; $(0\ 1)A=(0\ 1)$, $Ae_2=(1,1)$ for the shear; $7x+3(y-2x)=x+3y$; $\nul\begin{psmallmatrix}1&2&3\\4&5&6\end{psmallmatrix}$ and both rows orthogonal to $(1,-2,1)$. Generated terms block refreshed with `python -B scripts/terms.py` (only this folder's change kept).
- **Build and checks:** `python -B scripts/ink_figures.py` on handout.tex (21 pages) and solutions.tex (4 pages); `python -B scripts/check_handout.py` on the folder: 0 findings; `python -B scripts/verify_all.py` on the folder: 0 findings here (one pre-existing `terms-block-stale` in Week 7, present also with this file's HEAD version). Every page rendered at 100 DPI and inspected; the five changed figures inspected at 240 DPI. Rubric cold read done section by section.
- Vocabulary (2026-12-17): "shear" removed (Axler never uses the word); the title of the naturality example now reads "on $T(x,y)=(x+y,y)$". Rebuilt with `ink_figures.py` (exit 0); `check_handout.py`: 0 findings; page 15 viewed at 100 DPI.
- Core-idea and vocabulary pass (2026-12-17): aligned quotient vocabulary with Week 4 (`affine subset` parallel to $U$ instead of `coset`/`translate`/`representative`) in `handout.tex` and `solutions.tex`, changed the naturality example target to `\target{ex-naturality-matrix}`, removed `level set`/`level line` in §7 and `fig-annihilator`, added the coarser-equality sentence in §1 and linear-measurement opener in §4, and rewrote §5 (`The double dual`) around determination by all measurements; rebuilt with `ink_figures.py`, `check_handout.py` and `verify_all.py` on this folder: 0 findings; changed pages inspected via `pymupdf`.

## Recheck of the section openings, 2026-12-17

- Explain the dual map by composition and compare the two identifications by evaluation.
- Compared the current sources with the week 5 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 4 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
