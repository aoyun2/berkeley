# Packet Audit: MATH 110 Week 1 — Proofs, sets, fields, vector spaces, subspaces (`2026-08-31-sets-fields-subspaces`)

- **Scope:** Week 1 (Notes Ch. 1–2, LADR 1A–1C, HW1; `handout.tex`, `handout.pdf`, `solutions.tex`, `solutions.pdf`, `audit.md`).
- **Source Availability Note:** Prof. Hammond's course notes PDF was not present in the repository checkout; all numbered references (`Def. 1–6`, `Prop. 1–7`, `Ex. 1–9`, `LADR 1.1–1.46`, `HW1 P1–P7`, `R1`, `E1–E2`) preserve the verified packet structure and LADR 4e numbering (`1A–1C`).
- **Objectives:**
  1. Write complete direct, contrapositive, contradiction, if-and-only-if, induction, and double-inclusion proofs, and compute images, preimages, and injectivity/surjectivity of maps.
  2. State the field axioms (`Def. 3`), compute in $\CC$ and $\FF_2$, and prove uniqueness of identities/inverses and absence of zero divisors.
  3. Verify the $\FF$-vector space axioms (`Def. 4`) for $\FF^n$, $\FF^S$, and $\CC$ over $\RR$, and prove the zero/sign scalar rules (`Prop. 4`).
  4. Test subspaces (`Def. 5`), intersections and sums (`Prop. 5–6`), and direct sums (`Def. 6`, `Prop. 7`), including the $\RR$ vs. $\CC$ scalar-field trap and pairwise-vs.-joint directness.
- **Coverage Mapping (Objective -> Instruction -> Example -> Practice):**
  - Objective 1: Subsection 1.1 (`def-1`, `def-2`, `prop-1`, `prop-2`, `name-pigeonhole-principle`), parity/set/image examples -> `HW1 P1`, `E1`.
  - Objective 2: Subsection 1.2 (`def-3`, `ex-F2`, `prop-3`, `fact-F2`, `fact-C`), Fig. 1, Bombelli/$\FF_2$ examples -> `HW1 P2`, `HW1 P3`, `HW1 P7`.
  - Objective 3: Subsection 1.3 (`def-4`, `prop-4`, `fact-limits`), $\FF^n$/$\FF^S$/$\CC$-over-$\RR$ examples -> `HW1 P4`.
  - Objective 4: Subsection 1.4 (`def-5`, `def-6`, `prop-5`, `prop-6`, `prop-7`), Figs. 2–3, line/axes/quadrant/recurrence/$\RR^3$ examples -> `HW1 P5`, `HW1 P6`, `R1`, `E1`, `E2`.
- **Prerequisites & Terminology:** High-school algebra and real calculus limits/derivatives/integrals (proved in `F3` at the end). New terms: set operations, image/preimage, injective/surjective/bijective, well-ordering, field, complex conjugate/modulus, vector space, subspace, sum, direct sum.
- **Provenance & Publication:** `HW1 P1`–`P7`, `R1` (Midterm 1 review Ex. 7), `E1` (`LADR 1C.12`), `E2`. Per `handout-standard.md` §5b, MATH 110 homework solutions are included and published alongside the handout.
- **Acceptance Record (2026-12-05):**
  - Pedagogical & visual revision: Replaced 4 formulaic `qbox`/`\revisit` wrappers with direct concrete-before-abstract motivating prose; preserved all definitions, theorems, examples, and labels; switched Fig. 3 `\InkRegion[inkblue]` behind blue vector `v` to neutral `inkslate`, bumped `0.35pt`/`0.45pt` strokes to `0.5pt`, and upgraded `<8pt` diagram text to `\footnotesize`; upgraded `HW1 P4` and `P6` solutions to full step-by-step derivations.
  - SymPy verification: Verified complex arithmetic `((1+i)^3 = -2+2i, (5+i)(4+3i) = 17+19i, 5/(3+4i) = 3/5 - 4i/5, ((1+i)/sqrt(2))^8 = 1, (2+i)^3 = 2+11i, omega^3 = 1)` and $\FF_2$ polynomial expansion `(x+1)^8 mod 2 = x^8+1` in `python -B`.
  - LaTeX & automated QC: Two-pass `pdflatex` exited `0` with `0` overfull hboxes; `python -B scripts/check_handout.py` exited `0` (`0 findings`); 96 DPI and 240 DPI visual inspection passed for all 3 figures.

## 2026-12-08 visual-pass repair

Moved the `$y=x^2$` label in the image/preimage figure off the vertical guide at $x=2$ (the superscript 2 sat on that stroke) and placed it with `\InkLabel` above the parabola. No figure was added. `python -B scripts/verify_all.py` on this handout returned 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Figure labels moved off strokes and box edges (label-on-ink).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Label $u\in U$ moved above the middle of its arrow, off the plane edge and the dotted guide.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics instead of "This week".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.


## Clarity pass for study (2026-12-11)

- Removed the packet-describing sentence after the first Motivation box; replaced it with one sentence on what each proof template supplies.
- Rewrote every Motivation resolution in plain words ("benchmarks", "shared-axioms question" wording replaced): the two opening claims are now named with the template that proves each; the plane-and-line example states what it checks (intersection, then spanning) instead of "both conditions of Prop. 7".
- The resolution of the field Motivation used $\CC$ and Prop. 3 before complex numbers were defined (forward reference). It now proves existence and uniqueness of the solution of $ax=b$ as two bullets and explains the failure in $\ZZ$ and mod 2; the $(3+4i)z=5$ computation stays in the division example, which no longer calls it "the opening equation".
- Replaced the textbook remark "LADR defines a direct sum differently" by the mathematical statement of the second definition.
- Repaired the broken sentence at the end of the direct-sum method box (three edge cases, now a list, with a concrete example of a direct sum that is not all of $V$).
- Removed the subspace-pitfall bullet that duplicated the caution right below it; dropped a preview sentence ("the basic example ... in the next subsection").
- Solutions P4: replaced the undefined $\ZZ/6\ZZ$ "Check:" tag with a sentence about arithmetic modulo 6.
- Built with `python3 -B scripts/ink_figures.py handout.tex` and `pdflatex` twice for solutions (TEXINPUTS=.:templates//:), one build at a time; all exit 0. `python3 -B scripts/check_handout.py handout.tex solutions.tex`: 0 findings. Every changed page rendered at 80 dpi and inspected (no overflow, split lists or stranded headings). No figure geometry changed. New numbers checked with sympy (nullspace and rank of the 2x3 matrix, inverse of the dual-basis matrix) or by hand (three-lines count 1+1-0+1-1=2; 3x+y=5(x)+(y-2x)). Cold read: every Motivation box is resolved by a \qlink sentence naming its concrete example; no forward references remain in the edited passages.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

`solutions.tex` rewritten so each solution takes the form its problem needs (paragraph, display chain, case list, numbered steps or table); `\idea{}` lines removed or merged into the prose; every intermediate value kept; answers unchanged. Numbers recomputed with sympy. Commands: `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-08-31-sets-fields-subspaces` (0 findings in solutions.tex/solutions.pdf), `python -B scripts/check_prose.py semesters/2026-fall/math110/handouts/2026-08-31-sets-fields-subspaces/solutions.tex` (remaining candidates are triad/cadence heuristics on math lists and the one-line problem labels), build with pdflatex twice, pages inspected at 70 dpi.

## Story rewrite of the handout and solutions (2026-12-16)

- `handout.tex` rewritten section by section as a derivation: Proofs (direct, contrapositive and iff, contradiction, induction, counterexamples), Sets and functions, Fields, Vector spaces, Subspaces, Sums and direct sums. The method boxes for proof templates, sets, images, complex division, $\FF_2$ and the vector-space check became numbered steps in the text beside the example that uses them; the two method boxes for the subspace test and for direct sums, and the shortcuts box, remain. Motivation and "idea" boxes were folded into the prose.
- Added, nothing removed: every `\target` id of the committed version is still present. New targets were given to the examples that had none. New results and examples: cancellation with a reason for every line, the false induction on cows, the counterexample example, the membership table, the injectivity/surjectivity test example, division in a field, the derivation of the tables of $\FF_2$, Cardano's method on $x^3=15x+4$, definitions of $\CC$ and of conjugate and modulus as separate boxes, modulus of a product, uniqueness of the zero vector and additive inverses, the example of four subsets of $\RR^2$ (the first quadrant is new), "a subspace is a vector space" with proof, $x_3=5x_4+b$, two planes in $\RR^3$ with two decompositions. New exercises E3, E4, E5 with solutions; hints for P1, E1, E3.
- Figures: 11 (5 before). New: square of dots for the odd-number sum, the two groups of cows, three arrow diagrams for the pigeonhole principle, the eight powers of $(1+i)/\sqrt2$, pointwise addition for lists and for functions, two decompositions along two planes. The figure of subsets of $\RR^2$ has a fourth panel.
- Layout fixes in this pass: in the two-planes figure the planes were widened and the label $u+x$ moved, which cleared two `label-on-ink` findings; the end-of-proof box of Prop. 3 and of Prop. 5, 6 was stranded at the top of the next page and now sits on the last line of the proof (`\qedhere`); the sentence with $(a,b,c)=(a,b,0)+(0,0,c)$ is a display (the line was stretched); the label $U$ in the plane-and-line figure is black instead of slate.
- Verification: sympy checks of the product of three complex numbers (real part and coefficient of $i$), $(2\pm i)^3=2\pm11i$, roots of $t^2-4t+125$, $(a+b)^3=a^3+b^3+3ab(a+b)$, $i^{103}=-i$, $(1+i)^3$, $(5+i)(4+3i)$, $5/(3+4i)$, $(3+4i)^2$, $((1+i)/\sqrt2)^2=i$ and eighth power $1$, $(x+1)^4$ and $(x+1)^8$ modulo 2, binomial coefficients of $(x+1)^8$, $\omega^3=1$, and the decomposition $(a,b,c)=(a-\tfrac c3,b-\tfrac{2c}3,0)+\tfrac c3(1,2,3)$: all pass.
- Commands: `python -B scripts/ink_figures.py semesters/2026-fall/math110/handouts/2026-08-31-sets-fields-subspaces/handout.tex` (11 inked figures synced, 29 pages); `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-08-31-sets-fields-subspaces`: 0 findings. `python -B scripts/verify_all.py` on this folder reports no finding in this packet; it lists `terms-block-stale` for three other packets (math54 2026-09-07, math54 2026-09-14, math110 2026-09-21), which were not edited here.
- Visual review: all pages at 100 DPI after the last reflow; the two-planes figure and the plane-and-line figure at 240 DPI. No overflow, no stranded heading or end-of-proof box, no label on a stroke.
- Rubric: no forward references found in the cold read (the one later-week link, Prop. 25, is stated as a later result); every cited result is linked by name or number. `solutions.pdf` was built by the earlier writer from the current `solutions.tex` and was not rebuilt in this pass.

## Critic fix round (2026-12-17)

Fixed every item of the Blunt Student findings on the story rewrite; the baseline for "nothing lost" is commit 64d0274.
- Part A, restored: the pointer from the vector-space check to the subspace test (a sentence after the three steps, linked to Section 5, and the sentence after "A subspace is a vector space"); "$z=0$ has no inverse" in the complex caution; "only the four axioms about addition" in the uniqueness proof for vector spaces; "$-z$ is opposite $z$ through $0$" in the conjugate figure caption. Every `\target` id of 64d0274 is present in `handout.tex` and `solutions.tex` (checked with `comm`).
- Part B: §2 opens on the two claims about $x^2=1$, $\ZZ$ is defined in §1.1 before use, and the direct-proof steps come after the worked example; the subspace section opens on the two checks, with the three ways membership can fail as a list; every axiom is cited by name (no "(iv), (vii)"), with a link to Def. 3 or Def. 4; the contradiction paragraph states the real point (a reduced fraction cannot have both parts even); the three-lines example writes $(1,1)=(1,0)+(0,1)$ and keeps one subspace per sentence; the $\FF_2$ paragraph lost its preview narration; polynomials over $\FF_2$ are defined before $(x+1)^2$, and the identity $(a+b)^2=a^2+b^2$ is proved instead of citing Exercise P7; the powers block is a list of four methods, each with an example; Cardano's method is worked on $x^3=15x+4$ before the general formula, with the sum/product-to-quadratic step shown; Prop. 3 uses one coordinate convention ($z=a+bi$, $w=c+di$) and says why $2bi=0$ forces $b=0$; "set of numbers" in the field opener is now "a set with an addition and a multiplication"; the nicknames F1, F2, F3, "P4", "Ex. 2" were removed from titles and citations; the $\varepsilon$-$\delta$ argument was replaced by the limit rule from calculus, with one sentence that its proof needs real analysis; the direct-sum paragraphs were split, the vector $x$ renamed $s$ (no clash with the coordinate $x$), and the converse moved after the figure; the forward reference to Prop. 25 moved from §2 to the end of §4 (after vector spaces are defined), with "linear map" and "dimension" described instead of used; Venn diagrams for the set operations and the distributive law and an arrow diagram for injective/surjective were added; the last two shortcuts now carry new tricks (counterexample from a table row, $1/z=\bar z$ when $|z|=1$, modulus test for $z^n=c$); the cancellation example ends with when the seven-line form is required.
- Part C: solution P1 opens with the first move and states the answer at the end; solution E4 explains how the counterexample is found.
- Commands: `python -B scripts/ink_figures.py .../handout.tex` (14 inked figures, 32 pages); solutions with `pdflatex` twice (scratch output directory); `python -B scripts/check_handout.py semesters/2026-fall/math110/handouts/2026-08-31-sets-fields-subspaces`: 0 findings (a split proof list on p. 11 and a one-line proof opening after a display on p. 25 were fixed first); `python -B scripts/verify_all.py` on this folder: no finding in this packet (it reports `terms-block-stale` for math110 2026-10-05, not edited here). No `\mathbf` in either file.
- Visual review: all 32 handout pages at 100 DPI and solutions page 1 at 70 DPI; no overflow, split list, stranded heading or end-of-proof box. No figure changed in this round.
- Rubric: cold read of the changed passages; no forward use of an undefined term, every cited result linked by name or number.

- Core-idea openings (2026-12-17): §2 now opens on the pigeonhole equivalence for finite sets of equal size and its later role (dimension in place of the number of elements), with the $x^2=1$ two-claims sentence moved to the double-inclusion paragraph; §3.3 opens on $\CC$ appearing inside a real calculation (Cardano, Bombelli) and adds the forward reason (Fundamental Theorem of Algebra, eigenvalues over $\CC$ but not always over $\RR$); rebuilt with `ink_figures.py` (14 figures), `check_handout.py`: 0 findings (a dense-prose-wall finding on p. 14 fixed by splitting the paragraph), pages 6, 7, 14, 15 checked at 100 DPI.
- Core-idea follow-up (2026-12-17): removed cross-sentence `this fact`/`the fact` pointers in §2 and §3.3 and added the disjoint-sets counterpart sentence in §6.2 opener; rebuilt with `ink_figures.py` (14 figures synced); `check_handout.py` and `verify_all.py` on this folder: 0 findings; pages 6, 14, 15, 27 inspected at 100 DPI.

## Recheck of the section openings, 2026-12-17

- Connect the finite-set argument to dimension and show why complex scalars matter.
- Compared the current sources with the week 1 audit and reviewed the revised handout and solution pages. The private course files were unavailable for a separate source check.
- Rebuilt both PDFs with ink_figures.py. Both check_handout.py and verify_all.py reported 0 findings for the folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 4 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
