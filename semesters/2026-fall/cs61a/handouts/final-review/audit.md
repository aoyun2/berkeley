# CS 61A final review, December 4, 2026

## Coverage

Ed post 1901 sets the cutoff at lecture 36 and includes Animator Phase 1. The cumulative packet has 16 paper problems and 18 coding exercises. The course page has five adapted DeNero finals and the Spring 2016 Hilfinger challenge. The first page of each paper lists parts to skip for a Fall 2026 attempt. The original totals include those parts.

## Checks

- Ran `python -m unittest -v test_final_py test_final_sql` on the extracted starter files and on the reference files. All eight Python and four SQL tasks passed with the answers. All unfinished tasks failed. The SQL tests use four datasets.
- Ran the Python grading code embedded in the exercise page. All eight reference functions passed. All eight empty starters returned the incomplete status. Ran its four SQL queries on each of the four embedded SQLite datasets and compared the columns, values, and required order.
- Ran `gleam test --target javascript`. All six reference tests passed. Each untouched starter failed its test. Also compiled the Gleam code printed in all six adapted exam keys and ran examples for each paper.
- Checked the 11 files in the starter ZIP against the exercise directory. Reference downloads are separate. Parsed the page script with `node --check`. The live browser download of Pyodide and sql.js could not be tested from this machine. Gleam tests run on the local computer.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Exam provenance removed from problem and example titles.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Removed the lecture file name from the 2.2 heading; the Animator scoping figure follows the eval/apply rules and their caution; memo call tree compacted and the DAG payoff sentence placed after its example; Section 1.4 starts on a new page; Needspace before the Browsers and SQL sections and before the SELECT-order paragraph; long Gleam and Let expressions displayed on their own lines (solutions).
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.

- Semester check (2026-12-09, after the layout pass): `python -B scripts/verify_all.py semesters/2026-fall` reported "132 packets checked, 0 findings"; `scripts/check_finals.py` passed.


## Content-only pass (2026-12-09)

- Removed the scope paragraph, the "on the final/exam" and study-guide wording, the timed-set instructions and the per-problem minute counts; section titles describe content ("Completing code skeletons and traces", "Mixed practice set"). Solutions: the MRO tuple is displayed so it stays inside the margin. Exercise page and README reworded; zip rebuilt.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Semester check after the content-only pass: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`.
