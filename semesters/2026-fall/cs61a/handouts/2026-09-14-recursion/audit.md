# Packet Audit: CS 61A Week 4 — Recursion & Tree Recursion (`2026-09-14-recursion`)

- **Scope:** Week 4 (Lectures 9--10); `solutions.tex` P2 (`sum_b`) fix + Python coding package (`week04.py`).
- **Objectives:** Digit recursion (`digit_product`, replacing `sum_digits`), check adjacent digits recursively without loops (`has_adjacent_equal_digits`), parameterize staircase tree recursion (`count_stairs`), and compute `(final digit, steps)` recursively (`persistence`, replacing `digital_root_steps`).
- **Provenance & Publication:** Original tasks and `sum_b` analysis verified against Python (`sum_b(7) == 7`, `sum_b(12) is None`, `sum_b(123)` raises `TypeError`). `publish_solutions: false`; left unlinked on `index.html`.
- **Acceptance Record (2026-11-23):**
  - Fresh-ZIP extraction: starter `python tests.py` fails 4/4 (`rc=1`); reference passes 4/4.
  - PDF build: `solutions.pdf` compiled cleanly (`pdflatex` x2, 2 pages).
  - Browser checks: `not applicable`.

## Revision 2026-11-25 (sweep: teach every procedure, revisit, meta commentary, proofs of facts used)
- Question boxes added to "which frames an expression sees", iteration and recursion, order of events, helpers and mutual recursion; every question box has `\revisit` with a concrete answer (there was one, no revisits).
- Method boxes: tell which frames an expression sees (new), check a recursive function with the leap of faith, write a recursive function, convert a while loop into recursion (new), trace the output of a recursive function (new), count with tree recursion (new).
- Proofs added: induction proof that `fact(n)` returns n! (new example box); exponential lower bound C(n) >= 2^floor(n/2) on the number of calls of tree-recursive `fib` (previously asserted). Facts W1-W6 link to the week that shows them; W6 (smallest factor is prime) added because `unique_prime_factors` uses it.
- Examples one per box: streak, fact_k/fact_tail (with `fact_tail(0)`), cascade (with `cascade(5)`), smallest_factor (with the `n = 1` RecursionError domain edge), unique_prime_factors (with a prime input), parking, partitions, Fibonacci. New trap: base case `n == 0` against `n < 10` for digit recursion.
- Figures: pale gray dotted "Caller" box and black!65 labels made black and solid; dotted blue return rails made solid blue with haloed blue labels; negative-leaf boxes in the call tree made solid with black text; captions shortened.
- Meta removed from the problem-set lead-in.
- **Policy fix (5b):** exercise `sum_digits` was CS 61A Lab 1 Q9 "Sum Digits" (and `digital_root_steps` required writing it). Replaced by original `digit_product` and `persistence` (multiplicative persistence). Starter 4/4 fail, reference 4/4 pass, fresh-ZIP extraction checked; a base case `n == 0 -> 1` fails the `digit_product(0)` contract.
- Pages: handout 7 -> 10, solutions 2 -> 2. `check_handout.py`: 0 findings.

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy & clarity:** Removed forced `qbox` + `\revisit` wrappers in Subsections 2.3, 2.4, and 2.5 (keeping motivating `qbox`es for frame visibility, recursion termination/leap of faith, and tree-recursive counting); added explicit Fall 2026 final-exam connection for exact call-count trees in Fibonacci; preserved all problems (`P1`--`P6`) and solutions.
- **Visual fixes:** Switched `fact(1)` base-case box and `cp(0) = 1` leaf boxes from blue stipple (`ink grain=inkblue`) to crisp `fill=white, postaction={ink grain=inkslate}, draw=inkblue!90!black` for sharp zoomed-out contrast.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 4/4, `../solutions` passes 4/4), and `exercises.zip` parity verified.
- **Figure Addition (2026-12-06):** Added 2-panel hand-inked **Linear recursion stack depth vs.\ Tree recursion branching** figure in §2.6 (p. 9) contrasting `fact(4)` ($4$ calls, $O(n)$ depth) against `fib(4)` ($9$ calls with highlighted repeated `fib(2)` subtrees, still $O(n)$ max stack depth). Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

## 2026-12-08 visual-pass repair
- Rewrote the cascade order-of-events paragraph as four short sentences. The inner call still pauses the caller mid-body, statements before the call have already run, and the `\qlink` names the reverse reprint without a dangling colon.
- `python -B scripts/ink_figures.py handout.tex` (4 inked figures). `python -B scripts/verify_all.py handout.tex`: `0 findings`. No `.aux`, `.log`, `.out`, or `.toc` in the packet folder.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Needspace before the This week section and before the loop-to-recursion paragraph so neither heading nor colon line ends a page.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; the (6,4) partition sentence reworded so the inline code no longer overruns the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- The `(6,4)` sentence now reads `count_partitions(2, 4)`, which is 2, and `count_partitions(6, 3)`, which is 7, so 9 in total (checked by running the recursion: 9, 2, 7).

- Semester check after these fixes: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`; the margin, footer and frame-overflow scans over every handout and final PDF report nothing.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.


## Refinement pass (2026-12-11)

- **Merge conflict resolved** (1 hunk in `handout.tex`): kept the side that links W1--W6 to exact earlier-week targets (`how-user-call`, `def-parent`, `fact-arith`, `how-and-or`, `fact-smallest-factor`; all exist). Nothing dropped.
- **Which frames an expression sees:** the reference to an unexplained "New Print" problem is replaced by an original worked example (`make_shout(len)('hi')` returns 3: a parameter named `print` is found before the built-in).
- **Recursive functions:** qbox rewritten (no em-dash, no agency); added the correspondence between the code and the definition of n!, and why the name `fact` in the body finds the finished function (lookup at run time, linked to the lookup rule); defined mathematical induction and `RecursionError` (limit about 1000 frames, checked with `sys.getrecursionlimit()`).
- **Iteration and recursion:** qbox no longer names `fact_tail` before it is defined; the text derives the conversion from the trace of the pair `(n, result)`; new inked figure of the calls `h(5, 1) -> ... -> h(0, 120)` with the result returned unchanged; note on why the example's base case `n == 1` agrees with the direct conversion `n == 0`.
- **Order of events:** new example `inverse_cascade` (grow/shrink through `f_then_g`, lambdas that refer to themselves).
- **Mutual recursion:** new examples `is_even`/`is_odd` (with removal of mutual recursion by substituting one body) and the Luhn sum (`luhn_sum`/`luhn_sum_double`, worked on 138743).
- **Tree recursion:** qbox states the parking problem plainly; long example no longer restates the qbox; the success-before-failure rule is now stated accurately (it matters only when one input passes both tests, e.g. `count_partitions(0, 0)`), in the method box, the partition example and the shortcuts; caption of the `count_park` tree states what is true instead of listing colours; removed "(CP 1.7)" from the Fibonacci title; new example proving the exact call count `C(n) = 2 fib(n+1) - 1` (with shortcut entry).
- **Exercises:** keyed hints section after the problems (P1--P6); download link text says what the zip contains.
- **Exercise folder (scope addition):** one-sentence "Write a function NAME that takes ... and returns ..." prompts with doctests; removed "Tree recursion:" and "Independent transfer:" labels that named the method; starter bodies `raise NotImplementedError`; README rewritten; `exercises.zip` rebuilt with the same layout.
- **Verification (Python 3, executed):** `make_shout(len)('hi') = 3`; `fact_tail(5) = 120`, `fact_tail(0) = 1`, direct conversion with `n == 0` also 120/1; `streak` cases; `cascade(123)`, `cascade(5)`; `inverse_cascade(1234)` prints 1, 12, 123, 1234, 123, 12, 1; `unique_prime_factors` 576 -> 2, 72000 -> 3, 97 -> 1; `is_even(4)`, `is_odd(4)`, `is_even(7)`; Luhn sums 138743 -> 30, `luhn_sum_double(13874) = 27`; `count_park` 1, 2, 5, 12, 29; `count_partitions` (6,4) = 9, (2,4) = 2, (6,3) = 7, (0,0) = 1; call counts `C(n) = 2 fib(n+1) - 1` asserted for n = 0..11, `C(4) = 9`, `C(10) = 177`; P5/P6 tables. Exercises: starter 4/4 not implemented (rc 1), reference 4/4 ok, doctests pass, misconceptions (`digit_product` base case returning 1, hard-coded step sizes 1 and 3) fail; fresh-ZIP extraction reproduces both runs.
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
- Section renamed Recursive functions; subsections Lexical scope, The anatomy of recursive functions, Printing in recursive functions (Composing Programs 1.6, 1.7). Rates before 0.0/1.5/2.2, after 1.9/0.0/0.7. Solutions P3 reordered (idea, base case, code, output); P4 gains a check, `reverse(123)` = 321 and `reverse(1200)` = 21; climb and count_strings values recomputed.

## Brief follow-up pass (2026-12-12)

- Motivation boxes for The anatomy of recursive functions, Iteration and recursion, Tree recursion rewritten; qlink text updated to match. How-to title "which frames an expression sees" renamed (metaphor). Solutions P2: "drop off the end", "hit the base case" replaced by literal wording. A few lead-ins moved to "we". Rates before 2.0/0.0/0.7, 17.0; after (see check_prose) about 1.7/0.0/0.7, 17.1.
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.
- Layout: streak and Luhn-sum examples made breakable (longexample) to remove half-empty pages. Rebuilt; check_handout 0 findings.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. P2 written as one paragraph per function; P6 states the recurrence first and tabulates 1, 2, 3, 5, 8 with the n = 2 check. Answers re-run in python3. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Openings rewritten; the parking example now explains why the recursion is a sum. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
