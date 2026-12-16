# Packet audit: sp25-final

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Scheme questions (2026-12-10)

Compared with the posted Spring 2025 final. All 9 questions are present. Question 7 is Finally Some Scheme, converted to Gleam, with parts (a) and (b).

## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Product of a list (2026-12-10)

- The `*` case uses `list.fold(nums, 1, fn(acc, n) { acc * n })`.
- Rebuilt with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on `exam.tex` and `exam.pdf`: 0 findings.

## Merge and plain-language key (2026-12-11)

- Merge: title "CS 61A Final, Spring 2025".
- Key: plain headings; "aliases", "lexical scoping", "shadows", "lazy" replaced; Q2(c,d) now derives $C(n) = 1 + C(n-2) + C(n-3)$ (growth rate the root 1.3247 of $x^3 = x + 1$, checked with numpy) and states that the answer "linear" counts each memoized call as one step and not the slice copies; fixed a sentence that began in lowercase in the Q8 trace.
- Run: 26 of 29 doctests passed directly; the other 3 are `print(hank)`, whose expected line is a comment (the code prints `Hank in Boat 7 Seat 1`), and the two A+ `equal` lines; A+ `swap` with `s[{t: u, u: t}.get(x, x)]` and `equal` with `next(filter(lambda x: eval(x) == n, f(digits)))` reproduce the doctests (`'-4+533-2'`, `'4+5-3+32'`).
- Commands: `python3 -B scripts/ink_figures.py` on the changed exam and solutions sources; `python3 -B scripts/check_handout.py` on all finals sources; `python3 -B scripts/check_finals.py`. Every page of the rebuilt PDFs rendered at 80 dpi and inspected.
- Code answers: every complete Python answer in the key was executed against the exam's doctests (harness: exam reference classes, then the key's code, then `doctest` on each docstring); the A+ fragments were placed in the exam skeleton and run on the doctest inputs. The Gleam code was not changed in this pass (it was compiled and run in the 2026-12-10 final-review check).

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.

## Parity and correctness audit (2026-12-16)

- Exam and key match 1-to-1; all 29 doctests pass (including `print(hank)` and both A+ answers); Q1, Q2 printed values, 8(a) options and all nine 8(b) options were run in sqlite3 (exactly the three keyed options reproduce the table).
- Fixed in our explanations: 6(a)(c) said `all` "is impossible" (it returns False even for `can_equal('2', 2)`, run); 5(e) said `claimed[boat] = self` treats `claimed` as an unbound local (it looks up a global name and raises `NameError`); two grammar slips (1(a) "asked for yet", 9(b) "a generator yields").
- Rebuilt with `ink_figures.py`; `check_handout.py` 0 findings; `check_finals.py` passes.
