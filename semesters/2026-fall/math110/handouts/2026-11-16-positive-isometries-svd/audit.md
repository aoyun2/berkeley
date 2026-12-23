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

## Story rewrite (2026-12-17)

Scope: `handout.tex`, `solutions.tex` and their PDFs. All 57 `\target` ids of the committed handout are still present (diffed against the pre-edit copy); the three duplicate `sec-svd-shortcuts` targets are now one (the SVD shortcuts box), with new ids `sec-positive-shortcuts` and `sec-isometry-shortcuts` for the other two boxes. New ids: section anchors, `ex-stretch`, `ex-signs`, `ex-sqrt-MtM`, `ex-pca`, `ex-householder`, `ex-polar-noninvertible`, `name-det-product-2x2`, `name-positive-algebra`, `name-positive-quadratic`, `name-positive-singular-values`, `name-rect-svd`, `def-spectral-norm`, `eq-star`, `ex-svd-M`, `ex-svd-zero`, `ex-svd-3x2`, `ex-rank-one-M`.

- Structure: one section per main idea, each opening with its statement in notation: Positive operators (six descriptions; deciding positivity; the positive square root; inner products on F^n; covariance matrices), Isometries (reflections; QR and Cholesky), Polar decomposition (real 2x2 formula), The singular value decomposition (singular values; the decomposition; largest stretch and the spectral norm; best low-rank approximation; pseudoinverse and least squares). `thmidea` boxes became prose before each result.
- Story: one running matrix $M=\begin{psmallmatrix}-1&-3\\3&1\end{psmallmatrix}$ (no real eigenvalue, not normal) carries the week: $\|Mv\|^2=\ip{M^{\mathsf T}Mv}{v}=16c_1^2+4c_2^2$ motivates positive operators ($|z|^2=\overline zz$) and their square roots; $\sqrt{M^{\mathsf T}M}=\begin{psmallmatrix}3&1\\1&3\end{psmallmatrix}$; $M=SP$ with $S$ the quarter turn; SVD with $f_j=Se_j$; $\|M\|_2=4$; closest rank-1 matrix $\begin{psmallmatrix}-2&-2\\2&2\end{psmallmatrix}$ with error $2$. Isometries motivated by $\|Sv\|^2-\|v\|^2=\ip{(S^*S-I)v}{v}$; polar decomposition by the guess $S=TP^{-1}$ and its failure for $\begin{psmallmatrix}0&1\\0&0\end{psmallmatrix}$, fixed by $(\ast)$; SVD by the shear (one eigen-direction) and $\ip{Te_i}{Te_j}=\lambda_i\delta_{ij}$. The 2x2 square-root formula is now derived from Cayley--Hamilton for $\sqrt A$; Prop. 108 is motivated by the weighted inner products of Weeks 10--11; low-rank approximation by storage $k(m+n+1)$ against $mn$; the pseudoinverse links Week 10's definition and least-squares theorem.
- Scope: the spectral norm is defined as $s_1$ (as in the notes) and Prop. 114(a) proves it is the largest stretch, so no max/sup existence argument is assumed. Prop. 114 and the norm proof now cover $T\in\LL(V,W)$ (needed by O4); the parallelogram counterexample is computed directly instead of citing Prop. 116 outside its hypotheses.
- Corrections: the Prop. 108 remark said $w^*Hv$ is conjugate-linear in the first slot (it is linear in $v$); now "comparing the two formulas gives $H=G^{\mathsf T}$". The quadratic proposition now cites Week 11's invertibility result. Prop. 105 step 2 cites T7 in its iff form (T7 now states both directions, linking `name-onb-forces`). Forward references removed (a shortcut used $\sqrt T$ before its subsection; the square-root paragraph cited Ex. 76 "below"; the positivity shortcuts linked covariance matrices "below").
- Answer leakage removed: the singular values of $T^{-1}$ (= P6, not in the notes) were proved in Prop. 114(d); now only in the P6 solution, and 114(d) keeps the unit-sphere image. The old positivity example $\begin{psmallmatrix}2&-1\\-1&2\end{psmallmatrix}$ and its square root were P1/P2 with one sign changed; replaced by $A_1=\begin{psmallmatrix}3&-1\\-1&3\end{psmallmatrix}$, $A_2=\begin{psmallmatrix}1&3\\3&1\end{psmallmatrix}$ (sharing the eigenvectors $u,w$), and the formula is shown on $M^{\mathsf T}M$. The polar example used $P=\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$ (= P1's $A$); replaced by $M$. The $3\times2$ SVD example had $A^{\mathsf T}A=\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$, O2's $AA^{\mathsf T}$; replaced by $\begin{psmallmatrix}1&1\\1&1\\1&-1\end{psmallmatrix}$ ($s=2,\sqrt2$). Prop. 110 still proves P3's statement and Prop. 114(a) P7's, because both are the notes' own propositions and proofs (same rule as Weeks 7 and 11).
- Hints: kept for O1 and O4 only; the routine ones (P1--P7, O2, O3) removed per the hints-only-for-hard-problems rule.
- Links: every T-item citation carries a descriptive name; T-items cite named results (linear map lemma, Rank--Nullity, Prop. 96/97, the complex spectral theorem). The Week 11 terms block was regenerated with `terms_core.expected('math110')` for this file only.
- Figures: new positivity figure (eigen-directions of $A_1$, $A_2$, $A_2w=-2w$ in red), new PCA figure (the four points projected onto $u_1$ and onto $u_2$), polar figure redrawn for $M$ (ellipse $4\times2$, then the quarter turn), new SVD figure for the shear (perpendicular $e_1,e_2$ to the perpendicular semi-axes $s_1f_1,s_2f_2$; eigenvector $(0,1)$ fixed and off-axis; ellipse $1.618\times0.618$ at $58.28^\circ$). Householder, rectangular-SVD and Eckart--Young figures kept with rewritten labels and captions.
- Solutions rewritten as walkthroughs (what to notice first, numbered steps where needed, the answer at the end of each problem); P6 holds the full proof; O1 cites the algebra of positive operators; O3 checks $f_j=Se_j$.
- Verified (sympy, scratch `verify.py`): $M^{\mathsf T}M$ eigen-data, $\sqrt{M^{\mathsf T}M}$ by the formula and by squaring, $S=MP^{-1}$, $Mu$, $Mw$, $F\Sigma E^{\mathsf T}=M$, $M-M_1$ singular values $(2,0)$, $MM^{\mathsf T}$ eigenvector sign; $A_1,A_2$ eigen-data; $3\times2$ example; shear vectors, $S=FE^{\mathsf T}=\frac1{\sqrt5}\begin{psmallmatrix}2&-1\\1&2\end{psmallmatrix}$ and figure coordinates; the $2\times2$ determinant product identity (symbolic); the real $2\times2$ polar formula on random integer matrices of both determinant signs, and its off-diagonal/trace algebra by hand; PCA covariance and projections; Ex. 76; the non-invertible polar example; solutions P2 (square back), O2 ($F\Sigma E^{\mathsf T}=A$, $e_3\perp e_1,e_2$), O3 ($SP=A$, $P^2=A^{\mathsf T}A$, $f_j=Se_j$).
- Commands: `python -B scripts/ink_figures.py <packet>/handout.tex` (7 inked figures, exit 0); solutions `pdflatex` twice (0 overfull); `python -B scripts/check_handout.py <packet>`: 0 findings; `python -B scripts/verify_all.py <packet>`: 0 findings; `python -B scripts/terms.py --check`: 0 findings. All 29 handout pages and 4 solution pages viewed at 80--100 DPI; changed figures at 240 DPI. Fixed during the visual pass: six right-margin overflows (moved to displays), tall inline fractions, figure labels on axes and the dotted circle, a step list split across pages, a list split after a method box, and a display ending a page before a one-line step.
- Rubric (author cold read; an independent critic reviews afterwards): 1 Story PASS (no historical claims made); 2 Picture/idea/proof PASS; 3 Language PASS on the rewritten passages; 4 Complete PASS (Defs. 52--54, Props. 105--116, Ex. 75--78 and the notes' covariance and low-rank remarks present; every earlier result kept; exercise-only results live in solutions); 5 Layout PASS by the checker, though pages 10, 11, 15 and 20 end with a quarter to a third of a page empty where a theorem box or section would not fit; 6 Automated PASS.

## Critic round (2026-12-17)

Fixes for every finding in the independent critic report (`critic_m110-w12.md`), under the coordinator's decisions.

- Openings: §2 starts from how $M$ changes lengths ($M$ has no real eigenvalue; $\|Mv\|^2=\ip{M^{\mathsf T}Mv}{v}$) and reaches Def. 52 through the stretching example, with the definition stated once. §3 starts from what is left of $M$ after the stretch: $S=MP^{-1}$ is the quarter turn (new `ex-quarter-turn`), then Def. 53 and Prop. 109; no result is stated before its proof. §5 starts from the shear (one eigenvector line) and $M$ (none), then the computation $\ip{Te_i}{Te_j}=\lambda_i\delta_{ij}$; $r$ is defined in the positive-singular-values proposition before it is used in the theorem. The complex-number analogy now appears once, in §4.
- Scope: the course notes cover Prop. 108 and covariance/PCA this week, so both stay. Each now opens with the problem it solves: deciding whether $2x_1y_1+x_1y_2+x_2y_1+x_2y_2$ is an inner product, and finding the direction of largest spread. A worked example was added for Prop. 108 (`ex-inner-product-test`: $G=\begin{psmallmatrix}2&1\\1&1\end{psmallmatrix}$ yes; $H=\begin{psmallmatrix}1&2\\2&3\end{psmallmatrix}$ no, $\ip xx=-1$ at $(2,-1)$). The notes do not cover QR, Cholesky or Householder. QR and Cholesky became a one-sentence pointer that keeps the `sec-qr`, `name-qr` and `name-cholesky` targets; the proposition, its proof and the $2\times2$ Cholesky shortcut were removed. These were in the committed handout before this rewrite, and the formula sheet still lists QR, Cholesky and Householder. The Householder reflection stays as the worked example of the isometry test (the notes list reflections as isometries), with the instance $u=(0,1)$.
- Polar overstatement: the false sentence "for a map between two different spaces there is no polar decomposition" is gone. After Prop. 112 the text now says the course proves the operator case, that the same proof gives an isometry $S\colon V\to W$ when $\dim W\ge\dim V$, and that no isometry $V\to W$ exists when $\dim W<\dim V$.
- Restored: $\|T^{-1}\|_2=1/s_n$ is now Prop. 114(d), proved from (a) and (c) without the full reciprocal list (which is P6). The positivity figure is a graph of $\ip{Av}{v}$ on $v=(\cos\theta,\sin\theta)$: $3-\sin2\theta$ for $A_1$ and $1+3\sin2\theta$ for $A_2$, with the eigenvalue extremes at $u,w$ and the negative region shaded. The text states the acute-angle reading $\ip{Av}{v}=\|Av\|\|v\|\cos\theta$.
- Prop. 113 and the rectangular SVD are now one theorem with one proof, built from the eigenbasis of $T^*T$. It carries the targets `prop-113`, `name-svd`, `name-ladr-7-69` and `name-rect-svd`, and the notes' polar-decomposition route is given in one sentence.
- Figures: the Eckart--Young bar chart is replaced by $M$ in $f_1,f_2$ coordinates. Panel (a) shows the ellipse $\{Mv\}$, the segment $\{M_1v\}$, and the error $2c_2f_2$ in red. Panel (b) shows that the ellipse lies outside the radius-2 circle, so $\|Mx\|\ge2$ on the kernel of any rank-1 map. In the rectangular-SVD figure the $\nul T$ arrow now ends at the point $0\in W$.
- Links and symbols: every Prop./Def./Ex. citation has a descriptive name, for example "the six descriptions of positivity (Prop. 105)" or "the isometry test (Prop. 109)". Renamed symbols: $T_1,T_2$ (algebra of positive operators, triangle inequality), $X$ (product bound), $K_1,K_2$ (parallelogram counterexample), $B$ (rank-$\le k$ map); $T_k$ is used throughout; "the matrix of $T$" replaces $\MM(T)$ near $M$. Removed: "Here is ...", "Two features did the work", "plays the role of", "undoes", the step title "Glue", "produce the same lengths", and the calendar sentence "Last week we proved".
- Other critic items: the proof sketches before Props. 105 and 107 and the §4 lead were cut to one idea each. Prerequisites T5, T6, T7 and T9 were split into bullets. The fifteen cross-sentence pointers flagged were given explicit nouns. The $\diag(0,-1)$ caution was replaced by the real trap: the trace/determinant test applied to the non-symmetric $\begin{psmallmatrix}1&-3\\0&1\end{psmallmatrix}$ (trace 2, det 1, $\ip{A(1,1)}{(1,1)}=-1$). The PCA figure caption gives the projection distances.
- Solutions P2, P6, P7, O3, O4 now open with what a solver notices, use numbered steps, and state the answer at the end; the P2 hedge sentence was removed.
- Verified: $v^{\mathsf T}Hv=-1$ at $(2,-1)$ and $\det H=-1$; $\ip{A_1v}{v}=3-\sin2\theta$ and $\ip{A_2v}{v}=1+3\sin2\theta$, with the negative region $99.74^\circ<\theta<170.26^\circ$; the point $Mx$ at $50^\circ$ is $(2.571,1.532)$, on the ellipse.
- Commands: `python -B scripts/ink_figures.py <packet>/handout.tex` (exit 0); solutions `pdflatex` twice (0 overfull); `check_handout.py`: 0 findings; `verify_all.py <packet>`: 0 findings; `terms.py --check`: 0 findings. All pages viewed at 60 DPI and the changed pages at 100 DPI; the new and changed figures were viewed at 240 DPI. Layout fixes from that pass: a polar proof split across pages and a stranded pseudoinverse proof head (both fixed with `\Needspace`), and a label on the dotted circle.
- Rubric (author pass after the independent critic): 1--6 PASS. Remaining layout note: some pages end with a few blank lines where a theorem box would not fit.
- Restoration (2026-12-17, coordinator request): the QR and Cholesky subsection (`sec-qr`) is back. It contains the full proposition (`name-qr`, `name-cholesky`) with its proof, including the uniqueness proof (the auxiliary matrix is renamed $Y$; the Cholesky matrix is $G$, so that $B$ is no longer used for two objects), and the $2\times2$ Cholesky shortcut. Pre-existing content may not be deleted; the formula sheet lists QR and Cholesky; LADR covers both. The subsection now opens with the problem it solves: least squares through $A^*A=R^*R$ becomes the triangular system $Rx=Q^*b$, and a positive definite $G=X^*X$ gets an upper-triangular $X$. It has two new worked examples. `ex-qr`: $A=\begin{psmallmatrix}1&1\\1&0\\0&1\end{psmallmatrix}$, $b=(1,2,3)$, $R=\begin{psmallmatrix}\sqrt2&1/\sqrt2\\0&\sqrt6/2\end{psmallmatrix}$, $x=(\frac23,\frac53)$, checked against `numpy.linalg.lstsq`. `ex-cholesky`: $\begin{psmallmatrix}4&2\\2&5\end{psmallmatrix}=\begin{psmallmatrix}2&0\\1&2\end{psmallmatrix}\begin{psmallmatrix}2&1\\0&2\end{psmallmatrix}$. Two layout fixes: the Eckart--Young proof gets a `\Needspace`, and its step 2 now ends without a display split across pages. Rebuilt with `ink_figures.py` (exit 0); `check_handout.py`: 0 findings; `verify_all.py <packet>`: 0 findings; `terms.py --check`: 0 findings; pages 15--17 and 25--27 viewed at 100 DPI.
- Vocabulary (2026-12-17): "shear" removed (Axler never uses the word). `sec-svd` now opens with its main idea (every $T\in\LL(V,W)$, even one with no eigenbasis, sends some orthonormal basis to an orthogonal list) before the matrix $A=\begin{psmallmatrix}1&0\\1&1\end{psmallmatrix}$; Ex. 78 (`ex-78`, id unchanged) is titled "The SVD of $A(x,y)=(x,x+y)$", and its figure caption and the normality caution name the matrix. Rebuilt with `ink_figures.py` (exit 0); `check_handout.py`: 0 findings; pages 21, 23, 25 viewed at 100 DPI.

## Opening and proof review · 2026-12-18

[Review of the section openings](../../../../../handoff/audits/core_m110-w12.md). The private course sources were unavailable for this pass.

Derived the square root and polar formulas with their hypotheses. Added an example connecting QR to Cholesky, corrected the unit-vector label in the quadratic-form plot, and explained how to complete the two bases in a rectangular singular value decomposition.

Built both PDFs with `ink_figures.py`. The handout has 32 pages and the solutions have 5 pages. Reviewed the changed pages in both PDFs. All previous targets remain. Both `check_handout.py` and `verify_all.py` reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
