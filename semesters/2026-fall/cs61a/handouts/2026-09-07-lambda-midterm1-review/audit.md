# Packet Audit: CS 61A Week 3 — Lambda, Currying & Midterm 1 Review (`2026-09-07-lambda-midterm1-review`)

- **Scope:** Week 3 (Lectures 6--8); 35-minute timed Midterm 1 practice package (`exercises/README.md`, `week03.py`).
- **Objectives:** Currying (`curry_binary`), $n$-fold composition with `n = 0` identity (`compose_n`), parity-dispatch closures (`make_alternator`), and range optimization across negative values (`max_over_range`).
- **Provenance & Publication:** Original timed coding exercises; exam problems in `handout.tex` (`publish_solutions: false`; left unlinked on `index.html`).
- **Acceptance Record (2026-11-23):**
  - Fresh-ZIP extraction: starter `python tests.py` fails 4/4 (`rc=1`); reference passes 4/4.
  - Misconception check: replacing `best = fn(lo)` with `best = 0` in `max_over_range` is rejected (`max_over_range: FAIL`) on all-negative ranges.
  - PDF build: `solutions.pdf` compiled cleanly (`pdflatex` x2, 2 pages).
  - Browser checks: `not applicable`.

## Revision 2026-11-25 (sweep: teach every procedure, revisit, meta commentary, proofs of facts used)
- Question boxes added to currying, zero-argument functions, conditional expressions, environment diagram review and exam writing; every question box has `\revisit` with a concrete answer (there were none).
- Method boxes: rewrite between lambda and def (new), evaluate a chain of calls (new), fix one argument of a two-argument function (new), evaluate a conditional expression (new), draw lambda functions and rebound names in a diagram (new), the lectures' fill-in-the-blank procedure.
- Examples one per box: nested lambda (lecture), nested lambda rewritten with def (new), common_ratio (lecture), reverse (Lecture 8), die as a zero-argument function (new, with the `dice()` error case), if statement to conditional expression (new), Fall 2022 MT1 Q2, nearest_prime, all_digits (now with the `n = 0` edge case), prefix_digits (split from all_digits).
- Facts from Weeks 1-2 (W1-W5) now each link to the week that shows them, and each use of (W3), (W4) links to the item. Meta removed from the problem-set lead-in ("your exam", provenance). Metaphor "bridges the gap" removed.
- **Policy fix (5b):** exercise `compose_n(f, n)` was CS 61A HW2 Q3 "Make Repeater" and its reference solution answered it. Replaced by the original `repeat_until(f, stop)` (returned function, loop until a condition, zero applications when `stop(x)` holds). Starter 4/4 fail, reference 4/4 pass, fresh-ZIP extraction checked; wrong answers "apply f before the first check" and "loop while stop(x)" each fail with a named contract.
- Pages: handout 7 -> 10, solutions 2 -> 2. `check_handout.py`: 0 findings.

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy & clarity:** Removed redundant `qbox` + `\revisit` wrappers in Subsections 2.2, 2.4, 2.6, and 2.7 where direct rule statements and worked exam traces are clearer (kept sharp motivating `qbox`es for `lambda`, currying, and conditional expressions); eliminated project-specific prose in 2.4 while keeping all zero-arg die examples and `P1`--`P5`, `E1`--`E2` preserved.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 4/4, `../solutions` passes 4/4), and `exercises.zip` parity verified.
- **Figure Additions (2026-12-06):** Loaded `figure-ink` and added two hand-inked figures (previously 0 figures): (1) 2-panel **`lambda` vs.\ `def` environment & currying pipeline** in §2.3 (p. 4) contrasting intrinsic `def` names vs.\ anonymous `lambda` bindings and tracing `make_scaler(3)(5)` across `f1 -> f2`; (2) **`and`/`or` short-circuit evaluation flow** in §2.5 (p. 6) with concrete Python short-circuit examples. Recompiled two-pass `pdflatex` (`0` Overfull boxes, 11 pp.), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Section heading names the topics; "Writing functions by hand" replaces the exam heading; removed exam wording from the template workflow, the built-in rebinding note and P5; the absolute-value lambda is displayed so it stays inside the margin. Exercise README updated and the zip rebuilt.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- `Lambda expression' is marked as the defined term in its first bullet.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
