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
