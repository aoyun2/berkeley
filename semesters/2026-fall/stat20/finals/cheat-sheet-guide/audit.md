# Packet audit: cheat-sheet-guide

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Content-only pass (2026-12-09)

- Title "Formula Sheet" with a content subtitle; removed the sheet rules and side markers.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Plain-language rewrite (2026-12-10)

- Coverage checked against the two official past finals (Fall 2025, Spring 2026; one two-sided 8.5x11 sheet, no calculator). Added what those exams use and the sheet lacked: choosing a plot from variable types and what `aes()`, `labs()`, `annotate()`, `geom_col()` vs `geom_bar()` do; `slice()` and filter-before-select; counting outcomes and conditional probability by counting (three-dice example); P(A and B) <= P(A) <= P(A or B); failures-before-first-success geometric variant; R `d`/`p`/`r` functions for binomial and hypergeometric (`dhyper(x = k, m = G, n = N - G, k = n)`); adding a constant leaves SD unchanged; long-run cumulative proportions; 68-95-99.7 tail areas; 95% intervals for a mean and a proportion; simulating under H0 with a box or coin; effect of raising alpha; valid bootstrap resamples keep rows whole; parallel lines and reference level for a categorical predictor, logical predictors, units of RSS vs R^2; regression vs classification; correlation sign; natural experiment; before-after estimate; confounder definition; matched row count.
- Vocabulary: Stat 20's own claim names (Summarization, Generalization, Prediction, Causal claim) defined in plain sentences; hypergeometric written with G (number of success tickets) as on the exams; potential outcomes Y_i(1), Y_i(0) with the course's Y_{t,i}, Y_{c,i}; SMD with the course's bar Z_t, bar Z_c, hat sigma^2.
- Removed jargon or invented terms: "variable taxonomy", "sharp Frechet bounds", "right-continuous step function"/"support point", "Monte Carlo tail noise", "Normal-theory", "estimand", "backdoor path", "OLS", "majority-class baseline", "MCR"/"PPV"/"TPR"/"TNR", "roster baselines", "negative-control outcome", "positivity gaps", "absorbed into b_0", "counterfactual world"; contingency-table dot notation replaced by word formulas.
- Every symbol defined at first use (unit, variable, event, A^c, union/intersection, binomial coefficient, SE, SRS, CLT, z*, O_j/E_j/p_j, RSS/TSS, eta and odds, TP/FP/FN/TN, X_i, ATE/ATT, Z, U, gamma, Delta_p, IQR).
- Added links to the restated results in the weekly packets (claim types, linearity of expectation, bootstrap, overfitting, potential outcomes, ATE, unbiased RCT estimate, difference in differences, SMD, exchangeability and positivity, omitted confounder bias).
- Cautions show the failing case (the 44 numerator; three-dice totals 1/216 vs 27/216; balance p-value after dropping controls). Long bullets split; the two identification conditions are a numbered list.
- Checks: pdflatex twice (TEXINPUTS=.:../../../../../templates//:), 0 overfull boxes, 10 pages; `python3 -B scripts/check_handout.py` 0 findings; `python3 -B scripts/verify_all.py` on this packet: 0 findings for this packet (the 6 reported are terms-block-stale in other courses' packets). All pages rendered at 80 dpi and inspected. `scripts/check_finals.py` stops with "Unexpected paper count" (a repository-wide finals count, unrelated to this packet).

## Merge and course-R pass (2026-12-11)

- Resolved both conflict hunks in `handout.tex` to the local version (the infer `get_p_value()` call and the course's `slice_sample`/`seq`/`slice` train-test split); the other side used `row_number()` and `anti_join()`, which the Fall 2026 notes do not use.
- Course R only: `!is.na()` replaced by `drop_na()`; the base-R `replicate`/`quantile` bootstrap replaced by the `infer` pipeline ending in `get_ci(level = 0.95, type = "percentile")`; the undefined `obs_stat` is now computed with `specify()` and `calculate()` before `get_p_value()`.
- Built twice with pdflatex: 10 pages, 0 overfull boxes, no errors.
