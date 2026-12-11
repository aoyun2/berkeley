# Packet Audit: CS 61A Week 1 — Expressions, Names & Functions (`2026-08-24-functions`)

- **Scope:** Week 1 (Lectures 1--2); *Composing Programs* Ch. 1.1--1.3 concepts (`handout.tex`, `solutions.tex`, `exercises/week01.py`, `solutions/week01.py`, `exercises.zip`).
- **Objectives:** Distinguish pure return values from printed output (`trace_step`); compose min/max expressions (`clamp_value`); implement domain-safe helpers (`ring_area_units`, `clamp_distance`).
- **Provenance & Publication:** All paper and coding tasks are original (`publish_solutions: false`; `cs61a/index.html` leaves Week 1 `not yet posted`).
- **Acceptance Record (2026-11-23):**
  - Fresh-ZIP extraction (`exercises.zip` -> Python 3): starter `python tests.py` fails 4/4 (`rc=1`); reference `python tests.py ../solutions` passes 4/4 (`ring_area_units`, `trace_step`, `middle_number` [since replaced, see below], `clamp_distance`).
  - PDF build: `solutions.pdf` compiled cleanly (`pdflatex` x2, 2 pages).
  - Browser checks: `not applicable` (no `exercises.html` in Week 1).

## Revision 2026-11-25 (sweep: teach every procedure, revisit, meta commentary)
- Method boxes added or converted: evaluate a call expression, execute an assignment, call a user-defined function, write a function from its description (new, with two original worked examples `distance_to_nearer`, `triangle_area`), draw an environment diagram, answer a What Would Python Display question (new; formerly a Shortcuts item).
- Examples split one per box: hand evaluation of the lecture expression (new), multiple vs separate assignment (new), evaluating `g(3)` (new), lecture trace, function called through a second name (new), parameter named like its function, nested print, `noisy`, `noisy` with print.
- Edge cases added: negative `//` and `%`, `n = 0` and one-digit `n`, float operands, division by zero, `UnboundLocalError` trap. New problem P9 (negative floor division) with solution.
- Every question box now has `\revisit` with a concrete answer (there were none). Meta commentary removed from the problem-set lead-in and the closing search example. Figure captions rewritten; diagram label "Return value" now black, emphasis-by-line-weight removed.
- **Policy fix (5b):** exercise `middle_number` duplicated CS 61A Lab 1 Q4 "Middle Number" and its reference solution was the lab answer. Replaced by the original `clamp_value(x, low, high)` (min/max composition). Tests: starter 4/4 fail, reference 4/4 pass, fresh-ZIP extraction checked; wrong answers `min(max(x, high), low)`, `max(x, low)`, `min(x, high)` each fail with a named contract.
- Pages: handout 8 -> 11, solutions 2 -> 2. `check_handout.py`: 0 findings.

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy & clarity:** Removed forced `qbox` + `\revisit` wrappers in Subsections 1.2--1.5 where direct concrete examples and rules are clearer (kept the motivating call-expression evaluation `qbox` in 1.1); removed forward-reference phrasing ("From Week 2 on"), replaced "shadow" metaphor in `P7` with literal phrasing, and framed the closing search example directly. Preserved all definitions, formulas, code examples, and problem labels (`P1`--`P9`).
- **Visual & linter fixes:** Switched environment-diagram frame header stipple from `inkblue` to neutral `inkslate`; cleared baseline `handout.pdf:5 blank-space` (`279pt`).
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 4/4, `../solutions` passes 4/4), and `exercises.zip` parity verified.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Restored the missing node name `(L0)` in the expression-tree figure (build had failed); P1 expression displayed on its own line.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics instead of "This week"; removed the "on exams" and "exam tracing" wording.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
