# Packet Audit: CS 61A Week 15 — Software Tracing, Ethics & Conclusion (`2026-11-30-software-tracing-ethics`)

- **Scope:** Week 15 (Lectures 38–40); `handout.tex` (6 pp.), `solutions.tex` (2 pp.), `exercises.html`, `exercises/{README.md,week15.py,tests.py}`, `solutions/week15.py`, `exercises.zip`.
- **Objectives & Curriculum Mapping:**
  - Call-depth tracing decorators, exception-safe `try`/`finally` cleanup, memoization call-vs-miss profiling, and post-order fault localization (`E1 make_tracer`, `E2 count_and_memo`, `E3 find_first_fault`, `P1`–`P3`).
  - Fairness metrics ($\mathrm{PPR}, \mathrm{FPR}, \mathrm{FNR}, \mathrm{PPV}$), base-rate incompatibility theorem, disparate impact ratio, and $k$-anonymity auditing (`E4 k_anonymity_violations`, `E5 fairness_audit` & `disparate_impact_ratio`, `P4`–`P6`).
  - Minimal generalization transfer (`E6 anonymize_records`).
- **Provenance & Publication:** 100% original Python tracing and algorithmic-fairness exercises (zero reused official CS 61A lab/homework/exam items per `standards/handout-standard.md` §5b). Public links on `cs61a/index.html` include Handout, Solutions, Exercises, and ZIP.
- **Acceptance Record (2026-11-30):**
  - **Offline Python suite (`python tests.py`):** Starter `exercises/week15.py` fails cleanly (`FAIL NotImplementedError` across all 6 exercises); `../solutions` passes all 6 checks (`E1`–`E6: ok`).
  - **Fresh-ZIP parity & cleanliness:** `exercises.zip` contains 4 files (`exercises/{README.md,week15.py,tests.py}`, `solutions/week15.py`) with zero `__pycache__`; extracting into a clean temp dir reproduces starter fail (`rc=1`) and solution pass (`rc=0`).
  - **LaTeX, visual & web checks:** Two-pass `pdflatex` exited `0` (`0` overfull hboxes, `0` undefined refs); PyMuPDF cutoff check `0` hits; 240 DPI visual inspection fixed opaque white bar backing behind depth guides and verified all figures; `node --check` exited `0` on `exercises.html` inline JS with no boilerplate runtime header blurb.
  - **Untested locally:** Live browser Pyodide `v0.26.4` CDN / CodeMirror DOM execution (`not tested`).

## December 4 packet verification

Corrected the denominator check for a false-positive rate. With three false positives and zero true negatives, the rate is 3/3. Verified that P5 and its printed key use all actual negatives. The offline Python reference passed all six tasks.

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy fixes:** Added matching `\revisit` paragraphs for both motivating `qbox`es (Subsections 2.1 and 2.2); preserved all facts, proofs, problems (`P1`--`P6`), and solutions.
- **Visual fixes (96 DPI & 240 DPI crispness):**
  - Page 3 (`fib(4)` call trace): replaced heavy `inkblue`/`inkamber` stipple behind monospace text with `fill=white, postaction={ink grain=inkslate}, draw=inkblue!90!black` (first evaluations) and `fill=white, draw=inkamber!90!black` (repeated calls), and increased font size inside bars and axes to `\footnotesize`.
  - Page 4 ($k$-anonymity diagram): replaced heavy `inkblue`/`inkred` row stipple with clean white backing, neutral `inkslate` header strip, colored left status rules + `figred` text for `n=1` rows, fixed the Level~1 heading to `Level 1 (947** meets k=2)`, and increased table/chart fonts to `\footnotesize`.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 6/6, `../solutions` passes 6/6), `node --check` on `exercises.html` (`rc=0`), and `exercises.zip` parity verified.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Reworded P4 so the inline code tuple does not overflow the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.
- Removed the unexplained "(W4)" after the $k$-anonymity definition; capitalized the subsection title "Accountable engineering"; placed the $k$-anonymity caution after the figure it refers to, which also removes the 256pt gap on page 5.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Refinement pass (2026-12-11)

- **Merge conflicts resolved.** Prerequisites take the links to the defining results (`def-higher-order`, `def-tree-recursive`, `def-group-by`) and define decorator and memoization in the item. Exercise page: kept Aaron's removal of the code catalog.
- **Handout.** New proposition "The first wrong exit contains the bug" (`fact-first-wrong-exit`) with a three-step proof (exits of a call's recursive calls precede its own exit), and P3's hint and solution now use it: the first wrong exit is `prod_digits(2)` (returns 0, digit product 2), whose body recursed past the one-digit base case. Motivation boxes for 2.1 and 2.2 rewritten (no three-item checklist, no premature "precision"/"false-positive rate"); proxy variable and feedback loop are now defined. The 2.3 opener no longer says "across every layer of CS 61A". Linked "Coding exercises" list E1–E7 replaces the meta sentence.
- **Solutions.** P2 now says which two items are the defects the problem asks for (the third is a readability change). P3 rewritten as above with a link to the proposition.
- **Exercise page.** One-sentence prompts; E2 no longer states its expected counts. E5 (two functions) split into E5 `fairness_audit` and E6 `disparate_impact_ratio` with a new checker (two and three groups, minimum 0, three `None` cases); old E6 is now E7. Starters equal `exercises/week15.py` (the "Independent transfer" label removed); `tests.py` split the same way; storage prefix `cs61a_w15_v2_`; `exercises.zip` rebuilt.
- **Verification.** Python: memoized `fib(5)` 9 calls / 6 misses, unmemoized calls 1,1,3,5,9,15,25 for n = 0..6, memoized `ways(4)` 7 calls / 5 misses, P5 rates and the identity for Group Y (3/38), figure rates (FPR 0.375 and 0.0625). Playwright: 7/7 solutions pass, starters incomplete 7/7, `return None` answers fail 7/7. Offline and fresh-ZIP `tests.py`: starter fails, solutions pass 7/7. `ink_figures.py` build (8 pages), solutions pdflatex twice, `check_handout.py` 0 findings, pages viewed.

## Exercise descriptions (2026-12-11, lead)

- Aaron asked for the exercises to read like the course's homework, lab and discussion questions instead of the one-sentence "Write a function/query ..." template. Each exercise now has a description in that format: the context and the terms it uses defined first, then the task, an example where the course would give one, the constraints, and a collapsible hint where one helps. Starter code, checkers and solutions are unchanged; download comments (and, for the SQL week, the handout's E1--E9 list) carry the same wording, and `exercises.zip` is rebuilt with the same members.

## Reference-aligned rewrite (2026-12-11)

- Every Motivation box rewritten to Aaron's ruling of 2026-12-11: one to three sentences naming what we want to do and why, with no code, worked numbers or puzzle. The concrete case each old box held now opens the body right after the box, and each `\qlink` points from the place where the new idea meets the need. Headings renamed to topic nouns in Composing Programs' wording (standards/reference-style.md R-H1, R-H2). Bold-label list items turned into sentences or `\vocab` terms (prose-tells 16).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings. `python -B scripts/check_prose.py handout.tex` rates line recorded below; candidates are mostly the linter reading inline code as repeated words, and the questions are in the Exercises section. `python -B scripts/terms.py`: no change. Rebuilt with `bash /tmp/wt/build.sh` (figure-ink handouts through `scripts/ink_figures.py`).
- The independent reader pass required by the brief was not run: this rewrite was done by a worker that could not start another agent. A reader who has not seen the text still needs to check headings, openings, Motivation boxes and paragraph endings.
- Subsections renamed Execution traces, Fairness and anonymity. Rates before 1.3/1.3/0.8, after 1.7/0.0/0.4. Checked: `fib(4)` makes 9 calls; the Group Y identity gives 3/38.

## Brief follow-up pass (2026-12-12)

- Execution traces box shortened. Hint for P2 (routine) deleted; P6 hint kept. Accountable engineering has no box: it lists habits from earlier sections and introduces no new idea. Rates before 2.1/0.0/0.4, 22.1; after 2.2/0.0/0.4, 22.1. Remaining check_handout finding: "sees the change" in the generated Definitions block (scripts/terms_data/cs61a.py).
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. P1(a) trace shown as an indented log instead of an arrow chain; P1(b) as a table of the 7 wrapper entries (calls 7, misses 5, checked with count_and_memo in python3); P2 prose; P4 adds a concrete table that passes per-column checks; P5 rates in a table, identity checked with fractions; P6 adds the other decorator order (11 checks, run in python3). Removed a claim that the fix logs exits at the enter depth (the broken version already did). Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Openings rewritten from the wrong value that is passed on and from the loan model that never saw the group. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
