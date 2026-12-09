# STAT 20 final review, December 4, 2026

## Coverage

The cumulative packet covers data summaries, probability, statistical inference, prediction, and causation. It includes five worked cases, 16 practice problems, and 12 R tasks using six simulated datasets. Each of the three practice finals contains 45 multiple-choice questions and five written questions. They are practice papers. Their scores and question counts describe those papers.

## Checks

- Recomputed P8 from the binomial probability of 34 or fewer successes in 50 trials with success probability 0.8. Doubling that tail gives 0.06160685. The written question specifies the tail rule.
- Checked the prediction and causation explanations against their question wording. In particular, the cutoff in a regression discontinuity design must have comparable units just above and below it. Balance checks apply to measured covariates. The matched estimate describes treated units with support.
- Compared the 10 archived starter, test, prompt, and data files with the exercise directory. The course page links the R answers separately.
- Parsed the browser script with `node --check`. On the live WebR page, an unfinished starter failed. All 12 reference solutions passed in order. Resetting the 12 editors returned the page to 0/12. Desktop Rscript was unavailable. To run the local checks, open the extracted exercises directory and use `Rscript tests.R practice.R`. To check the downloaded answer file in the same directory, use `Rscript tests.R solutions.R`.

## December 4 packet verification

The claims example on page 1 now uses the same office-hours data for a sample summary, a population generalization, and a causal claim. The inference section distinguishes a nominal significance level from an actual false-positive probability. The regression example identifies the reference group from the printed coefficient names. The three mock papers state the factor ordering used in their questions. The downloadable tutoring exercise now asks for the estimate and its interpretation before giving any numerical check.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Subtitle states the content only.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Long `quantile`, pipeline and `sample` calls displayed on their own lines; Needspace before the hypothesis-testing heading.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.

- Semester check (2026-12-09, after the layout pass): `python -B scripts/verify_all.py semesters/2026-fall` reported "132 packets checked, 0 findings"; `scripts/check_finals.py` passed.


## Content-only pass (2026-12-09)

- Title "Final Review"; removed the past-final advice paragraph; vignettes headed "Problem." with no section numbers; "Cumulative problems". Mock finals 1--3: titles "STAT 20 --- Mock Final N", removed the permitted-aid row, device rules, partial-credit and "Boss" sentences. Exercise page and README reworded; zip rebuilt.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Semester check after the content-only pass: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`.
