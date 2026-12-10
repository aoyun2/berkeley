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

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy fixes:** Added matching `\revisit` paragraphs for both motivating `qbox`es (Subsections 2.1 and 2.2); preserved all facts, proofs, problems (`P1`--`P6`), and solutions.
- **Visual fixes (96 DPI & 240 DPI crispness):**
  - Page 3 (`fib(4)` call trace): replaced heavy `inkblue`/`inkamber` stipple behind monospace text with `fill=white, postaction={ink grain=inkslate}, draw=inkblue!90!black` (first evaluations) and `fill=white, draw=inkamber!90!black` (repeated calls), and increased font size inside bars and axes to `\footnotesize`.
  - Page 4 ($k$-anonymity diagram): replaced heavy `inkblue`/`inkred` row stipple with clean white backing, neutral `inkslate` header strip, colored left status rules + `figred` text for `n=1` rows, fixed the Level~1 heading to `Level 1 (947** meets k=2)`, and increased table/chart fonts to `\footnotesize`.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `python tests.py` (starter fails 6/6, `../solutions` passes 6/6), `node --check` on `exercises.html` (`rc=0`), and `exercises.zip` parity verified.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Reworded P4 so the inline code tuple does not overflow the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.
- Removed the unexplained "(W4)" after the $k$-anonymity definition; capitalized the subsection title "Accountable engineering"; placed the $k$-anonymity caution after the figure it refers to, which also removes the 256pt gap on page 5.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.
