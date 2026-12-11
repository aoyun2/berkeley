# Packet audit: fa24-final

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- MissDict solution code split into two listings so the first part fits on its page; `return s  # (j)` comment completed so the line reads as code, and `Answers and trace of produce(12)` kept with its list (Needspace). Truthy defined in one sentence.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Scheme questions (2026-12-10)

Compared with the posted Fall 2024 final. All 9 questions are present. Question 7 is A Pair of Schemes, converted to Gleam, with parts (a), (b), and (c). Question 9(a) is the Scheme A+ question, converted to Gleam.

## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Fall 2026 names (2026-12-10)

- `products` tests a leaf with `is_leaf(t)`. The Gleam multiple-choice line uses `list.zip` where it previously named `list.all`. The solutions use `is_leaf(branch)`.
- Rebuilt both PDFs with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on the exam and the solutions: 0 findings.
