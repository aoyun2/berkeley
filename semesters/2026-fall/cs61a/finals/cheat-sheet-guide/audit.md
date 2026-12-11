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
