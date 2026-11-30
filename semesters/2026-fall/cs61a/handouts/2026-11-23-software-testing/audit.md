# Packet Audit: CS 61A Week 14 — Software Testing (`2026-11-23-software-testing`)

- **Scope:** Week 14 (Lecture 37); `handout.tex` (6 pp.), `solutions.tex` (2 pp.), `exercises.html`, `exercises/{README.md,week14.py,tests.py}`, `solutions/week14.py`, `exercises.zip`.
- **Objectives & Curriculum Mapping:**
  - Specification-driven testing, equivalence partitioning, and boundary testing (`E1 binary_search_left`, `E2 test_clamp_range_suite`, `P1`–`P3`).
  - Regression test-driven bug fixing and fake-clock dependency injection (`E3 SlidingLimiter`, `E4 test_merge_intervals_suite`, `P4`–`P5`).
  - Mutation testing (`E5 evaluate_mutants`, `P6`).
  - Independent transfer (`E6 apply_transactions` + `test_apply_transactions_suite`).
- **Provenance & Publication:** 100% original Python testing tasks and course exercises (zero reused official CS 61A lab/homework/exam items per `standards/handout-standard.md` §5b). Public links on `cs61a/index.html` include Handout, Solutions, Exercises, and ZIP.
- **Acceptance Record (2026-11-30):**
  - **Offline Python suite (`python tests.py`):** Starter `exercises/week14.py` fails cleanly (`FAIL NotImplementedError` across all 6 exercises); `../solutions` passes all 6 checks (`E1`–`E6: ok`).
  - **Fresh-ZIP parity & cleanliness:** `exercises.zip` contains 4 files (`exercises/{README.md,week14.py,tests.py}`, `solutions/week14.py`) with zero `__pycache__`; extracting into a clean temp dir reproduces starter fail (`rc=1`) and solution pass (`rc=0`).
  - **LaTeX, visual & web checks:** Two-pass `pdflatex` exited `0` (`0` overfull hboxes, `0` undefined refs); PyMuPDF cutoff check `0` hits; 240 DPI visual inspection verified clean V3 ink styling (`inkdot`, `ink guide`, `ink grain`); `node --check` exited `0` on `exercises.html` inline JS with no boilerplate runtime header blurb.
  - **Untested locally:** Live browser Pyodide `v0.26.4` CDN / CodeMirror DOM execution (`not tested`).
