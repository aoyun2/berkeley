# Packet Audit: CS 61A Week 15 — Software Tracing, Ethics & Conclusion (`2026-11-30-software-tracing-ethics`)

- **Scope:** Week 15 (Lectures 38–40); `handout.tex` (6 pp.), `solutions.tex` (2 pp.), `exercises.html`, `exercises/{README.md,week15.py,tests.py}`, `solutions/week15.py`, `exercises.zip`.
- **Objectives & Curriculum Mapping:**
  - Call-depth tracing decorators, exception-safe `try`/`finally` cleanup, memoization call-vs-miss profiling, and post-order fault localization (`E1 make_tracer`, `E2 count_and_memo`, `E3 find_first_fault`, `P1`–`P3`).
  - Fairness metrics ($\mathrm{PPR}, \mathrm{FPR}, \mathrm{FNR}, \mathrm{PPV}$), base-rate incompatibility theorem, disparate impact ratio, and $k$-anonymity auditing (`E4 k_anonymity_violations`, `E5 fairness_audit` & `disparate_impact_ratio`, `P4`–`P6`).
  - Minimal generalization transfer (`E6 anonymize_records`).
- **Provenance & Publication:** 100% original Python tracing and algorithmic-fairness exercises (zero reused official CS 61A lab/homework/exam items per `standards/handout-standard.md` §5b). Public links on `cs61a/index.html` include Handout, Solutions, Exercises, and ZIP.
- **Acceptance Record (2026-11-30):**
  - **Offline Python suite (`python tests.py`):** Starter `exercises/week15.py` fails cleanly (`FAIL NotImplementedError` across all 6 exercises); `../solutions` passes all 6 checks (`E1`–`E6: ok`).
  - **Fresh-ZIP parity & cleanliness:** `exercises.zip` contains 4 files (`exercises/{README.md,week15.py,tests.py}`, `solutions/week15.py`) with zero `__pycache__`; extracting into a clean temp dir reproduces starter fail (`rc=1`) and solution pass (`rc=0`).
  - **LaTeX, visual & web checks:** Two-pass `pdflatex` exited `0` (`0` overfull hboxes, `0` undefined refs); PyMuPDF cutoff check `0` hits; 240 DPI visual inspection fixed opaque white bar backing behind depth guides and verified all figures; `node --check` exited `0` on `exercises.html` inline JS with no boilerplate runtime header blurb.
  - **Untested locally:** Live browser Pyodide `v0.26.4` CDN / CodeMirror DOM execution (`not tested`).

## December 4 packet verification

Corrected the denominator check for a false-positive rate. With three false positives and zero true negatives, the rate is 3/3. Verified that P5 and its printed key use all actual negatives. The offline Python reference passed all six tasks.
