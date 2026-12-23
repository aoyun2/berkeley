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


## Refinement pass (2026-12-11)

- **Merge conflicts resolved** (2 hunks in `handout.tex`): kept the side that links each prerequisite W1--W5 and the `twice` reference to the exact earlier-week target (`how-call-expression`, `sec-print-none`, `how-and-or`, `def-parent`, `def-lookup`, `ex-summation`, `ex-digit-loop`, `ex-twice`; all exist). No problem, target or fact dropped.
- **Lambda expressions:** added the literal correspondence (`3` is to a number as a lambda expression is to a function; neither binds a name); a caution on calling a lambda without parentheses (`lambda x: x * 2 (4)` is a function whose call raises `TypeError`); defined *intrinsic name* (`def-intrinsic-name`) and the interpreter display `<function <lambda> at 0x...>`; figure label now names `sq`.
- **Environments with lambda:** removed the undefined term "lexical"; new inked figure of the `common_ratio` program during `term(1)` (Global, `f1` get_term, `f2` summation, `f3` lambda; lookup arrow from `f3` to `f1`, call arrow from `f2`). Sum written exactly as 121/243.
- **Currying:** qbox rewritten in plain words without the undefined `k -> 3^k` notation; the notation is now defined in the text with the reason a returned function can remember the base; the method box no longer refers to `reverse` "below" (forward reference) and defines it in place; new example on `uncurry` and the fact that curry/uncurry undo each other.
- **Zero-argument functions:** qbox states the problem only; the text derives the fix from "operands are evaluated before the call (W1), bodies only when called".
- **Conditional expressions:** added chained conditional expressions and a caution with the mechanism of the `c and a or b` failure (`half(0)` is `'odd'`).
- **Environment diagram review:** replaced the section-describing opener; new inked figure of the rebound-`max` program at the moment of the error (frames f1--f4, lookup of `max` from `f4` to the global binding `1`).
- **Exercises:** keyed two-stage hints section after the problems (P2, P3, P4, P5, E1, E2); download link text now says what the zip contains; solutions titles "published answers" -> "answers".
- **Exercise folder (scope addition):** every docstring prompt is one sentence "Write a function NAME that takes ... and returns ...", with doctest examples; removed "Independent transfer"/"TODO" placeholders (starter bodies are `raise NotImplementedError`, reported by `tests.py` as "not implemented yet"); README rewritten without lecture numbers or hints; `exercises.zip` rebuilt with the same four members and layout.
- **Verification (Python 3, executed):** every value in the handout recomputed (`0.96875`, `81`, `15`, `363`, `square(3) = 9`, `uncurry(curry(pow))(2, 5) = 32`, P4 `7, -7, 3`, `121/243`, `half(4) = 2`, `half(0) = 'odd'`, `nearest_prime` on 21/8/9/24/33, `prefix_digits`, `gap`/`odd_gap` 9, 3, 16, the `'int' object is not callable` behaviour and the `SyntaxWarning` of `lambda x: x * 2 (4)`). Exercises: starter `python3 tests.py` 4/4 not implemented (rc 1); `python3 tests.py ../solutions` 4/4 ok; `python3 -m doctest ../solutions/week03.py` passes; misconception `best = 0` in `max_over_range` fails; fresh-ZIP extraction reproduces both runs.
- **Builds and checks (2026-12-11):** `python3 -B scripts/check_handout.py` on `handout.tex` and `solutions.tex`: 0 findings (after fixing a long figure label, two back-to-back cautions, a vague "method box" reference and a qbox the checker split at `n! `). Plain `pdflatex` x2 with `.` first in `TEXINPUTS`: 0 overfull boxes (two overfull lines in the uncurry example were fixed by moving the identities to a code display). Final PDF built with `python3 -B scripts/ink_figures.py handout.tex`; every page viewed at 70 dpi, every new figure at 150--240 dpi (frame titles inside their frames, labels clear of arrows). Scratch files removed. `scripts/verify_all.py` not run (lead runs it with the regenerated term blocks).
- **Cold-read rubric (2026-12-11):** 1 PASS (each new subsection opens on its problem; the new examples sit under existing Motivation boxes), 2 PASS (new figures beside the environment and loop-conversion ideas; captions plain, under 220 characters), 3 PASS (rewritten qboxes state only the problem, no method named, one or zero questions), 4 PASS (removed "lexical", the "New Print" nickname and the forward references to `reverse` and `fact_tail`; induction, intrinsic name and `RecursionError` defined at first use), 5 PASS on the pages viewed, 6 not run here (see above).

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
- Section renamed Higher-order functions; "Environment diagram review" renamed Environment diagrams. Rates before 0.6/3.5/2.6, after 2.6/0.0/0.9. Checked: `summation(5, lambda x: pow(1/2, x))` = 0.96875; `summation(5, curry(pow)(3))` = 363.

## Brief follow-up pass (2026-12-12)

- Motivation boxes for Environment diagrams with lambda, Currying, Zero-argument functions, Conditional expressions and bool, Fill-in-the-blank implementations rewritten (no code identifiers, no method in the box). Review problems renamed per R-H3: P2 (Def It Out), P3 (Caller), P4 (Curry Sub), P5 (Count Where), in handout and solutions. Hint for E1 (routine What Would Python Display) deleted; E2 hints kept. Metaphors removed ("remembers", "chain"). Rates before 2.7/0.0/0.9, 15.6; after 2.4/0.0/0.9, 15.8.
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.
- Lambda handout: two overflowing inline-code lines on pages 2 and 8 reworded. Rebuilt; check_handout 0 findings.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. P1, P5, E2 prose; P2 split by part; P4 as a display chain; E1 kept as a numbered trace. Answers unchanged and re-run in python3. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Openings rewritten from the program of each subsection (one roll instead of two, pow with two arguments, SyntaxError in a lambda). No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
