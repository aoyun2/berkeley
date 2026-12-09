# Packet audit: fa26-practice-final

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Removed the "Official Fall 2026" box and the study-guide references; title "CS 61A --- Practice Final"; Question 9 renamed "Challenge"; the post-order trace in the solutions is displayed so it no longer runs into the margin; the Gleam advance/match code is split into two listings.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Exam: the fill-in labels read `Fill in (x) (N pt).` with only `Fill in (x)` in bold, so the last blank of a question is not read as a heading at the foot of page 9; `\Needspace` keeps blanks (b)--(d) together. Solutions: the post-order trace is an `align*`.

- Semester check after these fixes: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`; the margin, footer and frame-overflow scans over every handout and final PDF report nothing.
