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
