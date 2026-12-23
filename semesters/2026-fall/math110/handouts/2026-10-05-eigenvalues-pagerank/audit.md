# Packet Audit: MATH 110 Week 6 — Invariant subspaces, eigenvalues and eigenvectors, PageRank (`2026-10-05-eigenvalues-pagerank`)

- **Scope:** Week 6 (Notes Ch. 11, LADR 4, 5A, HW6; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 30–32`, `Prop. 52–58`, `Ex. 48–52`, `LADR 4.8–4.16, 5.2–5.52`, `HW6 P1–P7`, `R1–R3`, `E1`) preserve the verified packet structure and LADR 4e numbering (`4, 5A`).
- **Objectives:**
  1. Define $T$-invariant subspaces, restriction $T|_U$, and quotient operator $T/U$ (`Def. 30`), and relate $1$-dimensional invariant subspaces to eigenvectors/eigenvalues (`Def. 31–32`, `LADR 5.4, 5.7`).
  2. Prove the polynomial division algorithm (`LADR 4.8–4.11`), the Fundamental Theorem of Algebra (`Prop. 52`, with analytic lemmas `K1–K2` proved at the end), and factorization over $\CC$ and $\RR$ (`LADR 4.14–4.16`).
  3. Prove that every operator on a finite-dimensional complex space has an eigenvalue (`Prop. 53`, without determinants) and that eigenvectors for distinct eigenvalues are linearly independent (`Prop. 54–55`).
  4. Compute eigenvalues and eigenspaces of $2\times 2$ matrices via $\chi_A(\lambda)=\det(\lambda I-A)$ (`Prop. 56`) and of operators via polynomial relations/leading terms (`Ex. 52`).
  5. Prove $\|Px\|_1\le\|x\|_1$, $|\lambda|\le 1$, and $\lambda=1$ for stochastic matrices (`Prop. 57`), and prove existence, uniqueness, and geometric convergence of damped PageRank (`Prop. 58`, final-exam Blueprint 4).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 2.1 (`def-30`..`def-32`, `name-one-dimensional-invariant-subspaces`, `name-ladr-5-7-four-ways-to-say-lambda-is-an-eigenvalue`, `ex-49`), Figure 1 -> `HW6 P1`, `HW6 P6`, `R2`.
  - Objective 2: Subsection 2.2 (`name-division-algorithm`, `prop-52`, `name-factorization`, `fact-K1`, `fact-K2`), $x^3-1$ factorization example -> underpins complex eigenvalues.
  - Objective 3: Subsection 2.3 (`name-polynomial-of-operator`, `name-rules-for-p-of-T`, `prop-53`, `prop-54`, `prop-55`), rotation and $\sin kx$ examples -> `HW6 P2`, `R1`, `R3`.
  - Objective 4: Subsection 2.4 (`prop-56`), complex/repeated/transpose/$xp'$ examples -> `HW6 P3`, `HW6 P4`, `HW6 P5`.
  - Objective 5: Subsection 2.5 (`prop-57`, `prop-58`, `fact-K3`), Figure 2, three-page web and Google matrix examples -> `HW6 P7`, `E1`.
- **Prerequisites & Terminology:** Relies on Weeks 1–5 (`(W1)`–`(W4)`): dimension bounds, linear dependence lemma, finite-dimensional invertibility, $2\times 2$ determinant, stochastic matrices, and induced quotient maps. New terms: invariant subspace, restriction/quotient operator, eigenvalue, eigenvector, eigenspace, characteristic polynomial ($2\times 2$), stationary distribution, damping parameter, PageRank, Google matrix.
- **Provenance & Publication:** `HW6 P1`–`P7`, `R1`–`R3` (Midterm 2 review P3, P7, T/F), `E1` (PageRank by hand). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 5 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract motivating prose preserving all worked computations; replaced `is clear` in `K3` and `HW6 P6` with explicit justifications; bumped `0.35pt`/`0.45pt` strokes in Figure 1 to `0.5pt` and `scriptsize` diagram labels in Figures 1–2 to `\footnotesize`; upgraded `R3` solution into full step-by-step derivations.
  - SymPy verification: Verified `A=[[2,1],[1,2]]` eigenpairs, `A_1, A_2, A_3` in `HW6 P5`, stationary distribution `(2/5,1/5,2/5)` and PageRank `(14/39,10/39,15/39)` (Fig. 2 / `E1`), `(15/39,14/39,10/39)` (text example), and `HW6 P7` stationary vector `(1/3,1/3,1/3)` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figures 1–2.

## 2026-12-08 visual-pass repair

`verify_all` was already 0 findings. Between the fundamental-theorem figure and the PageRank figure there was a stretch of more than five pages with no `tikzpicture`, so one figure was added after the rotation example: $e_1$, $Re_1=e_2$, and $R^2e_1=-e_1$ are dependent, with two lines on why $p(T)$ turns that count into an eigenvalue. Split the Prop.~53 idea box, the Bolzano--Weierstrass and minimum steps, the transition-matrix paragraph, and the stationary-distribution example. Rebuilt; `python -B scripts/verify_all.py` on this handout returned 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Label $q(it)=1-t^2$ set in scriptsize inside the disk, clear of the imaginary axis and the circle.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; "stationary regime" replaced by "in the long run" in the solutions.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- `Trace and determinant' shortcut renamed `Sum and product of the eigenvalues' (trace is defined in Week 9); `counted with multiplicity' replaced by `a repeated root counted twice'.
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

- Added a caution after the four equivalent conditions for an eigenvalue: only (a)$\iff$(b) survives in infinite dimensions (backward shift is surjective with eigenvalue $0$; forward shift is injective-only, not surjective, without eigenvalue $0$).
- Rewrote the K2 idea in plain steps (minimizing sequence, quartering squares, continuity); removed the stray "(a)" tag from the single-panel rotation figure.
- R2 now defines the annihilator $U^0$ and dual map $T'$ (with links to Def.~28--29) inside the problem statement.
- PageRank: new example `ex-undamped-failures` showing both failures of the undamped model by mechanism (eigenvalue $-1$ of the two-page cycle makes $P^ke_1$ oscillate; two disjoint cycles give a 2-dimensional $E(1,P)$); the Damping paragraph now names those two causes. New example "Damping the two-page cycle" computes $G=\begin{psmallmatrix}1/4&3/4\\3/4&1/4\end{psmallmatrix}$, its eigenvalue $-\tfrac12=\alpha\cdot(-1)$, $G^ke_1\to(\tfrac12,\tfrac12)$, and the four-page PageRank $\tfrac14\one$; new pgfplots figure of the first entry of $P^ke_1$ vs.\ $G^ke_1$ for $k=0..8$.
- Shortcuts: added $2\times2$ eigenvalues $m\pm\sqrt{m^2-q}$ (worked on $\begin{psmallmatrix}4&-2\\1&1\end{psmallmatrix}$) and eigenvalues of $T^{-1}$ and $p(T)$.
- Verified with sympy: $G$ and its eigenvectors, $P^ke_1$ and $G^ke_1$ for $k\le8$ (values plotted), $(I-\tfrac12P)r=\tfrac12v$ gives $(\tfrac12,\tfrac12)$, four-page $E(1,P)$ basis and PageRank $\tfrac14\one$, eigenvalues $3,2$ of $\begin{psmallmatrix}4&-2\\1&1\end{psmallmatrix}$.
- Built with `python3 -B scripts/ink_figures.py` (5 inked figures); `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Pages 3 and 13--17 inspected at 80 dpi (new example, figure, shortcuts).

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-10-05-eigenvalues-pagerank` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-10-05-eigenvalues-pagerank/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.

## 2026-12-16: PageRank subsection rewritten as a story

Scope: `handout.tex`, `\subsection{Example: PageRank}` up to the Shortcuts box. `solutions.tex` unchanged (it links none of the changed targets).

- Order: the ranking problem of Brin and Page (count links weighted by the importance of the linking page) written on the three-page web $1\to2$, $1\to3$, $2\to3$, $3\to1$ as $x=Px$; general $P$, dangling pages, $\pi=\tfrac15(2,1,2)^{\T}$; iteration $p_{k+1}=Pp_k$ (random surfer), a limit is stationary; three-page web converges because $P^4+\tfrac14I=\tfrac54\pi\one^{\T}$, so $P^4p-\pi=-\tfrac14(p-\pi)$; K3; the two failures; figure; error $p_k-\pi$ and $\|\cdot\|_1$; Prop. 57; damping derived from "differences must shrink by $\alpha$" ($\alpha P$ loses total $1-\alpha$, add $(1-\alpha)v$); PageRank equation; series obtained by unrolling from $r_0=0$; Prop. 58; Google matrix with $\RR^n=\spn(r)\oplus H$ proved in two bullets; damped two-page cycle and its plot; method box; second three-page web.
- The joint Prop. 57/58 theorem is now two theorems (targets `prop-57`, `prop-58` kept; all seven proof steps kept; K3 moved before its first use). Prop. 57 has parts (a)--(c), Prop. 58 parts (a)--(d). Week 7 (`2026-10-12`, Shortcuts) links `prop-57` under the name "Existence and uniqueness of PageRank"; that name now belongs to `prop-58` (link still resolves, lands one theorem early; not edited, other folder).
- No content removed. Added: `\target{ex-stationary}` on the Sec. 2.1 stationary-distribution example, targets `ex-opening-web`, `ex-damped-cycle`, `ex-second-web`, `fig-opening-web`, `fig-iterates`, `fig-damped-cycle`, `fig-second-web`; web-graph figure for the opening web; figure `fig-iterates` ((a) $p_0,\dots,p_8$ on the probability triangle with $\pi$ and the line through $p_0,p_8,\pi,p_4$; (b) two-page cycle on the segment $e_1e_2$). `scripts/terms.py` added "Linear combination" to the prerequisites terms block (only this file was stale).
- Verified with sympy: $E(1,P)=\spn((2,1,2))$; $p_1,\dots,p_8$; $p_4-\pi=-\tfrac14(p_0-\pi)$, $p_8-\pi=\tfrac1{16}(p_0-\pi)$; $P^2$, $P^4$, $P^4+\tfrac14I=\tfrac54\pi\one^{\T}$; triangle coordinates of $p_0..p_8$ and $\pi$ for side $7.2$ (collinearity of $p_0,p_8,\pi,p_4$: slopes $0.866$); eigenvectors of the two-page cycle; four-page $E(1,P)$ and $P(1,1,-1,-1)^{\T}$; $G$, $G(1,-1)^{\T}$, damped solutions $(\tfrac12,\tfrac12)$, $\tfrac14\one$; second web $\pi=\tfrac15(2,2,1)$, $r=\tfrac1{39}(15,14,10)$; E1 answer $\tfrac1{39}(14,10,15)$ unchanged; $0.85^{50}\approx2.96\cdot10^{-4}$.
- Commands: `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-10-05-eigenvalues-pagerank/handout.tex` (7 inked figures); `python -B scripts/check_handout.py <packet>`: 0 findings; `python -B scripts/verify_all.py <packet>`: 0 findings. Fixed during the pass: figure 10pt past the right margin, a one-line paragraph end after a display at a page top, the end-of-proof box alone at a page top, a caption widow.
- Rendered pages 13--20 at 100 DPI and both new figures at 240 DPI: no overflow, no label collisions; iterates $p_5..p_8$ are unlabelled (they lie within 0.5cm of $\pi$).
- Rubric status: author's own cold read against `writing-core.md` and `voice-anchors.md` done (no forward references, every cited result linked by name, no pronoun pointing across sentences in the new prose). The fresh-context Gate 1/Gate 2 critic subagents of `packet-3gate` were NOT run (no subagent tool in this session), so the independent cold-read pass is outstanding.

## 2026-12-16: PageRank subsection, fixes from the independent cold read

Scope: `handout.tex`, `\subsection{Example: PageRank}`. Fourteen findings of a fresh-context critic, all addressed; nothing removed.

- Notation: iterates are $p^{(k)}$, $r^{(k)}$ (defined at first use, entries $p^{(k)}_j$, $r^{(k)}_i$); subscripts are entries only.
- The rate $-\tfrac14$ on the opening web now comes from the eigenvalues: $H=\{\one^{\T}x=0\}$ is $P$-invariant, $\MM(P|_H,(u_1,u_2))=\begin{psmallmatrix}0&-1\\ \frac12&-1\end{psmallmatrix}$, $\lambda=\tfrac{-1\pm i}2$, $|\lambda|=\tfrac1{\sqrt2}$, angle $135^\circ$, $\lambda^4=-\tfrac14$, complex eigenvector $w=(-1,\tfrac{1+i}2,\tfrac{1-i}2)^{\T}$, real errors $e(z)=zw+\bar z\bar w$ with $Pe(z)=e(\lambda z)$; $P^4+\tfrac14I=\tfrac54\pi\one^{\T}$ kept as the check. K3 moved before this use.
- `fig-iterates` redrawn as the error arrows $p^{(k)}-\pi$, $k=0..5$, with the $135^\circ$ turn marked, and the two-page cycle ($180^\circ$, constant length) beside it; placed directly after the computation.
- Opening: graph first, $P$ printed once, first guess without $1/d_j$ shown to force $x=0$, ranking stated as $Px=x$, $x\ne0$, $x_i\ge0$.
- Dangling pages: worked example $\widetilde P$ (sums $1,1,\tfrac12,0$), figure `fig-dangling`, caution that the repair precedes damping (unrepaired solution sums to $\tfrac{11}{16}$).
- $\|\cdot\|_1$ motivated by the Euclidean counterexample $\begin{psmallmatrix}1&1\\0&0\end{psmallmatrix}(1,1)^{\T}=(2,0)^{\T}$. Prop. 57 gains part (d) (a stationary distribution exists, via $P|x|=|x|$), which replaces the earlier unproved remark; both idea boxes rewritten.
- Damping derived from the contraction requirement on a step $S$; series interpretation reduced to the proved statement (weights $(1-\alpha)\alpha^k$ sum to $1-\alpha^K$); bound $\|r^{(50)}-r\|_1\le2\alpha^{50}<6\cdot10^{-4}$ stated.
- New proposition `name-google-matrix`: $G$ stochastic, $Gr=r$, $G=\alpha P$ on $H$, $\CC^n=\spn(r)\oplus H$ with $\dim H=n-1$ from the Fundamental Theorem of Linear Maps, $E(1,G)=\spn(r)$, eigenvalues $\mu\ne1$ of $G$ are $\alpha\lambda$ with $|\mu|\le\alpha$.
- New example `ex-damped-four-page` (damped ranking of a disconnected web follows $v$: $r_1+r_2=v_1+v_2$); method box gains the iteration for large $n$ and the trap $\dim E(1,P)>1$; second web retitled "Damping changes a tie", $\pi=\tfrac15(2,2,1)^{\T}$ derived, the step $\tfrac{13}{16}r_1=\tfrac{15}{48}$ shown.
- New targets: `fig-dangling`, `name-dangling-repair`, `name-three-page-iteration`, `name-google-matrix`, `ex-damped-four-page`. Every target of the committed file is still present (compared with `git show HEAD:`).
- Verified with sympy or by hand: eigenvalues $1,\tfrac{-1\pm i}2$ of $P$; $P^4$; $z_0=-\tfrac{3+i}{10}$ and the figure coordinates $8.8\cdot(-iz)$; unrepaired $r=(\tfrac16,\tfrac5{24},\tfrac5{16})$, repaired $r=\tfrac1{33}(8,10,15)$; four-page $r=(\tfrac5{12},\tfrac13,\tfrac18,\tfrac18)$.
- Commands: `python -B scripts/ink_figures.py <packet>/handout.tex` (8 inked figures); `python -B scripts/check_handout.py <packet>`: 0 findings (one caption widow fixed); `python -B scripts/verify_all.py <packet>`: 0 findings in this packet; 1 finding in the linked packet `2026-09-07-bases-dimension` (`terms-block-stale`, another folder, not edited). Pages 13--23 inspected at 80 DPI, `fig-iterates` at 200 DPI: no overflow, no label collisions.
- Rubric status: the independent cold read is the critic pass these fixes answer; no second critic round was run after the fixes.

## 2026-12-17: core-idea openings and vocabulary pass

- Rewrote §1.1 opener (breaking $V$ into invariant pieces on which $T$ acts more simply), §1.1 example (`stretched direction` -> `invariant line`), §2.2 opener (dropped 1998 $n^3$ operation-count story; opened on the error recursion $p^{(k+1)}-\pi=P(p^{(k)}-\pi)$ and eigenvalues of $P$), and §2.5 opener (PageRank equation as $Gr=r$ and the invariant complement $\CC^n=\spn(r)\oplus H$ with two-page cycle check).
- Verification: `python -B scripts/ink_figures.py` synced 8 inked figures; `check_handout.py` and `verify_all.py` on this folder: 0 findings; changed pages inspected via `pymupdf`.

## 2026-12-17: Stochastic matrices and PageRank as its own section; whole-file check against "the bar"

Scope: `handout.tex` only. Nothing removed; every target of the committed file is still present (compared with `git show HEAD:`), including `sec-pagerank` and the targets linked from other packets and finals (`def-30`, `def-31`, `fact-K1`, `prop-52`--`prop-58`, `name-*`, `prob-HW6-P3`).

- Structure: `\section{Stochastic matrices and PageRank}` (target `sec-pagerank`) replaces the subsection "Example: PageRank", with subsections The ranking equation; Computing a stationary distribution by iteration; Eigenvalues of a stochastic matrix; Damping and the PageRank equation; The Google matrix. The Shortcuts box moved up to end Section 2.
- Opening: recalls, with links to Week 3 (`sec-markov`, `name-stochastic-preserves-probability`, `ex-33`, `ex-permutation-no-convergence`), probability vectors, stochastic matrices, the step $p\mapsto Pp$ and stationary distributions, then Week 3's three examples ($P$ of Ex. 33, the cyclic permutation $Q$, $I_n$) and the two questions (new target `name-two-questions`): is the stationary distribution unique, does $P^kp\to\pi$.
- Added after the two failures: eigenvalues explain Week 3's examples. Ex. 33: $P(1,0,-1)^{\T}=\tfrac12(1,0,-1)^{\T}$, $P(1,-2,1)^{\T}=0$, $e_1-\pi=\tfrac12(1,0,-1)^{\T}+\tfrac14(1,-2,1)^{\T}$, so $P^ke_1-\pi=2^{-k-1}(1,0,-1)^{\T}$ ($k\ge1$), Week 3's induction formula; $Q(1,\omega^2,\omega)^{\T}=\omega(1,\omega^2,\omega)^{\T}$ with $|\omega|=1$; $E(1,I_n)=\CC^n$. After Prop. 58: for the damped step both questions have the answer yes.
- Bar pass over the whole file: every W/K/Prop./Def./Exercise reference is a link with a descriptive name (W links now "(W2: operators on finite-dimensional spaces)" style with the parentheses outside the link; division algorithm links name the part (a)/(b)/(c), and the existence step of the real factorization now cites part (b), not the bare name; Exercise P1, P3, E1 and Week 1 P2 links carry their content; the $2\times2$ eigenvector citation now links the method box, new target `name-2x2-eigen-method`; "Step 2" after the PageRank method box links the box, new target `name-pagerank-method`; the Figure 1 link reads "the figure of the invariant lines of $A$ below", since figure captions carry no number). No sup, least upper bound, compactness or completeness argument remains: the $k$-th root of $r>0$ and the minimum of $|p|$ on a disk are each one plain sentence saying the step needs real analysis, which is beyond the scope of this course; the $\varepsilon$ ending of K2 is gone. K3 relabeled K2 (target `fact-K3` kept; there is no other K2). $\PP_n(\RR)$ now defined at first use. No `\mathbf` around an expression (`\one` is the only `\mathbf`).
- Verified with sympy: the Ex. 33 eigenvectors, the decomposition of $e_1-\pi$ and $P^ke_1-\pi=2^{-k-1}(1,0,-1)^{\T}$ for $k=1..4$; $Q(x_1,x_2,x_3)^{\T}=(x_3,x_1,x_2)^{\T}$, $Q(1,\omega^2,\omega)^{\T}=\omega(1,\omega^2,\omega)^{\T}$, $\omega^3=1$, $|\omega|=1$; eigenvalues $1,\tfrac{-1\pm i}2$ and $P^4$ of the opening web; second web $r=\tfrac1{39}(15,14,10)$; dangling caution $r=(\tfrac16,\tfrac5{24},\tfrac5{16})$ (sum $\tfrac{11}{16}$) and repaired $\tfrac1{33}(8,10,15)$.
- Commands: `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-10-05-eigenvalues-pagerank/handout.tex` (8 inked figures, 25 pages); `python -B scripts/check_handout.py <packet>`: 0 findings; `python -B scripts/verify_all.py <packet>`: 0 findings. Changed pages (2, 7, 13, 19, 20, 23) inspected at 100 DPI: no overflow, no broken inline math, no colon at a page bottom.
- Not changed: the generated terms block still writes the transpose as $A^t$ while the body writes $A^{\T}$; the block comes from `scripts/terms_data/math110.py` (editing it in the handout makes `verify_all` report `terms-block-stale`), so the fix belongs in that data file.
- Rubric status: author's cold read of the new opening, the new Week 3 paragraph and every changed link; no fresh-context critic was run on this pass.

## Recheck of the section openings, 2026-12-17

- Start PageRank iteration from its error and derive the invariant complement for the Google matrix.
- Compared the current sources with the week 6 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
