# Packet Audit: CS 61A Week 2 — Control & Higher-Order Functions (`2026-08-31-control-higher-order`)

- **Scope:** Week 2 (Lectures 3--5); original instructional handout, solutions, and Python coding package (`week02.py`).
- **Objectives:** Safe conditional division (`safe_ratio`), `while`-loop digit counting including `n = 0` (`count_matches`), two-argument closures (`make_bounded_scaler`), and threshold search transfer (`first_threshold`).
- **Provenance & Publication:** Original coding tasks + cited past-exam problems in handout (`publish_solutions: false`; left unlinked on `index.html`).
- **Acceptance Record (2026-11-23):**
  - Fresh-ZIP extraction: starter `python tests.py` fails 4/4 (`rc=1`); reference `python tests.py ../solutions` passes 4/4.
  - PDF build: `solutions.pdf` compiled cleanly (`pdflatex` x2, 2 pages).
  - Browser checks: `not applicable`.

## Revision 2026-11-25 (sweep: teach every procedure, revisit, meta commentary)
- Question boxes added to the sections that lacked one (print versus return, conditionals, while, designing functions); every question box now has `\revisit` with a concrete answer (there were none).
- Method boxes: execute a conditional, evaluate `and`, evaluate `or`, execute `while`, write a loop that computes a result (new: names and meanings, starting values, condition and `<` against `<=`, zero-pass and one-pass checks), test with doctests (new), write similar functions once as a higher-order function (new), write a function that returns a function (new), draw an environment diagram with higher-order functions.
- Examples one per box: print-then-return, Fall 2022 MT1 Q1(c), prime factorisation, digit loop with `num_digits` and the `n = 0` edge case (new), `classify` with off-by-one and `n = 1` checks, default argument with doctests (new), `summation`, `make_adder`, `compose1` (now its own box, with order-of-composition values), make_adder variations.
- Added: operator precedence for `not`/`and`/`or`, `while n:`, augmented assignment (used by E2), zero-pass loops; traps for `while n > 0` with `n = 0` and `return adder(k)`.
- Meta removed from the problem-set lead-in. Figure: light-gray "lookup n" label and pale dotted guide replaced by a solid red arrow with a red haloed label; "Return value" labels now black; caption shortened.
- Pages: handout 9 -> 13, solutions 2 -> 2. Exercises unchanged. `check_handout.py`: 0 findings.

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy & clarity:** Removed forced `qbox` + `\revisit` wrappers in Subsections 2.1, 2.2, 2.4, and 2.5 (keeping motivating `qbox` puzzles for short-circuiting, higher-order abstraction, and closure parent lookup); ordered `prime_factors` and `summation` concrete examples before their general procedure boxes; preserved all problem labels (`P1`--`P6`, `E1`--`E2`) and solutions.
- **Visual & layout fixes:** Switched environment-diagram header stipple from `inkblue` to neutral `inkslate` and adjusted `\Needspace` before the `make_adder` diagram so page breaks leave zero large blank gaps.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 4/4, `../solutions` passes 4/4), and `exercises.zip` parity verified.
- **Figure Addition (2026-12-06):** Added hand-inked **Independent closures & parent-frame lookup chain** environment diagram in §2.6 (p. 10) for `n = 10`, `add_three = make_adder(3)`, `add_five = make_adder(5)`, `add_three(4)` showing retained `[parent=f1]` vs.\ `[parent=f2]` frames and `f3 -> f1` lookup skipping `f2` and Global. Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- The two environment-diagram figures are floats placed at the top of the next page, so text no longer leaves half pages empty; P2 and P6 ask their question after the code.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; removed "used on exams" and the quiz parenthetical from the make_adder example.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.
- Layout: moved the box "How to write a loop that computes a result" ahead of the prime-factorisation example, so the method precedes the example and page 6 no longer ends in a 371pt gap; kept the `elif` paragraph with its code block.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
