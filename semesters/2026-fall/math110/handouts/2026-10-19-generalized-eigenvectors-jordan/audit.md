# Packet Audit: MATH 110 Week 8 — Generalized eigenvectors and Jordan form (`2026-10-19-generalized-eigenvectors-jordan`)

- **Scope:** Week 8 (Notes Ch. 14–15, LADR 4e 8A–8C, HW8; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Objectives:**
  1. Define generalized eigenvectors, generalized eigenspaces $G(\lambda,T)$, and nilpotent operators (`Def. 37`, `Def. 39`), and prove stabilization of the null-space chain $\nul T^n=\nul T^{n+1}$ (`Props. 69–70`, `LADR 8.4–8.5`).
  2. Prove linear independence of generalized eigenvectors for distinct eigenvalues (`Prop. 72`) and the Generalized Eigenspace Decomposition $V=\bigoplus_i G(\lambda_i,T)$ over $\CC$ (`Prop. 73`).
  3. Distinguish algebraic and geometric multiplicities (`Def. 38`), prove Cayley--Hamilton over $\CC$ (`Prop. 74`), determine the exponents of $m_T$, and read $\dim G(\lambda,T)$ from an upper-triangular diagonal (`LADR 8.31`).
  4. Construct Jordan chain bases for nilpotent operators (`Prop. 75`), assemble the Jordan normal form over $\CC$ (`Prop. 76`), count Jordan blocks from $\dim\nul(T-\lambda I)^k$ differences (`Prop. 77`), compute powers of Jordan blocks, and construct square roots of $I+N$ and invertible complex operators (`LADR 8.39–8.41`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-37`–`prop-73`), Figures 1–2 -> `HW8 P3`, `G2`, `G3`, `G5`.
  - Objective 3: Subsection 2.1 (`def-38`–`name-ladr-8-31-diagonal-of-a-triangular-matrix`), Method box, `Ex. 61` & non-triangular $3\times 3$ example -> `HW8 P2`, `HW8 P6`, `G4`.
  - Objective 4: Subsection 2.2 (`def-39`–`name-ladr-8-41-square-roots`), Method boxes, `Ex. 62`, `Ex. 63`, Figures 3–4 -> `HW8 P1`, `HW8 P3(c)`, `HW8 P4`, `HW8 P5`, `HW8 P7`, `G1`.
- **Prerequisites & Terminology:** Relies on Weeks 2–7 (`(T1)`–`(T11)`): rank--nullity, dimension shortcuts, polynomial division/factorization, Fundamental Theorem of Algebra, upper-triangular matrices, block diagonal matrices, change of basis, and minimal polynomial. New terms: generalized eigenvector, generalized eigenspace, algebraic vs. geometric multiplicity, characteristic polynomial $\chi_T$, nilpotent operator, nilpotency index, chain (top, bottom, length, height), Jordan block $J_k(\lambda)$, Jordan normal form, Jordan basis.
- **Provenance & Publication:** `HW8 P1`–`P7` match Math 110 HW8 and `G1`–`G5` provide final-exam practice on Jordan bases, commuting operators, and multiplicity counting. Per `handout-standard.md` §5b, MATH 110 homework solutions are included; `math110/index.html` links both Handout and Solutions.
- **Acceptance Record (2026-12-05):**
  - Mathematical checks: All example matrices (`Ex. 61`, `B`, `C`, `A_ex`, `G1`), Jordan basis similarity checks $S^{-1}AS=J$, and nullity rank computations verified in Python/SymPy (`python -B`).
  - Pedagogical & lint fixes: Replaced formulaic §2.2 `qbox`/`\revisit` wrapper with direct $3\times 3$ concrete motivation; resolved `vague-reference` (`the dimension test` $\to$ `this dimension test`) and replaced metaphor (`survives`); switched Fig. 2 `inkblue` grain behind blue `$w$` to `inkslate` and upgraded `<8pt` diagram labels to `\footnotesize`; expanded all `solutions.tex` items into full-sentence `\begin{steps}` derivations with sanity checks.
  - LaTeX build & QC: Two-pass `pdflatex` exited `0` (`0` overfull boxes, `0` undefined refs); `python -B scripts/check_handout.py` returned `0 findings`; visual verification at 96 DPI and 240 DPI confirmed crisp rendering.

## 2026-12-08 visual-pass repair

- The Shortcuts frame was unbreakable and left about 320pt empty at the bottom of the page. It now breaks, the "Why" enumeration stays with its lead-in, and the LADR 8.18 proof keeps its steps together.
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

- Fixed a minipage that sat on the same line as the $G(\lambda)$-as-a-range bullet; Needspace before the proof of Prop. 72; solutions: G1 may break between steps 2 and 3.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- The note on the power $n=\dim V$ is ordinary text instead of a caution.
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

- Prerequisites: same terms-block placement bug as Week 7 (block was item (d) of T3). Nested lists of T3, T6, T7, T11 are now labelled `itemize`; block moved to the end of the T-list. T11(c) now defines lcm.
- Fixed wrong item citations: `T11(d)`/`T11(e)` (nonexistent) $\to$ T11(c); splitting-off proof cited T3(c) for the direct-sum criterion $\to$ T3(b).
- The opening two-panel figure used $G(0,N)$ and Prop.~73 before they were defined; moved after the Prop.~73 resolution, caption rewritten. Replaced "keeps entire shift chains together" and the chain/upper-triangular paragraph with literal statements; Prop.~69 idea rewritten without agency verbs; the "Props.~69--70 show" preview now links Prop.~70.
- "Similar" is now defined where the three-matrix example first uses it, with the reason similar matrices have eigenspaces of equal dimension (link to Week 6 P3). The $2\times2$ Cayley--Hamilton item defines $\tr$ and $\det$ and justifies the root comparison.
- Square roots: removed the Jordan--Chevalley name-drop and "modulo $x^n$"; motivated by the series $\sqrt{1+x}$; new example $R=I+\tfrac12N-\tfrac18N^2$ with $R^2=I+N$ for $N=N_3$; added a thmidea; the assembly step of (b) now defines $R$ on the direct sum and checks $R^2=T$.
- Verified with sympy: $B$, $C$ ranks and chains ($C-I$: $e_3\mapsto(0,-1,-2)\mapsto(2,2,2)$), Jordan forms of $B,C$, series $1+x/2-x^2/8+x^3/16$, $R^2=I+N_3$.
- Built with `python3 -B scripts/ink_figures.py handout.tex` (solutions unchanged, PDF kept); `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings (one `chained-colons` in the new Gershgorin example and one `unintroduced-in-example-or-prob` on a shortcut label were fixed and rebuilt). Changed pages inspected at 80 dpi; no overfull lines, collisions or split boxes seen. No `\target` removed.

## Headings and Motivation boxes aligned to the references (2026-12-11)

- Aaron's ruling: a Motivation box is one to three plain sentences on what we want to do and why (no worked numbers, no puzzle). Every existing box was rewritten that way, and each large subsection was split at its natural topics, with a topic-noun heading (3Blue1Brown/LADR names, `standards/reference-style.md` R-H1, R-H2) and its own box. The worked case that used to sit inside a box now follows it in the text; each section links back to its box with `\qlink` where the new idea meets the need. No theorem, proof, example, figure or exercise was removed.
- The "settles/resolves \qlink{...}" closers were rewritten as plain statements of what the result gives. Prose tells removed: em dashes, "Clearly", "simply", "acts as"; bold-label steps in the solutions turned into ordinary sentences (part letters (a), (b) kept).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings; `python -B scripts/terms.py`; `python -B scripts/check_prose.py` (rates line below). Built with `bash /tmp/wt/build.sh` (ink_figures.py for the handout, pdflatex twice for the solutions).
- Not done in this pass: the voice of the exposition and proofs is still far from the 3Blue1Brown rates in dossier 7.7 ("you" about 0 per 1000 against 10–25; questions about 0 against 3–8), and the solutions still open with `\idea` (the method) and not with the answer sentence of R-S3. The independent cold read required by the brief was not run by a separate reader (the rewriting agent could not start one); it was done by the same agent.


## Reference-alignment pass (2026-12-12)

- Rewrote all nine Motivation boxes to the 2026-12-11 ruling (need and real uses; Cayley 1858 / Frobenius 1878 for Cayley-Hamilton and Jordan 1870 for the normal form, checked against Wikipedia "Cayley-Hamilton theorem" and MacTutor "Camille Jordan"); adjusted the `\qlink` phrases to match; added an opening sentence after the decomposition box; "the answer can still be negative" replaced by the literal statement.
- Renamed the six "Edge cases." labels after their cases (R-E4); "nothing else about the series is needed" made literal; G4 question reworded.
- Solutions: answer first for P5, G1, G4; removed the bold "not diagonalizable".

Commands: `python -B scripts/check_prose.py handout.tex solutions.tex` (rates below; remaining candidates are proof-step cadence, triads that list real items, and cautions that correct a misconception students hold, kept per prose-tells item 1); `python -B scripts/check_handout.py <folder>`; term block regenerated for this repo's math110 files only (`terms_core.expected('math110')`), `python -B scripts/terms.py --check`: no math110 findings; built with `bash /tmp/wt/build.sh` (handout via `ink_figures.py`, solutions twice with pdflatex).

Rates. The voice rates stay below dossier 7.7 for Math 110 ("you" 10-25, questions 3-8, contractions 8-20 per 1000): most prose words in this packet are proof steps, method steps and solutions in the house proof format, which 3Blue1Brown (no proofs) does not cover (dossier 7.1: the house standard governs there). The Economy rule of the brief (targeted edits, no retyping) kept the rewrite to the Motivation boxes, openings, labels and answers; raising "you" to 10 per 1000 would mean rewriting most paragraphs.

Rates before -> after: handout 7565 words: we 3.7, you 0.3, q 0.1 -> 7827: we 3.4, you 0.9, q 0.1; solutions we 5.2 -> 5.1.

Build: handout and solutions built, rc=0; pages viewed at 30--40 dpi. check_handout: 5 findings, all present before this pass (split prerequisite list p.1, figure-caption widow p.14, blank space before the methodboxes on p.19 and p.22, solutions p.4); the three overfull lines found by a draft compile (Prop.~73 proof step, Def.~38, the square-root proof) were moved into displays. Not verified: none of the existing proofs were re-derived in this pass; only changed statements were checked.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). Jordan form of G1 and J^2, J^5 in P3 rechecked with sympy. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.

## 2026-12-17: story rewrite (Sections 2 and 3), exercise-leak fixes

Scope: `handout.tex`, `solutions.tex`. Every `\target` of the committed file is still present (compared target lists before and after); new targets `fig-shear`, `ex-difference-operator`, `name-power-bound`, `name-nilpotent-only-eigenvalue`, `name-one-eigenvalue-shortcut`, `name-g-method`, `name-reading-jordan-form`, `name-counting-method`.

- Structure: the one section is now two, following Notes Ch. 14 and 15: Section 2 "Generalized eigenspaces" (generalized eigenvectors; the decomposition; multiplicity and Cayley--Hamilton) and Section 3 "Jordan normal form" (nilpotent operators; chains; Jordan form; counting blocks; Jordan bases; powers and square roots). Each opens with its main idea in notation.
- Story: Section 2 opens from powers in an eigenbasis (Week 7 Prop. 64) and the shear $A=\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$, whose $A^ke_2=e_2+ke_1$ no eigenbasis can produce (new inked figure `fig-shear`); "is a union a subspace?" leads into Prop. 69; the failed guess $V=\nul N\oplus\range N$ leads into the splitting result; Cayley 1858 for Cayley--Hamilton; Section 3 opens from the similarity problem (Jordan 1870) with the notes' $I_3,B,C$ example, and Section 3.6 returns to the shear.
- No term before its definition: "nilpotent" no longer appears before Def. 39 (the splitting result is now titled $V=\nul T^n\oplus\range T^n$; the Prop. 74 and exponent proofs are phrased without it); "similar" is defined (link to Week 7 F5) and the equal-eigenspace-dimension fact is proved inline instead of citing a Week 6 exercise; $J\oplus J'$ is defined in Def. 40; unused "annihilates" removed from Section 1.
- The chain figure for $I_3,B,C$ moved after the chain computations it draws, with the undefined labels $v_1,w_1,u_1,u_2$ replaced by the actual vectors.
- Exercise leaks removed: the worked Jordan basis of differentiation (P1(c)) and the P1 index bullet are replaced by the difference operator $\Delta$ on $\PP_3(\CC)$ with the binomial basis $b_k$ ($\Delta b_k=b_{k-1}$, single block $J_4(0)$); the $d_k$ figure (was P4(a)'s answer $0,2,4,5$) now draws blocks $3,2,1$ on $\FF^6$ ($0,3,5,6$); the incomplete-data example (was P4(b)'s $2,4,5$) now uses $2,3,4$ (sizes $3,1$ or $4,1$); "Powers of $J_3(1)$" (P3(c)) is now $J_3(2)^{10}$ and the explicit $J_3(\lambda)^m$ matrix is replaced by the entry rule; the commuting-operator shortcut that proved G2 and cited it is now the polynomial-in-$T$ case via T5; the $\lambda I+N$ invertibility bullet (G3(a)) is reduced to the $I-N$ geometric-series identity, used to motivate square roots. Kept on purpose: Prop. 77's proof (a course-notes result that P7 restates), Ex. 63 (notes example whose $\lambda=2$ data match P5's), and the one-eigenvalue shortcut (a one-line corollary of Prop. 73 that G3(b) restates).
- Also: index $=\deg m_N$ now proved (Chain lemma) instead of asserted; "Reading the Jordan form" step 2 uses T8 instead of the nilpotent-inverse fact; second view of Cayley--Hamilton via Week 7 "Triangular matrices and split minimal polynomials"; notes' three $5\times5$ Jordan matrices and the $(A-I)^3$ check of Ex. 61 added; duplicated shortcuts merged; caution about sums of generalized eigenvectors now shows $D=\operatorname{diag}(1,2)$; T8, T9 and T11 link labels name their targets (T9 now links Week 7 F4); bare T6/T11 citations linked; "yields" removed.
- Solutions: P2, P5, P6 cite Reading the Jordan form / Prop. 77.
- Verified with sympy: $B,C$ ($\chi=(x-1)^3$, ranks of $(B-I)^k$, $(C-I)^k$, chains, $S^{-1}BS$, $S^{-1}CS$), Ex. 61 incl. $(A-I)^3$, Ex. 62 factorization, $M$ and the two-eigenvalue example, $J_3(2)^{10}=(1024,5120,11520)$, $J_2(3)^5$, $\Delta b_k=b_{k-1}$, $\Delta^jx^3$, $d_k$ for blocks $3,2,1$ / $3,1$ / $4,1$, shear orbit, $R^2=I+N_3$, $\sqrt{1+x}$ series.
- Commands: `python -B scripts/ink_figures.py <packet>/handout.tex` (8 inked figures, 30 pages); solutions `pdflatex` twice; `python -B scripts/check_handout.py <packet>`: 0 findings; `python -B scripts/verify_all.py <packet>`: 0 findings in this packet, 1 in `2026-10-12-diagonalization-minimal-polynomial` (`terms-block-stale`, that folder is being edited elsewhere; not touched). Terms block unchanged and current (`terms_core.expected`). Pages viewed at 100 DPI; the two changed figures at 240 DPI.
- Rubric: 1 Story PASS; 2 Picture/idea/proof PASS; 3 Language PASS (author's cold read); 4 Complete PASS (every notes example of Ch. 14--15 present); 5 Layout PASS; 6 Automated gate PASS for this packet. The cold read was done by the rewriting agent; an independent critic pass follows.

## 2026-12-17: independent critic round (one round, all items)

Restored (Section A; stated course results, each with its proof):
- $\lambda I+N$ invertible for $\lambda\ne0$ with the explicit inverse (telescoping), and over $\CC$: $0$ only eigenvalue $\iff V=G(0,N)\iff N^n=0$ (nilpotent bullets, targets `name-lambda-plus-n`, `name-nilpotent-equivalence`).
- "Commuting operators preserve generalized eigenspaces" as a proposition with proof (`name-commuting-preserve`); "$G(\lambda,T)$ as a range" moved out of the shortcuts into its own proposition with proof (`name-g-as-range`).
- The explicit $J_3(\lambda)^m$ matrix in the powers method; $J_3(2)^{10}$ kept (not $J_3(1)^{100}$) and now displayed as a matrix.
- $D$ on $\PP_d(\CC)$ has index $d+1$ (one paragraph after the difference-operator example; the $x^k/k!$ basis stays only in the P1 solution).
- Idea of Prop. 70 (only $n+1$ possible dimensions) and of Prop. 76 (assembly from Props. 73 and 75) in lead-in prose.

Section B: every T-item and Prop. citation now has descriptive link text (e.g. "(T11(c): $m_T$ of a direct sum)", "null spaces stop growing by $T^n$ (Prop. 70)"), also in the solutions; "Step 1 of the proof of Cayley--Hamilton" is now a link to the fact itself (`name-power-di`). Section 3 opens with the similarity problem, then the main idea as a statement about the entries of $\MM(N_i)$ (no "lists" before "chain"). Prop. 72 idea without cross-sentence "it". Prop. 73 proof: base case $n=0$, and the eigenvalues missing from $T|_U$ contribute $\{0\}$ by Prop. 71. Index $=\deg m_N$ is a numbered proposition (`name-index-deg`). Prop. 75 proof sums in displays, the "why extend the bottoms" remark is its own step; chain exponent is $d$ throughout (definition, height, Prop. 75). Cayley history after the theorem; the $2\times2$ bullet uses $\mu$ for the eigenvalue, says "complex", and proves $\deg m_A=2$. Triangular-diagonal proposition defines $c_\lambda$ in the statement and uses $\beta_r$ for coefficients. Square roots: motivated by "which operators have a square root" (diagonalizable ones do; $J_2(0)$ does not, proved), reduced to $I+N$ via $J_k(\lambda)=\lambda(I+\lambda^{-1}N_k)$, coefficients solved from $R^2=I+N$; no series or convergence language. Section 2 intro sentence on eigenspaces fixed; "not diagonalizable unless $N=0$" argued through an eigenbasis. Chain-orientation bullet removed from the tops list (the caution says it); heading renamed. Ex. 63 and the P5 solution use full tables with labelled rows ($d_k$, $r_k$, $r_k-r_{k+1}$) and no blank data cells. G1 and P5 solutions open with the key observation and end with the answer; all solutions in `prob`; G1--G5 linked (new targets `prob-G1`, `prob-G3`--`prob-G5`). P4(b) now states that $N$ acts on a $5$-dimensional space (the three dimensions alone do not force the sizes: $J_4(0)\oplus J_2(0)$); its solution cites that. Method box step 1 points to Week 7's $m_A$ methods 1 and 4.

Checks: sympy for the restored inverse ($\lambda=2$, $N=N_3$), $J_3(\lambda)^m$ at $m=10,\lambda=2$, $J_2(0)$ has no square root, $R^2=I+N_3$, $G(1,A)=\range(A-3I)$ for Ex. 61. Built with `ink_figures.py` (31 pages) and solutions `pdflatex` twice; `check_handout.py <packet>`: 0 findings; `verify_all.py <packet>`: 0 findings here (2 `terms-block-stale` in Math 54 packets, not touched); terms block current. All pages of both PDFs viewed at 100 DPI. No target removed.

## 2026-12-17: story rebuilt around completing a basis (Aaron: "what is a shear?"; generalized eigenspaces missed the point)

Scope: `handout.tex` only (`solutions.tex` never used the word and needed no change; its PDF was not rebuilt).

- Core idea, as Axler and the notes motivate it: not every operator is diagonalizable, because the eigenvectors can fail to span $V$; the basis is completed by the vectors that $T-\lambda I$ sends to $0$ after repeated application. Section 2 now opens with that sentence in notation (Prop. 62's dimension count, then $V=\bigoplus\nul(T-\lambda_iI)^n$).
- 2.1 opens on $A(x,y)=(x+y,y)$ on $\FF^2$ (new target `name-opening-map`; $A-I$ is Week 7 Ex. 55 with $n=2$): $A-I$ sends $e_1$ to $0$ but not $e_2$, so $E(1,A)=\spn(e_1)$ is too small; then $(A-I)e_2=e_1\ne0$, $(A-I)^2e_2=0$, so the completing vector $e_2$ is sent to $0$ by two applications. Def. 37 is introduced as "keep every vector that some power of $T-\lambda I$ sends to $0$", with $E(1,A)$ vs $G(1,A)=\FF^2$ displayed after it, and the question "how many applications can a vector need" leads into Props. 69--70 (why the power $\dim V$ suffices). The powers $A^k=\begin{psmallmatrix}1&k\\0&1\end{psmallmatrix}$ and the Prop. 64 contrast are kept, stated on the matrix.
- Figure `fig-shear` (target id kept so no link breaks; invisible to the reader) is replaced: the plane with the line $E(1,A)=\nul(A-I)$ (dotted blue), $e_1$ (blue) and $e_2$ (red) from $0$, and two $A-I$ arrows $e_2\to e_1\to0$. The axes were dropped because $e_1,e_2$ lay on them and could not be seen.
- 2.2 opens by presenting $V=\bigoplus G(\lambda_i,T)$ as the replacement for diagonalizability ($E(\lambda_i,T)$ enlarged by the completing vectors, as $e_2$ completes $e_1$); the remark after Prop. 73 names $e_1,e_2$ as eigenvector plus completing vector.
- Section 3 opens with Jordan form as the best basis inside each $G(\lambda_i,T)$: lists $u,N_iu,N_i^2u,\dots$ built exactly like $e_2\mapsto e_1\mapsto0$, with $\MM(A-I)=\begin{psmallmatrix}0&1\\0&0\end{psmallmatrix}$ as the case; the similarity problem (Jordan 1870) follows. The similarity definition and the equal-eigenspace argument now use $M$ (not $A$) so the letter $A$ keeps one meaning; that equation is displayed (it overflowed the box). 3.2 and 3.6 refer to $A(x,y)=(x+y,y)$; 3.6 notes that its matrix is $J_2(1)$.
- Every "shear" (8 places: prose, figure panel label, two captions) is gone; `pdftotext` of handout.pdf and solutions.pdf: 0 matches. No result, proof, example, exercise or `\target` removed (target lists compared: none missing, one added). Ex. 61 became `longexample` (breakable) to remove a 268pt gap the new pagination created.
- Verified with sympy: $A(x,y)=(x+y,y)$, $(A-I)(x,y)=(y,0)$, $(A-I)^2=0$, $\nul(A-I)=\spn(e_1)$, $(A-I)e_2=e_1$, $A^j=\begin{psmallmatrix}1&j\\0&1\end{psmallmatrix}$ for $j\le7$.
- Commands (from the repo root): `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-10-19-generalized-eigenvectors-jordan/handout.tex` (8 inked figures, 32 pages); `python -B scripts/check_handout.py <packet>`: 0 findings (an intermediate build had a 3.1pt right-margin overflow on p. 5 and the p. 12 gap, both fixed); `python -B scripts/verify_all.py <packet>`: 0 findings. Changed pages (4--9, 12, 15, 18, 29) viewed at 100 DPI, the new figure at 240 DPI.
- Rubric: Story PASS (the course's own reason, no outside vocabulary); Picture/idea/proof PASS; Language PASS (cold read by the rewriting agent, not an independent critic); Complete PASS; Layout PASS; Automated gate PASS.

## 2026-12-22: rewritten in the manner of Leinster's *Galois Theory* notes (reference handout)

- Method and voice follow the new `standards/writing-core.md`. All exposition and all proofs were rewritten as prose; `thmidea` paragraphs and numbered proof steps are gone, and numbered steps remain only in method boxes. The prerequisites are now the last section, *Facts from earlier weeks* (T1--T12 unchanged). Citations are links on the words of the sentence or on "Proposition N".
- New: eight quick exercises, with answers at the end of `solutions.tex`. New subsection 1.5 collects the computations. Prop. 75 now uses "chains with independent bottoms are independent" instead of proving independence again.
- Kept: every result, example, method box, shortcut, caution, figure and exercise. Target comparison with the previous version: only `fig-shear` changed (renamed `fig-opening-map`; nothing linked to it). Counts before and after: figures 8/8, examples 17/17, method boxes 6/6, exercises 12/12.
- Checked with sympy: powers of $A-I$ in Ex. 61 and the eigenvector for $3$; $(B-I)^2=0$, $(C-I)^3=0$ and the chain of $C$; $S^{-1}AS$ in Ex. 62, $S^{-1}MS$, the two-eigenvalue example, $J_3(0)^2$, $\Delta^jx^3$, and the second column of $N$ (quick exercise 7).
- `ink_figures.py` (8 figures, 31 pages), solutions built, `check_handout.py`: 0 findings. Every page of the handout and the new solutions pages were viewed.
- Rubric: Teaching, Picture, Voice, Complete, Layout, Automated gate: PASS (read by the author of the rewrite; no independent reader yet).

## 2026-12-22: the opening now derives repeated application (Aaron: "it doesn't explain why repeated applications are the natural thing and why they fill V")

- New Section 1.1, *Almost an eigenvector*. Start from an upper-triangular basis, $Tv_j=\lambda_jv_j+{}$(earlier vectors), and try to remove the extra term. For different eigenvalues it can be removed; for equal eigenvalues it can't, and a second application of $T-\lambda I$ sends it to $0$. A three-vector example shows both at once, and doing this along the whole basis shows why the vectors fill $V$. New figure `fig-extra-term`, new quick exercise 1 with its answer (nine quick exercises now).
- Prop. 73 is now proved by that same argument. The earlier proof, with $V=\operatorname{null}T^n\oplus\operatorname{range}T^n$, is kept as a second proof.
- Checked with sympy: $Tu=u+5e_1$ and $(T-I)^2u=0$ for the three-vector example; $T(e_2+2e_1)=3(e_2+2e_1)$. 33 pages, 9 figures, every page viewed; `check_handout.py`: 0 findings.

## 2026-12-22: prerequisites back to Section 1; meta commentary removed (Aaron)

- *Prerequisites* (T1--T12) is Section 1 again. About forty sentences that talked about the handout (what's coming, what was covered, how to read it, how hard a proof is) were cut or replaced by the mathematics they pointed to. Links that said "as we saw above" now state the fact. No result, example, figure, quick exercise or exercise changed.

## 2026-12-22: Leinster's useful habits only, on top of the standing rules (Aaron)

- The standards from before the Leinster rewrite are restored, with a few of his habits added (see the writing core, rules 2, 3, 4, 6, 8, 13, 14). In this handout: numbered steps are back in the long proofs, the digression box is gone, and phrases that sounded insightful without saying anything were cut ("where we can see everything", "look hard at", "nobody chose it", "no accident", and others). No result, example, figure or exercise changed.

## 2026-12-22: verdicts replaced by reasons (Aaron: "'the best' like this doesn't teach us anything")

- Section 2 opens with what a basis of eigenvectors does, $T^k(\sum c_jv_j)=\sum c_j\lambda_j^kv_j$, in place of "the best basis". Section 3 opens with the matrix we want in place of "is there a best choice?". Other verdicts without a reason were cut. `check_handout.py`: 0 findings.

## 2026-12-22: shorter, and no question-and-answer rhythm (Aaron: "I don't want it to read like AI, ever")

- Connecting prose rewritten throughout: 49 question marks down to 11 (all in quick exercises), about 1,100 words cut. Sections 2 and 2.1 now reach repeated application in one page. The three-vector case is an example box. Section 2.1 is now *Removing the extra term* and Section 2.3 *The power dim V is enough*.
- No result, example, figure, exercise or link target lost (target lists compared). Every page viewed; `check_handout.py`: 0 findings.

## 2026-12-23: Sections 2 and 3 rewritten from scratch (Aaron: "still horrible and saturated with AI slop writing")

- All connecting prose, proofs and examples of Sections 2 and 3, and the nine quick-exercise answers, were written again in the register of the course notes: full connected sentences, "we", no contractions, the reason beside each step. Aaron approved the opening before the rest was written. Lead-in sentences that repeated the boxed result below them are gone, and so is the name "the extra term". Prerequisites, figures, method boxes, shortcuts and exercises are unchanged except for four captions.
- Two proofs are shorter: the Chain lemma (apply one power of $N$, chosen from the first nonzero coefficient) and $m_N=x^k$ (a monic divisor of $x^k$ is a power of $x$). The proposition on commuting operators now comes before the one on $G(\lambda,T)$ as a range, which uses it.
- The caution on Jordan bases now gives a correct top next to the wrong one: for $J_3(0)\oplus J_2(0)$, $N(f_2+e_2)=f_1+e_1$ and $N(f_1+e_2)=e_1$.
- Link targets compared with the previous version: none lost, none new. Every page viewed; `check_handout.py`: 0 findings. No independent reader yet.

## 2026-12-23: no conditional after a colon (Aaron, on the opening sentence)

- "If $T$ is diagonalizable, …: if $Tv_j=\lambda_jv_j$, then …" now states the condition once. The five other sentences of the handout and the one in the solutions with ": if …" were rewritten the same way.

## 2026-12-22: the opening starts from the decomposition, not from powers (Aaron: "surely there are more important things an eigenbasis does")

- Section 2 now opens with $V=E(\lambda_1,T)\oplus\dots\oplus E(\lambda_m,T)$ and $T$ acting on each summand as multiplication by $\lambda_i$, then asks for larger invariant subspaces with direct sum $V$. The upper-triangular calculation shows which vectors those subspaces contain and ends at the definition of $G(\lambda,T)$. The diagonal entries are now $\alpha_j$, so that $\lambda_i$ always means a distinct eigenvalue. The order follows Leinster's slides *In search of the spectrum* (decomposition first); no text was copied.
- The powers $A^k$ in Section 2.1 remain as a computation. Section 3 now says that every $N_i$ is $0$ when $T$ is diagonalizable.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
