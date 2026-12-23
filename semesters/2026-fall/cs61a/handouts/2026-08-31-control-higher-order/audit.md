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

## Refinement pass (2026-12-11)

- Merge: resolved the three diff3 conflicts in `handout.tex` with the `mine` side: Prerequisites W1-W5 and the higher-order definition now `\xlink` to the exact Week 1 targets (`how-call-expression`, `how-user-call`, `def-lookup`, `sec-print-none`, `fact-arith`, `def-value-types`) instead of `\xweek`; the duplicate "How to draw an environment diagram with higher-order functions" box (the `local` copy placed before the figures) was dropped, since the same box with the `\xlink` and the `ex-twice` target already follows the figures.
- Correction: Section "Print versus return" said two of the four bodies show `4` at the prompt; three do (`return f(x)` shows the returned `4`). Table column renamed "Body prints", and the paragraph says that `h(3) + 1` tells them apart.
- Additions (nothing removed): chained comparisons and `True` counting as `1` (`3 > 2 > 1` against `(3 > 2) > 1`); `0.0` among the false values; new subsection "Conditional expressions" (the lecture's `if_(c, t, f)` with `sqrt` failure, why a call cannot replace an `if` statement, the evaluation procedure `how-cond-expr`, a two-panel evaluation-order figure, and a caution on its low precedence: `1 + 2 if False else 3` is `3`); "How to trace a `while` loop with a table" (`how-trace-table`); the Fibonacci loop with its trace table, the role of multiple assignment, and the `fib(0)` starting-value edge case (`ex-fib`); the `assert` statement (`def-assert`) and the `area(r, shape_constant)` generalization example; target `how-write-loop` on the loop-writing box.
- Figure: removed the six-line text callout inside the second `make_adder` diagram (the standard bans text walls in figures; its content is in the paragraph above and the idea box) and replaced the math-italic label `$f_3$ parent is $f_1$` with "lookup of `n`: `f3`, then `f1`", matching the first diagram. Caption rewritten.
- Exercises (scope added by Aaron): starter docstrings rewritten as one sentence "Write a function NAME that takes ... and returns ..." with doctests; removed "Guided:", "Independent transfer:", "cleanly", the `n=0` hint and the `min(scale * x, cap)` formula that gave away `make_bounded_scaler`. Reference docstrings match. `tests.py` failure messages name the case and distinguish not implemented / wrong result / error. README lists IDs and objectives. `exercises.zip` rebuilt from the folders with the same four members.
- Exercise checks: starter 4/4 not implemented (rc 1); reference 4/4 ok (rc 0); `python3 -m doctest ../solutions/week02.py` ok; fresh-extracted ZIP: starter rc 1, reference rc 0. Wrong answers (`//` in `safe_ratio`, no `n = 0` case, a scaler sharing one global, a search starting at `start + 1`) each fail with a named case.
- Verified by running Python 3: all handout values (`summation(5, cube) = 225`, the pi series, `classify`, `compose1` 16 and 10, the knock-knock program, `fib` tables for both starting values, `area`, `AssertionError` message, `math.sqrt(-4)` raising `ValueError`, chained comparisons, the conditional-expression precedence) and every solution (P1-P6, E1, E2; `alternates` against a digit-string oracle on 1..99999).
- Open item for the lead (generated terms block, not edited here): the Definitions entry "Formal parameter" mentions `lambda`, and "Pure function, side effect" mentions mutating an object; neither is defined by Week 2. "True and false values" mentions empty containers, also undefined by Week 2. Source: `scripts/terms_data/cs61a.py`.
- Layout: the `twice` definition in the higher-order environment-diagram box (target `ex-twice`) is now a code display (the inline version overflowed by 0.6pt). Shortcuts gained "Tracing a loop" and "Choosing without evaluating both sides".
- Targets used by other packets and the finals are all defined once: `how-and-or`, `def-parent`, `ex-summation`, `ex-digit-loop`, `fact-smallest-factor`, `ex-twice`, `def-higher-order`, `W1`-`W5`, `fact-terms`. New targets: `how-cond-expr`, `how-trace-table`, `how-write-loop`, `ex-fib`, `def-assert`.

## Exercise descriptions (2026-12-11, lead)

- Aaron asked for the exercises to read like the course's homework and lab questions instead of the one-sentence "Write a function NAME that takes ... and returns ..." template. Each docstring now opens with a "Return ..." summary line (the course's docstring form) followed by a short paragraph that defines the terms, gives an example and states the constraint (no `if`, no loops, recursion, and so on). Doctests and tests are unchanged.
- Checks: `python3 tests.py` fails every untouched starter ("not implemented yet") and `python3 tests.py ../solutions` passes; solution doctests pass; `exercises.zip` rebuilt with the same four members.

## Challenge problems (11 Dec 2026)
Aaron asked whether the original exercises were the harder, problem-solving versions he wanted; the first four were warm-up level. Three original challenge problems were added after them in `exercises/`, `solutions/`, `tests.py` and the README (the warm-ups are kept). They are exam-level and are not homework, lab or discussion questions (handout-standard 5b). Checks: the starter reports each new function as not implemented, the reference passes every check and its doctests, and each check rejects a plausible wrong answer (for example a linear scan where a call budget applies, a `nonlocal` counter where independent continuations are tested, a greedy choice where both branches are needed, or ordinary partitions where parts must be distinct). The ZIP was rebuilt with the same members and run after extraction.

## Warm-ups replaced (11 Dec 2026)
At Aaron's request the four warm-up problems were removed and replaced by four new original exam-level problems, so all seven problems in the set are at the level of the challenge problems added earlier today; `exercises/`, `solutions/`, `tests.py` and the README were regenerated from one source and the ZIP rebuilt with the same members. None of the problems is a homework, lab or discussion question (handout-standard 5b). Checks: the starter reports all seven as not implemented; the reference passes every check and its doctests; each new check rejects a plausible wrong answer (for example an off-by-one ceiling, rounding that breaks for negative numbers, a greedy choice where the minimum needs both branches, recursion that ignores zeros or the previous step, a brute-force search stopped by a 2-second time limit, and a repeated-difference evaluation that exceeds the call limit). The tests' time limit uses a thread, so it also works on Windows.

## One source and a browser page (11 Dec 2026)
The problems now live in `scripts/exercise_pages/cs61a_weekly_problems.py`, and `build_cs61a_weekly.py` writes the starter, reference, tests, README and ZIP from it. The tests' time limit now uses a trace function instead of a thread, so a too-slow answer is actually stopped (checked: a brute-force `smallest_with_digit_sum` stops at 2 seconds). The builder also writes `exercises.html` on the shared exercise engine (Pyodide); in Chromium every reference answer passes 7/7 with no page errors. The page is not linked from the course page and is not copied to Aaron's machine, because this week is not posted yet.

## Reference-aligned rewrite (2026-12-11)

- Every Motivation box rewritten to Aaron's ruling of 2026-12-11: one to three sentences naming what we want to do and why, with no code, worked numbers or puzzle. The concrete case each old box held now opens the body right after the box, and each `\qlink` points from the place where the new idea meets the need. Headings renamed to topic nouns in Composing Programs' wording (standards/reference-style.md R-H1, R-H2). Bold-label list items turned into sentences or `\vocab` terms (prose-tells 16).
- Checks: `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings. `python -B scripts/check_prose.py handout.tex` rates line recorded below; candidates are mostly the linter reading inline code as repeated words, and the questions are in the Exercises section. `python -B scripts/terms.py`: no change. Rebuilt with `bash /tmp/wt/build.sh` (figure-ink handouts through `scripts/ink_figures.py`).
- The independent reader pass required by the brief was not run: this rewrite was done by a worker that could not start another agent. A reader who has not seen the text still needs to check headings, openings, Motivation boxes and paragraph endings.
- Sections split into Control and Higher-order functions (Composing Programs 1.5 and 1.6); subsections Print and return, Boolean operators, Iteration, Functions passed as arguments, Functions returned as values ("Functions as arguments" trips the copula rule in check_handout.py). Rates before 0.0/3.5/2.3, after 1.8/0.0/1.2.

## Brief follow-up pass (2026-12-12)

- Motivation boxes for Print and return, Boolean operators, Conditional expressions, Iteration, Designing functions and both higher-order subsections rewritten so that no two share the "We want" shape and none holds code; metaphors removed ("chain" of elif tests, "settles"). Rates before 2.1/0.0/1.0, 16.2; after 1.5/0.0/1.0, 16.1.
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.
- Layout: two examples made breakable (longexample) to remove half-empty pages 10 and 12; Functions passed as arguments box reworded so it does not repeat the body's first sentence. Rebuilt; check_handout 0 findings.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. P2, P5 prose; P3 and E2 now have trace tables of n and of group_size/count; answers unchanged and re-run in python3. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Openings rewritten from the specific program of each subsection; question teasers removed. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
