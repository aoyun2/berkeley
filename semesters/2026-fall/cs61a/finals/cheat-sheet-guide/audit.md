# Packet audit: cheat-sheet-guide

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Title is now "Formula Sheet" with a content subtitle; removed the sheet-count markers from section headings, the "Fall 2026" qualifiers, and the exam-strategy wording (the skeleton section is now "Completing a code skeleton").
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Returned functions and this semester's Gleam (2026-12-10)

- Currying is a function that returns a function: `add(3)(4)`. The iterator section adds an original `echo(prefix)` that returns a function which prints and returns its argument. `map` and `yield` run that function only when `next` pulls a value. The worked trace is `nums = [1, 2, 3]`.
- Gleam `echo x` displays `x` and the expression's value is `x`. The library table keeps `dict.insert`, `int.sum`, `list.zip`, `list.fold`, `list.flatten`, and `result.try`. A product is `list.fold`. The empty linked list is `()`, and `is_leaf(t)` is a function.
- Rebuilt with two `pdflatex` passes (9 pages). `python -B scripts/check_handout.py` on `handout.tex` and `handout.pdf`: 0 findings. Overfull lines are under 2pt.

## Plain-language rewrite (2026-12-10)

- Replaced jargon labels with plain descriptions: "lexical scope" (now "the frame where the function was defined"), "Late binding in loops" (now "Functions created in a loop"), "Dynamic dispatch" (now "`self.attr` inside an inherited method"), "C3 linearization"/"Diamond MRO" (now the rule in words), "Idempotence and exhaustion", "Lazy builtins", "constrained DP/memo templates", "instrumenting", "Three-valued NULL logic", "anti-join", "scalar subquery", "trust boundary", "algebraic data type", "Self-evaluating", "WWPD Discipline".
- Defined standard CS 61A terms at first use: short-circuiting, false/true values, closure, currying, box-and-pointer diagram, alias, shallow copy, generator expression, bound method, method resolution order, iterable, iterator, lazy, generator function, recursive leap of faith, memoization, recurrence, Fibonacci numbers, hit/miss, decorator, leaf, statically typed, immutable, custom type, guard, interpreter, token, abstract syntax tree, special form, mutual recursion, DOM, Model-View-Update, single source of truth, pure function, aggregate function, NULL, subquery, doctest.
- Removed meta and scope notes: "Animator Phase 1" and "Gleam Subset" in the section title, "(no WITH CTEs needed)", "Always prefer ... over" advice; "code skeleton" section renamed "Filling in a partly written function".
- Rewrote table headers and cells as plain sentences (list operations, call counts, gleam_stdlib); fixed a 0.5pt overfull table; moved the self-join query into a code display; added that `list.fold` replaces `acc` left to right, `dict.get` returns `Error(Nil)` for a missing key, and the top-2 query keeps ties at the cutoff.
- Turned the `NOT IN` paragraph into a caution; fixed the lowercase "the Animator interpreter" heading. No problem, example, code listing, or caution removed.
- Checks: `pdflatex` twice from the folder with `TEXINPUTS=.:../../../../../templates//:` (0 overfull boxes; scratch files deleted); `python3 -B scripts/check_handout.py .../handout.tex`: 0 findings; all 10 pages rendered at 80 dpi and inspected (no overflow, broken box, or stranded heading). `scripts/check_finals.py` stopped on an unreadable PDF in another course's packet (`stat20/finals/cheat-sheet-guide/handout.pdf`), so it was not run to completion for this packet.

## Merge of the two 2026-12-10 passes (2026-12-11)

- Kept the plain wording of the "mine" pass and every fact of the local pass: currying with `add(3)(4)` and the `echo` example; the bullet on a returned function used with `map`; the empty linked list `()` with the tests `s is Link.empty`, `s == ()`, `not isinstance(s, Link)`; `is_leaf(t)` as a function; the Gleam `echo` bullet; the library table now has `list.zip`, `list.flatten`, `list.flat_map`, `list.drop`, `int.sum`, `int.absolute_value`, `int.to_string`, `echo`, `dict.new`, `dict.from_list`, `result.try` with `use`, the product by `list.fold`, and `option.unwrap`/`result.unwrap`.
- Removed `list.range` (wrong): gleam_stdlib 1.3.1 has no `list.range` (checked in the package source; `int.range` replaces it with a different signature). "CS 61A calls such a function ... a closure" reworded without the course name.
- Checks: Python facts rerun (memoized `fib` calls/misses/hits for n = 0..6, the MRO `D, B, C, A, object`, `-7 // 2`, `print(1) or 5`, the `echo` trace, `partitions(4, 2)`, `max_non_adj`); Gleam signatures read from gleam_stdlib 1.3.1. Built with `pdflatex` twice (11 pages, no overfull box); `python3 -B scripts/check_handout.py`: 0 findings; all pages rendered at 80 dpi and inspected.

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.
