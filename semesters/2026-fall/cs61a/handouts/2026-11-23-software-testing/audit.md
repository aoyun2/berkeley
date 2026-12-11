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
