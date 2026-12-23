# Packet Audit: CS 61A Week 14 — Software Testing (`2026-11-23-software-testing`)

- **Scope:** Week 14 (Lecture 37); `handout.tex` (6 pp.), `solutions.tex` (2 pp.), `exercises.html`, `exercises/{README.md,week14.py,tests.py}`, `solutions/week14.py`, `exercises.zip`.
- **Objectives & Curriculum Mapping:**
  - Specification-driven testing, equivalence partitioning, and boundary testing (`E1 binary_search_left`, `E2 test_clamp_range_suite`, `P1`–`P3`).
  - Regression test-driven bug fixing and fake-clock dependency injection (`E3 SlidingLimiter`, `E4 test_merge_intervals_suite`, `P4`–`P5`).
  - Mutation testing (`E5 evaluate_mutants`, `P6`).
  - Independent transfer (`E6 apply_transactions` + `test_apply_transactions_suite`).
- **Provenance & Publication:** 100% original Python testing tasks and course exercises (zero reused official CS 61A lab/homework/exam items per `standards/handout-standard.md` §5b). Public links on `cs61a/index.html` include Handout, Solutions, Exercises, and ZIP.
- **Acceptance Record (2026-11-30):**
  - **Offline Python suite (`python tests.py`):** Starter `exercises/week14.py` fails cleanly (`FAIL NotImplementedError` across all 6 exercises); `../solutions` passes all 6 checks (`E1`–`E6: ok`).
  - **Fresh-ZIP parity & cleanliness:** `exercises.zip` contains 4 files (`exercises/{README.md,week14.py,tests.py}`, `solutions/week14.py`) with zero `__pycache__`; extracting into a clean temp dir reproduces starter fail (`rc=1`) and solution pass (`rc=0`).
  - **LaTeX, visual & web checks:** Two-pass `pdflatex` exited `0` (`0` overfull hboxes, `0` undefined refs); PyMuPDF cutoff check `0` hits; 240 DPI visual inspection verified clean V3 ink styling (`inkdot`, `ink guide`, `ink grain`); `node --check` exited `0` on `exercises.html` inline JS with no boilerplate runtime header blurb.
  - **Untested locally:** Live browser Pyodide `v0.26.4` CDN / CodeMirror DOM execution (`not tested`).

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy & cross-reference fixes:** Removed redundant `qbox` in Subsection 2.2 (opening directly with equivalence partitioning) and added matching `\revisit` paragraphs to the three retained `qbox` subsections (2.1, 2.3, 2.4); added `\target{W1}`--`\target{W4}` anchors and `\ilink{W4}{W4}` link; preserved all problems (`P1`--`P6`) and solutions.
- **Visual fixes:** Replaced heavy colored `inkblue`/`inkgreen`/`inkamber`/`inkred` body stipple in the equivalence-partition diagram with clean white bodies, neutral `inkslate` header strip, colored top accent rules, and `\footnotesize` monospace labels; switched the regression-cycle highlighted box to `fill=white, postaction={ink grain=inkslate}, draw=inkblue!90!black` with `\footnotesize` box text.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 6/6, `../solutions` passes 6/6), `node --check` on `exercises.html` (`rc=0`), and `exercises.zip` parity verified.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Exercises start on a new page; test-name code no longer overflows the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topic.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Refinement pass (2026-12-11)

- **Merge conflicts resolved.** `handout.tex` W3 links to the higher-order-function definition (`def-higher-order`). `exercises.html`: kept Aaron's removal of the code catalog; other hunks rewritten below.
- **Handout.** Motivation boxes for 2.1, 2.3 and 2.4 rewritten in plain terms (no premature "specification-based", no "lock in"/"blind spots"; SlidingLimiter's contract stated). The boundary checklist is now a method box "How to choose test inputs from a specification". New example: `binary_search_left` with `<=` in place of `<`, showing it agrees on absent targets and fails on `([2,6,9],9)` (3 vs 2) and `([2,4,4,4,9],4)` (4 vs 1). Figure caption no longer tours colors. The meta sentence about the exercises page is replaced by a linked "Coding exercises" list E1–E7.
- **Solutions corrected.** P3: `count_peaks` raises `IndexError` only when the last element exceeds the one before it (`[2, 1]` returns 0 without error), checked in Python. P4: `[1, 2, 2]` does not catch mutant M4 (it returns the correct `[1, 2]`); `[1, 2]` does.
- **Exercise page.** One-sentence prompts; the contract moved into each starter docstring (same text as `exercises/week14.py`). E6 (two functions in one editor) split into E6 `apply_transactions` and E7 `test_apply_transactions_suite`, each with its own checker; score is out of 7; storage prefix bumped to `cs61a_w14_v2_`. `exercises/tests.py` split the same way; `exercises.zip` rebuilt.
- **Verification.** Playwright: all 7 solutions pass; untouched starters report incomplete 7/7; starters with `raise` replaced by `return None` fail 7/7; edit after pass clears the result. Offline: starter fails, `tests.py ../solutions` passes 7/7, also from a fresh ZIP extraction. `ink_figures.py` build (8 pages), solutions pdflatex twice, `check_handout.py` 0 findings, pages viewed.

## Exercise descriptions (2026-12-11, lead)

- Aaron asked for the exercises to read like the course's homework, lab and discussion questions instead of the one-sentence "Write a function/query ..." template. Each exercise now has a description in that format: the context and the terms it uses defined first, then the task, an example where the course would give one, the constraints, and a collapsible hint where one helps. Starter code, checkers and solutions are unchanged; download comments (and, for the SQL week, the handout's E1--E9 list) carry the same wording, and `exercises.zip` is rebuilt with the same members.

## Reference-aligned rewrite (2026-12-11)

- Every Motivation box rewritten to Aaron's ruling of 2026-12-11: one to three sentences naming what we want to do and why, with no code, worked numbers or puzzle. The concrete case each old box held now opens the body right after the box, and each `\qlink` points from the place where the new idea meets the need. Headings renamed to topic nouns in Composing Programs' wording (standards/reference-style.md R-H1, R-H2). Bold-label list items turned into sentences or `\vocab` terms (prose-tells 16).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings. `python -B scripts/check_prose.py handout.tex` rates line recorded below; candidates are mostly the linter reading inline code as repeated words, and the questions are in the Exercises section. `python -B scripts/terms.py`: no change. Rebuilt with `bash /tmp/wt/build.sh` (figure-ink handouts through `scripts/ink_figures.py`).
- The independent reader pass required by the brief was not run: this rewrite was done by a worker that could not start another agent. A reader who has not seen the text still needs to check headings, openings, Motivation boxes and paragraph endings.
- Subsections renamed Black-box and white-box testing, Mutation testing. Rates before 0.0/5.0/2.1, after 3.4/1.3/0.4.

## Brief follow-up pass (2026-12-12)

- Equivalence partitioning box shortened; metaphors removed ("later tests see", "lets through", "looks at"). Hint for P1 (routine) deleted; P4 and P6 hints kept. Rates before 3.4/1.3/0.4, 21.1; after 3.0/1.3/0.4, 21.1.
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.
- Layout: P5 solution split so its code can move to the next page (removed a 275pt gap); hint list margin fixed. P5 outputs re-run in Python: 1 and 4. Rebuilt; check_handout 0 findings.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. P1 split by part; P2 is now a partition table with a worked off-by-one example; P4 is a table of mutant outputs and catching tests, checked by running implementations of M1-M4 in python3; P6 participle tail split. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Taught by asking where test inputs come from, where the treatment of inputs changes, and by breaking a function on purpose. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
