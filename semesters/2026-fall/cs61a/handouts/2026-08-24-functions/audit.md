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

## Plain-language rewrite (2026-12-10)

- Motivation boxes rewritten as 1-3 plain sentences with one question; the worked numbers and code moved into Examples after them (new Example "Changing `x` after `y = x + 1`"; the arithmetic product now opens the `mul`/`add` example).
- Terms defined at first use: float, bind, body, signature, local frame, parent, built-in names, side effect, interactive interpreter, expression tree, environment diagram, What Would Python Display question, composition, Heron's formula; `from operator import ...` explained.
- Removed meta and exam talk ("listings above and below", "resolves nearly every None bug on ... WWPD questions", "in the second example below"); the exercises.zip link no longer claims to hold versions of P1-P9 (it holds different exercises).
- Corrected: `mul` is not a built-in (it is imported); the frames motivation no longer says so. `parent frame` and `environment` are no longer used in 1.2 before 1.4 defines them; how-user-call step 3 no longer uses "environment" before its definition.
- Opaque phrases replaced ("name isolation across g and its caller", "parent chain", "children", "true division", "boundary/edge inputs"); fragment-style and colon-tag steps rewritten as sentences; prohibition "Do not reuse names like this" replaced by the fix.
- The `UnboundLocalError` caution now shows the failing program; the composition paragraph is an Example with the 2026 evaluation in steps; the WWPD procedure links to the call-expression steps.
- Solutions: P5 and P8 wording only; all answers rechecked by running Python.
- All `\target` names and term anchors kept. Checks: `python3 -B scripts/ink_figures.py handout.tex` (2 figures synced, 12 pages); `solutions.tex` pdflatex x2 (rc 0, 0 overfull); `check_handout.py` on both files: 0 findings; `verify_all.py` on this packet: no cs61a findings (7 `terms-block-stale` findings belong to math54/stat20 packets). Every page rendered at 80 dpi and inspected.

## Refinement pass (2026-12-11)

- Merge: resolved the diff3 conflict in this audit (kept both the 2026-12-10 heading-citation note and the plain-language rewrite note).
- Handout additions (nothing removed): "Order of the arithmetic operators" (`fact-precedence`: `**` grouped from the right, unary minus after `**` so `-2 ** 2` is `-4`, then `* / // %`, then `+ -`, calls first); a two-panel global-frame figure for `x = 2; y = x + 1; x = 5` (the binding of `y` holds the value `3`); the wrong-number-of-arguments `TypeError` after the `g(3)` example; the environment-diagram trace steps moved inside their example box (`longexample`) instead of trailing after it.
- Exercises (scope added by Aaron): every starter docstring is one sentence of the form "Write a function NAME that takes ... and returns ...", with one doctest; removed the "Guided:", "Independent transfer:", "do not return print(...)", "TODO" placeholder text and the formula that gave away `ring_area_units`. Reference docstrings match the starters. `tests.py` now reports "not implemented yet", "wrong result (case)" or "error while running" separately, and every assertion names its case. README lists IDs and objectives and the doctest command. `exercises.zip` rebuilt from the folders with the same four members (`exercises/README.md`, `exercises/week01.py`, `exercises/tests.py`, `solutions/week01.py`).
- Exercise checks: starter `python3 tests.py` 4/4 not implemented (rc 1); `python3 tests.py ../solutions` 4/4 ok (rc 0); `python3 -m doctest ../solutions/week01.py` ok; fresh extraction of the rebuilt ZIP: starter rc 1, reference rc 0. Wrong answers `(o - i) ** 2`, `return print(...)`, `min(max(x, high), low)`, `max(low - x, x - high)` each fail with a named case.
- Verified by running Python 3: every displayed value in the handout (precedence values, `-7 // 2`, `-2026 % 10`, `noisy`, the composition `2026`, Heron, `distance_to_nearer`, the `TypeError` messages) and every solution P1-P9.
- Shortcuts gained "Unparenthesized arithmetic" (links to `fact-precedence`). All earlier targets kept.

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
- Rates (we/you/questions per 1000; mean sentence): before 4.1/0.0/2.2, 14.9 words; after 4.1/0.0/2.2, 15.0 words. Checked in Python: `print(1) + print(2)` raises TypeError for NoneType + NoneType; `g(3)` returns 7.

## Brief follow-up pass (2026-12-12)

- Motivation boxes for Defining new functions and Environments rewritten (no code identifiers; shorter). Rates (we/you/questions per 1000; mean sentence): before 4.0/0.0/2.1, 15.1; after 4.3/0.0/2.1, 15.1.
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. Each problem now takes the form its content needs (paragraphs, value tables, trace tables, numbered frame traces only where a trace has steps); answers unchanged. Every answer re-run in python3 and matched. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Openings rewritten: each subsection starts from a line of code whose output has to be explained (nested print, rebinding x, two names x, double with print). No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
