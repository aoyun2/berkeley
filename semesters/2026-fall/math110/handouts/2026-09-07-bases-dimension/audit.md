# Packet Audit: MATH 110 Week 2 — Linear independence, span, bases, dimension (`2026-09-07-bases-dimension`)

- **Scope:** Week 2 (Notes Ch. 3–4, LADR 2A–2C, HW2; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 7–10`, `Prop. 8–17`, `Ex. 10–20`, `LADR 2.2–2.43`, `HW2 P1–P6`, `R1–R3`) preserve the verified packet structure and LADR 4e numbering (`2A–2C`).
- **Objectives:**
  1. Define linear combinations, span, linear independence, and bases (`Def. 7–8`), and prove unique coordinate representation (`LADR 2.28`).
  2. Prove the Linear Dependence Lemma (`Prop. 8`), reduction of spanning lists to bases (`Prop. 9`), the Steinitz exchange bound `len(independent) <= len(spanning)` (`Prop. 10`), and basis extension (`Prop. 11`).
  3. Prove basis length invariance (`Prop. 12`), define $\dim V$ (`Def. 10`), apply right-length basis tests (`Prop. 13`), prove subspace dimension bounds and complements (`Prop. 14`, `LADR 2.33`), and contrast $\dim_\RR\CC^n=2n$ with $\dim_\CC\CC^n=n$.
  4. Prove and apply $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$ (`Prop. 15–16`), the two-out-of-three complement criterion, and $\dim(\bigoplus U_k)=\sum\dim U_k$ (`Prop. 17`).
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1–2: Subsection 2.1 (`def-7`, `def-8`, `name-basis-unique-representation-ladr-2-28`, `prop-8`..`prop-11`, `def-9`, `fact-G1`..`fact-G3`), reduction/extension/$\FF_2$-vs.-$\RR$ examples -> `HW2 P1`, `HW2 P2`, `HW2 P3`.
  - Objective 3: Subsection 2.2 (`prop-12`, `def-10`, `prop-13`, `prop-14`, `name-every-subspace-has-a-complement`), $\CC^2$ over $\RR$/$\CC$, Taylor basis, and subspace-by-conditions examples -> `HW2 P4`, `HW2 P6`, `R2`, `R3`.
  - Objective 4: Subsection 2.2 (`prop-15`, `prop-16`, `name-complement-criterion`, `prop-17`, `ex-19`), Figure 1, plane-intersection and splitting examples -> `HW2 P5`, `R1`.
- **Prerequisites & Terminology:** Relies on Week 1 (`(W1)`–`(W3)`): subspaces, direct sums, and $\lambda v=0\implies\lambda=0$ or $v=0$. New terms: linear combination, span, finite-/infinite-dimensional, linearly independent/dependent, basis, coordinates, dimension, complement.
- **Provenance & Publication:** `HW2 P1`–`P6` (`LADR 2A.11, 2B.5, 2C.12` and standard Math 110 problems), `R1` (Practice Midterm 1 Q1), `R2`–`R3` (Midterm 1 review Ex. 1, 3). Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 2 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract prose preserving all worked numbers (`v_1,v_2,v_3` dependence/span checks, `Ex. 19`); replaced `trivially` in `Prop. 14` proof with explicit reasoning; switched Figure 1 `\InkRegion[inkblue]` under blue plane $U$ to neutral `inkslate`, bumped `0.35pt` strokes to `0.5pt`, and upgraded `scriptsize` origin labels to `\footnotesize`; expanded `HW2 P1` and `HW2 P5` solutions into full steps.
  - SymPy verification: Verified `v_1-2v_2-v_3=0`, `(2,5,1)=2v_1+v_2`, `Ex. 19` intersection `(-1,0,1)` of `U` and `W`, `(2,3,5)=(2,3,2)+(0,0,3)`, `R1` decomposition `(0,1,1,0)+(2,0,2,0)=(2,1,3,0)`, and `R3` basis `x-1, x^2-2` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for Figure 1.
- **Acceptance Record (2026-12-06):**
  - Added 2-panel hand-inked V4 figure after `Prop. 15–16` contrasting direct sum $U\oplus W$ in $\RR^2$ (unique $v=u+w$) against overlapping planes $U+W$ in $\RR^3$ ($U\cap W\neq\{0\}$, $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$), using `\InkRegion[inkslate]`, `\InkStroke`, `\InkLabel`, `inkdot`, strokes $\ge 0.5\text{pt}$, and `\footnotesize` labels.
  - Rebuilt with two-pass `pdflatex` (`0` overfull boxes), `python -B scripts/check_handout.py` returned `0 findings`, and 96 DPI & 240 DPI visual inspection passed with zero collisions.

## 2026-12-08 visual-pass repair

Linked the bare `Week~1` with `\xweek{math110}{2026-08-31-sets-fields-subspaces}{Week~1}`. Rewrote the Prop.~10 caption so it states the exchange in one sentence (no trailing participle, and the old last line `$m\le n$.` is gone). Put a three-sentence ideabox immediately before the four-step exchange proof. No figure was added. `python -B scripts/verify_all.py` on this handout returned 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Restored the missing node name `(L0)` in the exchange-lemma figure (build had failed); label $W$ moved off the red line.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; the direct-sum equivalences are split over two aligned lines so they no longer overrun the margin.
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

- The first Motivation box (a list that reaches every vector exactly once) is now resolved right after the basis criterion, with the opening vectors $v_1,v_2,v_3$; the old resolution at Prop. 10 (which answered a different question) was rewritten as a plain remark.
- Removed forward references to Prop. 10 and Prop. 13 from the independence, span and extension method boxes; their content moved into the end-of-section Shortcuts (right-length shortcut now also covers "check independence instead of spanning" and "stop extending at $d$ vectors"; new "too many vectors" shortcut).
- Labelled the basis $1,x-a,\dots,(x-a)^n$ as Ex. 18 with a target and linked it; removed the source tag "Notes Ex. 18" from the example and the P6 hint.
- Fixed the malformed title "Complement criterion ... (Prop.~17]" to "Prop.~17: Complement criterion and dimension of a direct sum".
- Rewrote the three-lines caution so it names the mistake (inclusion--exclusion for three subspaces predicts 3) and shows the correct two-step count giving 2.
- Defined the axiom of choice where the existence of bases in general is mentioned (Zorn's lemma was undefined); clarified "direct exactly when independent" and the free-coefficient shortcut.
- Built with `python3 -B scripts/ink_figures.py handout.tex` and `pdflatex` twice for solutions (TEXINPUTS=.:templates//:), one build at a time; all exit 0. `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Every changed page rendered at 80 dpi and inspected (no overflow, split lists or stranded headings). No figure geometry changed. New numbers checked with sympy (nullspace and rank of the 2x3 matrix, inverse of the dual-basis matrix) or by hand (three-lines count 1+1-0+1-1=2; 3x+y=5(x)+(y-2x)). Cold read: every Motivation box is resolved by a \qlink sentence naming its concrete example; no forward references remain in the edited passages.

## Paragraph spacing (2026-12-11, lead)

- Removed the packet's own `\setlength{\parskip}{3pt}`, which overrode evan.sty's paragraph spacing; no other Math 110 handout sets it. Rebuilt with `ink_figures.py` and the pages viewed.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-09-07-bases-dimension` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-09-07-bases-dimension/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.

## 2026-12-16: story rewrite (3-gate loop)

**What changed (`handout.tex`).**
- Section 2 is now eight subsections, each opening on its problem and main statement: coordinates (span, independence, bases), polynomial spaces, testing independence and span, reducing a spanning list, the length bound $m\le n$, infinite sets, dimension, dimension of a sum. The `thmidea` boxes are gone; the idea of each proof is in the text before the statement.
- Opening: the plane $P=\{2x-y+z=0\}$ with $v_1,v_2,v_3$ is worked first (many coefficient lists for $(2,5,1)$, none for $(5,1,-3)$, exactly one with $v_1,v_2$), and only then are $\Phi$, span, independence and basis defined. The linear-combination map is now a proposition with a proof (`prop-phi`), and the basis criterion is deduced from it.
- New named results and examples: one-at-a-time test for independence (`prop-one-at-a-time`, the contrapositive of Prop. 8(a), used in the reduction method, Prop. 11 and Prop. 14); concrete exchange in $P$ before Prop. 10; span test worked for $\RR^3$ and $\FF_2^3$; $\sin x,\cos x$; coordinates of $x^2$ in $1,x-1,(x-1)^2$; redundant conditions; lower bound $\dim(U\cap W)\ge\dim U+\dim W-\dim V$.
- Edge cases added as cautions beside the step: "some vector, not every vector" in a dependent list; list versus set ($v,v$); $z^2+z$ over $\FF_2$ (G1 needs an infinite field); degree exactly $m$ is not a subspace; evaluation at points cannot prove dependence ($x,x^3$); reduction depends on the order; a basis of $V$ need not contain a basis of $U$; the right length is $\dim$ of the space in question; $(1,0),(i,0)$ over $\CC$ and $\RR$; each of the three complement conditions alone fails.
- Forward references removed: G1 is proved before the standard basis of $\PP_m$ is used, G3 follows Ex. 18 with its derivation, no `below` links to later results. Every reference is an `\ilink`/`\xlink` whose text names the result. Prerequisites carry targets `W1`--`W3`.
- Complement criterion proof now shows the three implications separately; the proof of Prop. 15 states why $U\cap W$, $U$, $W$ are finite-dimensional.
- Figures: (1) redrawn: two sums ending at $(2,5,1)$ in $P$ and $(5,1,-3)$ off $P$; (2) new: left-to-right reduction of $f_1,\dots,f_5$; (3) the generic exchange boxes replaced by the concrete exchange in $P$; (4) new: two complements of a line in $\RR^2$ with the two splittings of $(2,2)$; (5) two planes with $v_1,u_1,w_1$ kept, moved before Prop. 15; (6) complement-criterion panels kept. The earlier two-panel figure "direct sum in $\RR^2$ / overlapping planes" was dropped: panel (b) repeated figure (5) and panel (a) is the Week 1 direct-sum figure.
- Every earlier `\target` id is kept (checked by script against the previous source); problems P1--P6, R1--R3 and all earlier examples and results are kept.

**`solutions.tex`.** Answer first in every solution, one sentence on why the key step works, link texts name the results; P4(b) notes the case $v=0$; P5 names the case of the complement criterion; P6 compares with the monomial basis. Answers unchanged.

**Verification.**
- sympy/numpy: $v_1-2v_2-v_3=0$; solutions $(2-t,1+2t,t)$ of the system for $(2,5,1)$; no solution for $(5,1,-3)$ and $2x-y+z=6$ there; $e_1=(1,3,1)=f_1+f_2$, $e_2=(1,1,-1)=e_1-2f_2$, $e_3=\tfrac32e_1+\tfrac12e_2$; pivots of the reduction example at positions 1, 3, 5; rank and intersection $(-1,0,1)$ of the planes of Ex. 19 and $\det[v_1\,u_1\,w_1]=-1$; nullspace of the $\FF^4$ example; $(2,2)=(1,0)+(1,2)=(4,0)+(-2,2)$; R1 ($\det=-2$, coefficients $0,1,2,2$); R3 checks; $x-x^3$ at $0,\pm1,2$; figure (1) coordinates recomputed from the projection $v_1\mapsto(1.05,0.25)$, $v_2\mapsto(-0.60,0.45)$.
- `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-09-07-bases-dimension/handout.tex`: 6 inked figures. `pdflatex` twice for `solutions.tex`, no overfull boxes. Build scratch files removed.
- `python -B scripts/check_handout.py <packet>`: 0 findings. `python -B scripts/verify_all.py <packet>`: 0 findings. A script check found no missing earlier target, no dangling `\ilink`, and no `\ilink` to a later result (exercise links excepted).
- Every page of both PDFs viewed at 100 dpi and the four new or redrawn figures at 240 dpi; fixed a label on a stroke, a pale label, three repeated labels and one overlong line.

**Rubric.** 1 Story PASS (no historical claims made). 2 Picture, idea, proof PASS. 3 Language PASS (self cold-read; no fresh-context critic was available in this run, so Gates 1 and 2 were done by the author). 4 Complete PASS. 5 Layout PASS (24 pages; some pages end 15--25\% short where a box or heading moved to the next page). 6 Automated gate PASS for this packet; the semester-wide run was not repeated because other packets were being edited at the same time.


## 2026-12-16: fix round on the Gate 2 (Blunt Student) findings

All 18 findings of the fresh-context critic were addressed in `handout.tex` and `solutions.tex`; nothing was removed except the P6 hint.

- **Field (finding 1).** G1 is stated for $\FF=\RR$ or $\CC$ and its caution (`caution-finite-field`) now shows what fails over $\FF_2$: $x^2=x$ as functions, $\PP_m(\FF_2)=\spn(1,x)$. A scope sentence follows: every statement about $\PP(\FF)$, $\PP_m(\FF)$ and degree is for $\RR$ or $\CC$ (the proofs need only an infinite field). "Infinite-dimensional", $\dim\PP_m(\FF)=m+1$ and the Shortcuts carry the hypothesis; the standard-dimensions list adds $\dim\PP_m(\FF_2)=2$.
- **Definitions before use (2, 4, 9, 15).** $\RR^\infty$, $\FF^\infty$ and $e_j$ are defined where first used, linked to Week 1 `ex-FS`. Section 2.1 opens from the entries of $\FF^n$ as coefficients (no polynomials before Section 2.2) and says what a list is at first use; "list" and "length" have their own bullet in Def. 7, 8. Section 2.2 opens with the definition of a polynomial, then the statement, then why one coefficient list per polynomial is needed. The paragraph before Prop. 15 is the independence argument on the concrete $v_1,u_1,w_1$.
- **Notation (3).** The independent list of Section 2.5 and Prop. 11 is $u_1,\dots,u_m$; $e_j$ is only the standard basis or a unit sequence. The polynomial variable is $x$ throughout. The plane's basis is written out as $(1,2,0),(0,1,1)$ where $v_1,v_2$ would be ambiguous, and Section 2.8 says that $v_1$ is re-used.
- **Exercises answered in the text (5).** P1: the caution no longer contains the counterexample. P2(c): the worked example is now the even powers $\{1,x^2,x^4,\dots\}$ in $\PP(\RR)$; the unit sequences are only defined. P4(b): the two-vector test is stated with a pointer to the exercise for its proof, and $1+x,1-x$ is checked directly. P5: pointer removed from the Shortcuts. P6: hint removed; the worked example at $2$ gained a second subspace ($p''(2)=0$), and the Shortcuts no longer read off $p(a)=c_0$, $p'(a)=c_1$. R2 (which repeated "Every subspace has a complement") now asks for two different complements; new solution.
- **References, labels, claims (6, 7, 8).** Cross-sentence pronouns replaced by the noun. The complement criterion (conditions (i)--(iii)) and Prop. 17 are separate propositions with separate proofs. New proposition `prop-bases-together` proves both directions of "$U\cap W=\{0\}$ iff bases together are independent", which the method box cites. The $U+W$, $U\cap W$ method box starts by reducing the spanning lists to bases.
- **Figures (10, 11, 12).** Figure 1: the foot of the dotted segment is labelled $(3,2,-4)$ and the equation $2x-y+z=6$ sits beside $(5,1,-3)$. `fig-reduce` redrawn as the chain $\{0\}\to\spn(f_1)\to\spn(f_1,f_3)\to\RR^3$ with the discarded vectors as loops. `fig-two-planes`, `fig-complements`, `fig-complement-criterion`: moved labels, $u',w'$ in panel (b), $v$ in place of the undefined $z$, short caption.
- **Redundancy, wall of text, wording (13, 14, 16).** The G1 preview is two sentences. The dependent-list example uses $(1,2,3),(4,5,6),(7,8,9)$; the opening of Section 2.8 uses $U=\spn((1,0,0),(0,1,0))$, $W=\spn((1,1,0),(0,0,1))$, so Ex. 19 is not repeated. The motivation before Prop. 14 is three short paragraphs and matches the proof (longest independent list). Figurative phrases replaced by the literal statement. The Shortcuts box is kept (the packet standard asks for every shortcut).
- **Edge cases (17, 18).** New fact `fact-sublist`; the $v_k=0$ case of "span as a sum of lines" with $(1,0),(0,0)$; solutions P1 notes $V=\{0\}$; P6 cites `fact-sublist` and Week 1 F3; (W2) lists the three conditions with quantifiers.

**Verification.** sympy: nullspace of the matrix with columns $(1,2,3),(4,5,6),(7,8,9)$ is $(1,-2,1)$; projection of $(5,1,-3)$ onto $P$ is $(3,2,-4)$; $p''(2)=2c_2=2a_2+12a_3$; rank $3$ of the four vectors of the new two-planes example and $\det[v_1\,u_1\,w_1]=-1$. Over $\FF_2$: $x^2+x$ vanishes at $0,1$ and $a+bx=0$ at $x=0,1$ gives $a=b=0$ (by hand). R2 solution checked by hand.
Build: `python -B scripts/ink_figures.py <packet>/handout.tex` (6 inked figures, 26 pages); `pdflatex` twice for `solutions.tex` (3 pages, no overfull boxes). `python -B scripts/check_handout.py <packet>`: 0 findings. All pages viewed at 100 dpi; figure 1 and `fig-reduce` at 240 dpi.

**Rubric.** 1 Story PASS. 2 Picture, idea, proof PASS. 3 Language PASS after the critic round (one fresh-context critic; no second critic round was run). 4 Complete PASS. 5 Layout PASS. 6 Automated gate PASS for this packet: `check_handout.py` 0 findings; `verify_all.py <packet>` reports no finding in this packet (its 3 `terms-block-stale` lines are in other packets that were being edited at the same time). The semester-wide run was not repeated.

- Core-idea opening (2026-12-17): §2.7 Dimension now opens on $\dim V$ as the number of independent directions, playing the role of $|A|$ for a finite set, with the basis-length sentence kept and the payoff (Prop. 13, Prop. 14) stated up front; rebuilt with `ink_figures.py` (6 figures), `check_handout.py`: 0 findings, page 15 checked at 100 DPI.
- Core-idea follow-up (2026-12-17): replaced the redundant finite-set model paragraph before Prop. 13 with a back-reference to §2.7's opening and removed bare `This` in Prop. 14 step 2; rebuilt with `ink_figures.py` (6 figures synced); `check_handout.py` and `verify_all.py` on this folder: 0 findings; pages 15–17 inspected at 100 DPI.

## Recheck of the section openings, 2026-12-17

- Distinguish polynomial functions from coefficient lists and verify independence on the domain.
- Compared the current sources with the week 2 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 3 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
