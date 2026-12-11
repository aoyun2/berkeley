# Packet Audit: STAT 20 Weeks 9--12 Review (`review-weeks-9-12`)

- **Scope:** `handout.tex`, `exercises.html`, `exercises/{README.md,PROMPTS.md,exercises.R,tests.R,data/*.csv}`, `solutions/solutions.R`, `exercises.zip`.
- **Datasets:** All eight datasets (`icecream`, `new_icecream`, `driving`, `new_driving`, `cars_train`, `cars_test`, `penguins_sample`, `resumes`) are simulated teaching tables.
- **Objectives:** Evaluate out-of-sample OLS RMSE (`c1a`--`c2b`), accurately interpret training vs held-out error (`train_over = 0.415`, `int_test = 0.913`, `over_test = 0.953`) in `c3a`/`c3b`/`Q3.2`, construct replacement percentile bootstrap CIs (`c4a`/`c4b`), fit/evaluate logistic models (`c5a`/`c5b`), and choose a recall-constrained cutoff (`c6`).
- **Acceptance Record (2026-11-23):**
  - Runtime: Node `webr 0.6.1` (R `4.6.0`).
  - Starter checks: 11/11 fail cleanly (including newly restored blanks in `c3a`, `c5a`, and transfer `c6`). Reference solutions: 11/11 pass behavioral checks (`CHECKS`).
  - Misconceptions: `replace = FALSE` degenerate bootstrap in `c4b` and `th_c6 <- 0.5` failing `recall >= 0.85` in `c6` rejected.
  - Parity & JS: Exact ZIP-to-HTML starter/solution/CSV parity verified; JS syntax checked via `node --check`.
  - Limits: Live browser DOM/CDN/localStorage interaction and native local `Rscript` with `tidyverse` `not tested`.

## Revision 2026-11-25/26 (sweep: teach every procedure, revisit, meta commentary, proofs of facts used)
- Method boxes (new): bootstrap percentile interval (simulation and exact binomial), the four-step hypothesis test (converted from a list), exact permutation p-value for a difference in proportions, point-null tests for a proportion and for category counts, size and power of a test with a discrete statistic (with a six-toss worked example), least-squares line by hand, evaluating a model on held-out data, logistic prediction and classification, classifier metrics from a confusion matrix.
- Revisits added for the five question boxes that had none (hypothesis tests, Type I/II, least squares, overfitting, logistic regression).
- Proofs added: least-squares formulas (best constant is the mean, intercept, slope by completing the square, residuals sum to 0; previously only an idea box); 0 <= training R^2 <= 1, R^2 = r^2 for one feature, adding features never lowers training R^2; chi-squared = z^2 for two categories; p-hat >= 0.5 iff h >= 0; the hypergeometric formula for the permutation distribution; the miss probability of the sample maximum. New final section "Proofs of the facts used" proves W1-W5 (complements, binomial coefficient, binomial formula, linearity, Var identity, Var(aX), E(XY) and Var(X+Y) for independent variables, mean of n draws and its SE, SE of a proportion, unbiasedness of an SRS mean). The normal approximation (central limit theorem) is not proved; instead every normal-based p-value is accompanied by the exact binomial value (coin example: 0.0016 normal, 0.0017 exact), and W4 says so.
- Type I error statement made precise (size of the rejection region). The vague "constant test" and "sample SE formula" wordings fixed; inline computations moved to displays.
- Figures: gray labels (black!55/60/75/80) made black; the baseline line in the OLS figure is now bold dotted dark gray; negative residual labels moved off the stems (label-on-line finding); captions shortened.
- Pages: handout 14 -> 18. `check_handout.py`: 0 findings. `solutions.pdf` has no source and was not changed; exercises unchanged.

## December 4 packet verification

The exam-style exercises now start on separate lines. P8 states that the prediction target and all training observations share a distribution. P5 supplies the null model for the die. The coding prompt asks the reader to select the cutoff before checking its value. Fitting the logistic model independently on resumes.csv recovers 19, 16 and 13 of the 21 callbacks at thresholds 0.3, 0.5 and 0.7. The first threshold is the only one with recall at least 0.85.

## Revision 2026-12-05 (Full revision sweep + solutions.tex + layout/figure fixes)
- Authored `solutions.tex` covering every problem (`W1`--`W7`, `C1`--`C5`, `P1`--`P11`, `T1`--`T12`) with complete numerical steps and code, and compiled two-pass `pdflatex`.
- Replaced forced `qbox`/`\revisit` wrappers with direct motivating prose and concrete worked takeaways, switched `inkblue` stipple regions under curve regions to neutral `inkslate`, bumped PGFPlots axis/tick line widths (`0.52pt`/`0.45pt`), and fixed page breaks across Sections 3, 5, 6, and 8.
- Verified `exercises.html` module JS (`node --check` RC=0), `exercises.zip` archive parity, and `check_handout.py` (`0 findings`).

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Bootstrap workflows A-C in separate listings; second R-function table is a longtable; timed set T1-T12 may break between items; long code calls displayed.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Removed packet numbers, "exam-style", "timed" and "Wrong by design" from headings.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Title notes and the null hypothesis (2026-12-10)

- Removed the parenthetical notes tags from the three section titles. The null hypothesis is the claim being tested. `python -B scripts/terms.py` rewrote the definitions block to match.
- Rebuilt with `python -B scripts/ink_figures.py` (6 inked figures, 3774 KB).
