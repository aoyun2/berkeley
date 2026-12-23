# Packet Audit: MATH 110 Week 7 — Diagonalizability and the minimal polynomial (`2026-10-12-diagonalization-minimal-polynomial`)

- **Scope:** Week 7 (Notes Ch. 12–13, LADR 5C, 5D, 5B, HW7; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, auxiliary fragments `computations.tex`, `exam-practice.tex`, `exam-solutions.tex`, `gcd-worked.tex`, `interpolation.tex`, `relations.tex`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 33–36`, `Prop. 59–68`, `Ex. 53–60`, `F1–F11`, `LADR 5.14–5.67`, `HW7 P1–P7`, `M1–M5`, `M9`) preserve the verified packet structure and LADR 4e numbering (`5B–5D`).
- **Objectives:**
  1. Characterize upper-triangular matrices via invariant flags (`Def. 33`, `Prop. 59`), identify eigenvalues as diagonal entries (`Prop. 60`), and prove upper-triangularization over $\CC$ (`Prop. 61`) and split-minimal-polynomial equivalence (`LADR 5.40, 5.44`).
  2. Characterize diagonalizability via $\bigoplus E(\lambda_i,T)=V$ and $\sum\dim E(\lambda_i,T)=\dim V$ (`Def. 34`, `Prop. 62–63`), and apply the Gershgorin Disk Theorem (`LADR 5.66–5.67`).
  3. Compute $T^kv$ in closed form via eigenmodes (`Prop. 64`) for Markov chains, spectral gaps, PageRank, and Fibonacci sequences.
  4. Define the minimal polynomial $m_T$ (`Def. 35–36`), prove divisibility $q(T)=0\iff m_T\mid q$ (`Prop. 65`), roots equal eigenvalues (`Prop. 66`), $\deg m_T\le\dim V$ (`Prop. 67`, final-exam Bookwork B3), and diagonalizability $\iff m_T$ splits into distinct linear factors (`Prop. 68`) via Lagrange eigenspace projections (`F9`).
  5. Apply minimal-polynomial properties (`F1–F11`: polynomial inverses, block matrices, similarity/transpose/dual invariance, shifts/scalings/inverses, cyclic vectors, real vs. complex, repeated roots via $\gcd(p,p')$, odd-dimensional real operators) and compute $m_A$ and $A^k$ (`Methods 1–7`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-33`, `prop-59`..`prop-61`, `ex-54`), Figure 1, differentiation and rotation counterexample -> `HW7 P2`, `M2`.
  - Objective 2: Subsection 2.2 (`def-34`, `prop-62`, `prop-63`, `name-gershgorin-disk-theorem`, `ex-55`), Figure 2 (Gershgorin disks), repeated-eigenvalue examples -> `HW7 P1`, `HW7 P5`, `HW7 P6`, `M1`.
  - Objective 3: Subsection 2.3 (`prop-64`), Markov chain, spectral gap, PageRank, and Fibonacci examples -> `M9`.
  - Objective 4–5: Subsection 2.4 (`def-35`, `def-36`, `prop-65`..`prop-68`, `F1`–`F11`, `Methods 1–7`), Figure 3 (Lagrange interpolation), worked examples for all 7 methods and $A^k$ -> `HW7 P3`, `HW7 P4`, `HW7 P7`, `M3`, `M4`, `M5`.
- **Prerequisites & Terminology:** Relies on Weeks 1–6 (`(T1)`–`(T10)`): rank--nullity, dimension shortcuts, polynomials in $T$, division algorithm, Fundamental Theorem of Algebra, change of basis, quotient operator. New terms: upper-triangular/diagonal matrix, diagonalizable, eigenbasis, geometric multiplicity, Gershgorin disk, eigenmode, spectral gap, minimal polynomial, annihilate, cyclic vector, companion matrix.
- **Provenance & Publication:** `HW7 P1`–`P7`, `M1`–`M5`, `M9` (standard Math 110 / LADR 5B–5D problems). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 4 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract prose; removed forward reference to $m_A$ in Subsection 2.2 method box; replaced `the same argument` / `is clear` in `Prop. 60`, `Def. 36`, `LADR 5.40`, and `F11` with explicit steps; switched Figure 1 `\InkRegion[inkblue]` to neutral `inkslate`; fixed Figure 2 (`scale=0.52` $\to$ `0.65`, `pattern color=inkblue` $\to$ `inkslate`, and upgraded `scriptsize`/5pt subscript labels to `\footnotesize`); bumped `0.35pt`/`0.42pt` strokes to `0.5pt` and upgraded Figure 3 `scriptsize` labels to `\footnotesize`; expanded `HW7 P2`, `HW7 P5`, `HW7 P6`, `HW7 P7`, `M3`, `M4`, `M5`, and `M9` solutions into full step-by-step derivations.
  - SymPy verification: Verified Gershgorin eigenvalues of `A = [[-3+3i,3,0],[2,2+4i,2],[0,2,7-i]]`, `Prop. 64` Markov chain `P^k p_0`, Method 2/3/4/5/6 minimal polynomials, `A^5 = [[9,20],[-5,-11]]` and `[[41,40],[40,41]]`, `HW7 P3` factorization, `HW7 P6` minimal polynomial `(x-2)^2(x-3)`, `M1` minimal polynomials, and `M9` `A^-1` and `A^3 = 27A+10I` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–3.

## 2026-12-08 visual-pass repair

- Rephrased the F7 orbit caption so it renders as one line. The previous last line was the widow "mT (F7)."
- Moved the cubic formula above the local max and the simple-root label left of the crossing at $-2$, both with `\InkLabel`.
- No figure added. `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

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


## Layout pass for the wider template margins (2026-12-09)

- Needspace before Prop. 61 reduced from 26 to 16 lines so the theorem no longer leaves a third of a page empty.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- P1 states its matrices and questions directly instead of referring to Homework 6.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Monic and nilpotent are defined where they first appear.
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

- Prerequisites: the generated "Terms from earlier weeks" block had been inserted as item (d) of T3, because `terms.py` inserts before the first `\end{enumerate}` after Prerequisites. The nested (a)/(b)/(c) lists of T3, T6, T7 are now `itemize` with explicit labels, and the block sits at the end of the T-list, where `terms.py` will keep placing it.
- Removed forward references: the diagonalization method box no longer uses $m_A$ (eigenvalues come from the diagonal, the $2\times2$ formula, or the roots of a known annihilating polynomial, with the reason); the eigenbasis method's non-diagonalizable edge case gives $\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}^k$ instead of pointing ahead; the triangular shortcut no longer mentions $m_T$; the $T=\operatorname{diag}(2,3)$ vs.\ $N$ figure (it prints $m_T$) moved from before Def.~35 to after Prop.~68.
- Replaced jargon/spoiler prose ("off-diagonal coupling", the paragraph after the minimal-polynomial qbox that announced Props.~65--68) with plain statements; defined monic, lcm, gcd, similar and the dual map at first use; defined $\tr$ at its first use (rank-one item) since trace is Week 9.
- New worked example `ex-gershgorin-invertible` (disks, distances $\sqrt{18},\sqrt{20},\sqrt{50}$, invertibility) and a Gershgorin caution ($\begin{psmallmatrix}0&1\\4&0\end{psmallmatrix}$: a disk with no eigenvalue).
- Prop.~67 proof rewritten with named steps (why $q$ exists, why $1\le\dim U<n$, why $rp$ annihilates $T$). Ex.~58 is an example box. The split-polynomial eigenvalue fact after F7 now has its proof (T4). Method 6's justification uses F2, Prop.~67 and Prop.~65. Merged two cautions that had blank-line gaps; removed the study-advice line under Hints.
- Verified with sympy: Gershgorin eigenvalues $-4.032+3.135i$, $2.613+3.458i$, $7.419-0.592i$; eigenvalues $\pm2$ of $\begin{psmallmatrix}0&1\\4&0\end{psmallmatrix}$. Existing numbers unchanged.
- Built with `python3 -B scripts/ink_figures.py handout.tex` (solutions unchanged, PDF kept); `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings (one `chained-colons` in the new Gershgorin example and one `unintroduced-in-example-or-prob` on a shortcut label were fixed and rebuilt). Changed pages inspected at 80 dpi; no overfull lines, collisions or split boxes seen. No `\target` removed.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-10-12-diagonalization-minimal-polynomial` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-10-12-diagonalization-minimal-polynomial/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.

## Story rewrite (2026-12-17)

Scope: `handout.tex`, `solutions.tex` (and their PDFs). Every `\target`/`\hypertarget` id of the committed handout is still present (diffed against the pre-edit copy); every `\ilink` resolves.

- Structure: one section per main idea: Upper-triangular matrices; Diagonalizable operators (subsection Locating eigenvalues: Gershgorin disks); Powers of an operator: eigenmodes; The minimal polynomial; Diagonalizability from the minimal polynomial; Further properties of the minimal polynomial (inverse, blocks/similarity/triangular form, one vector at a time, real and complex scalars); Computing the minimal polynomial. Each section opens with its main statement in notation, then the problem that motivates it (no eigenbasis for $N$; a polynomial relation finds eigenvalues of $\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$ without eigenvectors; Week 3's Ex. 33 computed by repeated multiplication). Every `thmidea` box became prose before its result. Recap paragraphs after Props. 61, 62 and 65--68 removed (their content is in the section openings).
- Answer leakage removed (graded exercises were proved or worked in the text): F1 = P3(a,b), F2 = M4, F6 = P4 and M5, F9 = P7 (with the Lagrange proof of Prop. 68 and its figure), the "one eigenvalue only" shortcut = P5, "$T^3=T$ over $\RR$" = M3, the $m_T=x^2+1$ remark for the $90^\circ$ rotation = P1(a), the chain $x^3\mapsto\dots\mapsto0$ in Ex. 54 = P2, and two examples with $C^{\mathsf T}$ of P6 (now $M=\begin{psmallmatrix}1&0&0\\1&1&0\\0&0&4\end{psmallmatrix}$) and the $\begin{psmallmatrix}3&1\\0&3\end{psmallmatrix}$ block of M1(c) (now eigenvalue $4$). Nothing is lost: the proofs are in `solutions.tex` (P3, P4, M4, M5), and the Lagrange argument, the $g_j$ figure, the projection method box and the $(2,0)$ example moved to the P7 solution; the $m_T(1/x)$ caution moved to M5. The F1/F2/F6/F9 targets now sit on the inverse subsection, the method-1 remark, P4 and P7.
- Prop. 68 ($\Leftarrow$) is now the course notes' proof, strengthened as a new proposition (`name-distinct-factors-eigenbasis`: any product of distinct linear factors that sends $T$ to $0$ gives an eigenbasis), motivated by asking which part of $v$ is its $E(\lambda_1,T)$-part. Ex. 59 now follows from it directly. Prop. 68 ($\Rightarrow$) now proves the last equality.
- Eigenmodes: Markov example linked to Week 3 Ex. 33; spectral gap defined as $1-|1-2\varepsilon|$; new figure `fig-spectral-gap` ($\varepsilon=\tfrac14$ vs $\tfrac1{20}$, iterates on $x_1+x_2=1$); PageRank paragraph linked to Week 6's Google-matrix proposition and Prop. 57; Fibonacci tied to Week 1's recurrence subspace, with the nearest-integer consequence.
- Links: every T-item, proposition, method and fact citation carries a descriptive name; bare "Def. 36", "F7(b)", "method 2" fixed; "cosets" replaced by the basis $v_{m+1}+U,\dots$ of $V/U$; F11 Step C no longer cites the undefined label "F11"; "irreducible" removed.
- Terms block regenerated for this packet with `terms_core.expected` (the translate entry dropped); no hand edit.
- Verified (sympy): $M$ eigenvalues $1,1,4$, rank$(M-I)=2$, $E(1,M)=\spn(e_2)$, $E(4,M)=\spn(e_3)$, $M^2e_1=2Me_1-e_1$, $(M-I)^2(M-4I)=0\ne(M-I)(M-4I)$; $A=\begin{psmallmatrix}4&1&1\\0&4&1\\0&0&1\end{psmallmatrix}$: $(A-4I)(A-I)=\begin{psmallmatrix}0&3&1\\0&0&0\\0&0&0\end{psmallmatrix}$, $(A-4I)^2(A-I)=0$; $R=\begin{psmallmatrix}1&-2\\1&-1\end{psmallmatrix}$: $R^2=-I$; $P_\varepsilon^kp_0$ for $k=0..6$, $\varepsilon=\tfrac14,\tfrac1{20}$ (figure coordinates); $F_k=\mathrm{round}(\varphi^k/\sqrt5)$ for $k<40$; $A^{-1}=\tfrac16(5I-A)$ for $\begin{psmallmatrix}2&1\\0&3\end{psmallmatrix}$.
- Commands: `python -B scripts/ink_figures.py <packet>/handout.tex <packet>/solutions.tex` (7 and 1 inked figures, exit 0); `python -B scripts/check_handout.py <packet>`: 0 findings; `python -B scripts/verify_all.py <packet>`: 0 findings in this packet (2 `terms-block-stale` in Math 54 packets, other folders, not edited). All 33 handout pages skimmed at 80--110 DPI, solutions pages 3--4 at 90 DPI, `fig-spectral-gap` at 240 DPI; fixed a stranded qed (Prop. 62), a caption widow, a label on the axis, an overfull line (Ex. 57) and a solution box that ran off page 3.
- Rubric (author cold read; an independent critic reviews afterwards): 1 Story PASS; 2 Picture/idea/proof PASS; 3 Language PASS on the rewritten passages; 4 Complete PASS (all notes results Def. 33--36, Props. 59--68, Ex. 53--60 present; exercise results now live in solutions); 5 Layout PASS (two pages end about 40% short where a section or box would not fit); 6 Automated PASS.

## Critic round (2026-12-17)

Fixes for the 42 findings in the independent critic report (`critic_m110-w7.md`), one round. Every target id of the pre-rewrite handout is still present, and every `\ilink` resolves.

- Labels: course-notes results keep Def. 33--36, Prop. 59--68, Ex. 53--60. Every other result is F1--F11 in order of appearance: F1 one eigenvalue only, F2 invertibility from $m_T$, F3 restrictions and quotients, F4 direct sums, F5 similarity, F6 triangular and split, F7 one vector at a time, F8 real versus complex, F9 repeated roots, F10 odd-dimensional real spaces, F11 Gershgorin. The numbers F3, F4, F5 and F7 are unchanged because other packets cite them. The Prerequisites line explains the scheme. Ex. 53, 56, 57, 59 and 60 are now separate example boxes.
- Restored as stated results: F2 ($T$ invertible $\iff m_T(0)\ne0$, proved from Prop. 66 at $\lambda=0$) with the method-box stop step and the "use $m_T$" edge case, and F1 (only eigenvalue $\lambda$: diagonalizable $\iff T=\lambda I$, plus the triangular consequence), proved from an eigenbasis.
- Prop. 68: the motivation comes first, then the statement with part (b) (any product of distinct linear factors), then one proof, (b) and then (a). The separate distinct-factors proposition is merged into it, and its target is kept on Prop. 68.
- Gershgorin is its own final section. It now says what it is for, avoids the undefined $\FF^{n,n}$, defines $|z|$, gives the column version with a worked case, and the example tail is cut. The repeated-roots material is moved to Section 7.4. The odd-dimensional result has its own subsection, the statement comes before the idea, and Step B now proves $p(S)=0$.
- Section 2 now opens with the problem, and the main statement comes after $N$. "One dimension larger" now gives its reason. $V\ne\{0\}$ is assumed throughout.
- Eigenmodes: $p_0$, $\pi$ and $p_k$ are defined for $P_\varepsilon$. The bottleneck metaphor is cut. The PageRank paragraph defines $P$, $\alpha$, $r$ and $G$ and cites the Week 6 results. "Non-limit modes" is gone, and the Fibonacci setup is shortened. `fig-spectral-gap` is redrawn as the first entry of $p_k$ against $k$ for $\varepsilon=\tfrac14$ and $\tfrac1{20}$, which shows the factor per step.
- Computing section: the powers method handles roots of any multiplicity ($d$ unknowns, $d$ equations). Method 3 has its reasons inline instead of "step 4 of Prop. 67". The permutation argument now gives the pigeonhole reason. The "not similar" shortcut is shortened to a rank argument.
- Figures: Figure 1 panel (a) is redrawn because its labels overlapped. The "zeros" label sits below the shading. The Gershgorin $\lambda_1$ label is moved off $a_{11}$.
- Solutions: each solution opens with what a solver notices first and ends with the answer. P5's last sentence is rewritten. P7 cites Prop. 62(iii), defines Lagrange interpolation, and its tail sits in two "P7 (continued)" boxes. The `prob` box is a minipage, so one box would run off the page. P1 links F8. P6 has one display per candidate. M5 defines $q$ before the remark about it. P2 gives the reason that $D^j\ne0$.
- Not changed: the "(T11)" number on the generated terms item (item 16) comes from the terms block that `scripts/terms.py` owns. Items 31 and 39--42 report no error or no loss.
- Verified: $(C-2I)(C-3I)^2=\begin{psmallmatrix}0&1&0\\0&0&0\\0&0&0\end{psmallmatrix}$ and $(C-2I)^2(C-3I)=0$ (sympy). $m_T$ of P3 factors as $(x-1)^2(x^2+3x+4)$. Figure data: $\tfrac12+\tfrac12(1-2\varepsilon)^k$. Column Gershgorin example: $\begin{psmallmatrix}1&2\\0&3\end{psmallmatrix}$.
- Commands: `ink_figures.py` on handout and solutions (exit 0). `check_handout.py <packet>`: 0 findings. `verify_all.py <packet>`: 0 findings. All 34 handout pages and solutions pages 1--5 skimmed at 80 DPI. Figure 1, `fig-spectral-gap` and the Gershgorin figure inspected at 240 DPI.

## Core-idea pass (2026-12-17)

- Section 2 (`Diagonalizable operators`): added the closing remark after `ex-lower-triangular-M` pointing to Week 8 (`2026-10-19-generalized-eigenvectors-jordan`) that $\nul(T-\lambda I)^k$ supplies the remaining directions when eigenspaces do not fill $V$.
- Section 4 (`The minimal polynomial`): opened directly from linear dependence of $I,T,\dots,T^{n^2}$ in $\LL(V)$ ($\dim\LL(V)=n^2$, Week 3 Prop. 26) to motivate the existence of $m_T$, followed by the $A=\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$ eigenvalue computation without preview narration; Gershgorin disks and real-vs-complex subsections kept intact. Replaced `cosets` in `computations.tex` with `affine subsets parallel to $U$`.
- Verification: `python -B scripts/ink_figures.py` synced 7 inked figures; `check_handout.py` and `verify_all.py` on this folder: 0 findings; changed pages inspected via `pymupdf` (kept F3 part (b) unsplit across p.18--19 via `\Needspace{8\baselineskip}`).

## Recheck of the section openings, 2026-12-17

- Use dependence of powers to define the minimal polynomial and complete eigenspace bases.
- Compared the current sources with the week 7 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-22: meta commentary removed

- Sentences about the handout itself were cut or restated as mathematics (new `meta-commentary` patterns in `check_handout.py`). No result, example, figure or exercise changed. Rebuilt; `check_handout.py`: 0 findings.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 4 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
