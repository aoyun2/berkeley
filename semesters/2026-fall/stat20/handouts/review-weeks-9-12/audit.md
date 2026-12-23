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

## Merge, course-alignment, and exercises pass (2026-12-11)

- **Merge conflicts resolved.** `handout.tex` (3 hunks): the two definitions-block hunks are kept at Aaron's local wording, which is what `scripts/terms_data/stat20.py` generates (the lead regenerates that block); the four-step test now states $H_0$ as an equality of population parameters, never of statistics. `exercises.html` (7 hunks): local version kept (no stale code-guide section, Case 6 "Hiring Screening Tradeoff", course-R metrics); Q2.2 takes the clearer wording. `grep '^<<<<<<<\|^=======\|^>>>>>>>'` prints nothing.
- **Course alignment (stat20.berkeley.edu/fall-2026, notes and tutorials fetched and grepped).** Null hypothesis, alternative, test statistic and $p$-value now defined in the Hypothesis tests section with the course's own definitions (a description of the chance process that generated the data; parameters, never statistics; rejection when the $p$-value is less than $\alpha$). Student-facing R limited to course calls: Workflow C and T1 use the `infer` percentile pipeline (no `quantile`, `sample.int`, `x[!is.na(x)]`, `residuals()`, `coef()`, `optimize()`, `glimpse()`, `geom_vline()`); classifier metrics use the logistic tutorial's `summarize(TP = sum(...))` then `mutate()` pattern. Added cautions for the two test-$R^2$ baselines (overfitting tutorial: test mean; prediction extra practice: training mean) and for `p_hat >= .5` (notes, tutorial) vs `p_hat > 0.5` (extra practice).
- **Teaching structure.** Each of the six sections opens with a Motivation box (bootstrap of five penguins, yawning experiment, five-toss test, four-point least squares, degree-9 overfit, spam filter), resolved by `\qlink` at the step that answers it. Added the derivation that the best constant prediction is the mean, an idea box for the baseline prediction error, the mechanism behind shuffling under the null, a significance-level definition, the "what a $p$-value is not" list as items, and a non-restating caution on power vs $1-\alpha$. Removed "(Notes)" and "(Packet N, ...)" tags.
- **Solutions.** P4 and P5 keys answered different problems from the handout (alpha 0.05 / n = 10, and a die); rewritten for the stated problems (n = 8, size 9/256 = 0.0352, power 0.3671; chi-squared 5.25). C1 predictions corrected to 228.72, 319.06, 392.46. P9(c) boundary corrected to 6 <= x < 7. T1 rewritten in `infer`. Verified in Python (scipy): permutation tail 0.5128, W3 0.02450, W4 1.74e-8, P3 list, max-inclusion 0.672/0.634/0.651, coin p-values 0.00158/0.00173.
- **Exercises (`exercises.html`, `exercises/`, `solutions/solutions.R`, `exercises.zip`).** Prompts are one short sentence asking one thing and do not name the result. Fixed c2a (the reference solution `speed_mph + poly(speed_mph, 2)` gave an NA coefficient and failed its own check; now `poly(speed_mph, 2) + wet_road`). c4b uses the `infer` bootstrap; c5a predicts two applicants' callback probabilities (the odds-ratio task is outside the course); c5b/c6 use the course confusion-matrix pipeline; R^2 via `glance() |> select(r.squared)`. The browser prelude adds documented stand-ins for `glance`, `specify`, `generate(type = "bootstrap")`, `calculate`, `get_ci`; with seeds 20 and 7 they reproduce `infer` 1.1.0 exactly (37.05792, 39.81708). `exercises.R`, `solutions.R`, and `tests.R` regenerated from the page's starters, solutions and checks.
- **Tests.** `Rscript tests.R ../solutions/solutions.R`: 11/11 ok (R 4.3, infer 1.1.0, broom). `Rscript tests.R exercises.R`: 11/11 fail cleanly on blanks. Misconception variants rejected: duplicated speed term (c2a), log-odds instead of `type = "response"` (c5a), cutoff 0.5 (c6), `sum` instead of `mean` in RMSE (c1b), median instead of mean (c4b), precision/recall swapped (c5b). Playwright (Chromium, served by `python3 -m http.server`): WebR ready; starter run reports error; all 11 reference solutions "checked: ok" (11 / 11); edit after pass clears the status; wrong c6 and c2a give the check messages; syntax error reports error; Reset restores the starter; reload keeps an edit; no horizontal overflow at 1280/768/390 px; dark mode rendered; no page errors.
- **Build.** `python3 -B scripts/ink_figures.py` on `handout.tex`; `solutions.tex` built twice with pdflatex (6 pages, 0 overfull). All pages rendered at 60-80 dpi and inspected.
- **Unresolved.** `scripts/terms_data/stat20.py` still says "significant when $p \le \alpha$" and defines $H_0$ as "the claim being tested"; the Fall 2026 notes reject when the $p$-value is $< \alpha$ and define $H_0$ as a description of the chance process that generated the data. The data file needs that change before the next `terms.py` run.

## Motivation boxes and solutions to the reference style (2026-12-11)

- Every Motivation box is now one to three sentences stating the need (Aaron's ruling, 2026-12-11; `standards/reference-style.md` 7.3). The numbers, cases and questions that were in the boxes now open the section body, and the `\qlink` back to each box sits where the section meets the need.
- Headings with a colon or clause renamed to topic names (where present). Bold-label list items in solutions (and the bootstrap edge-case list in review-weeks-9-12) became plain sentences; em dashes removed.
- The body prose outside the boxes was not rewritten in this pass; its "we" rate is about 1 per 1000 words, well below the Stat 20 notes' 7–30, which a later pass should raise.
- `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings. Solutions numbers spot-checked in Python (permutation null list, $2\binom{16}{6}/\binom{20}{10} = 0.0867$, SMDs $0.866$ and $0.387$).

## 2026-12-12 rewrite to the reference dossier (Stat 20 notes)

- Rewrote the 5 Motivation boxes not already in form (penguins, yawning/resume experiments, two error costs, flexible models, spam/patient classification).
- Run-in label "Three consequences." -> "Consequences for bootstrap intervals."; the spam-filter opening no longer withholds the answer ("Is 9.56% good?" removed).
- Voice and questions added (bootstrap motivation question, resampling reasons, degree-9 polynomial, power vs 1 - alpha).
- Hints: kept only on W2 and W3 (exact permutation and hypergeometric tails); removed W1, W4-W7.
- Rates handout: before we 2.0, you 0.5, q 1.9; after we 7.4, you 3.2, q 2.6, mean 17.9, 16% short (run-in labels and math lead-ins). Solutions: before we 0.0, you 0.0; after we 11.8, you 2.9.
- Verified: baseline example (test 1,2,3, training mean 3: 5/3 vs 2/3, R^2 0 vs -1.5); Chinstrap SE 0.021, interval [0.156, 0.240].

Commands: `python -B scripts/check_prose.py` on each changed .tex (rates below), `python -B scripts/check_handout.py <folder>`, `python -B scripts/terms.py --check` (0 findings), `python -B scripts/check_finals.py`, builds with `bash /tmp/wt/build.sh`. Unverified: rates are measured by check_prose's heuristic, which drops prose after an escaped `\$` and counts run-in labels and display lead-ins as short sentences; the short-sentence and mean-length figures that sit outside dossier 7.7 come from those labels, "Answer: X." lines in solutions, and math lead-ins. Solutions have 0 questions by design (answers, not prose).
- Later rulings applied the same day: every Motivation box rewritten again as one to three sentences of plain everyday words (no notation, code, numbers or terms the section defines); metaphors and metonyms replaced with the literal statement (e.g. "packs every probability" -> "shows every probability", "stand-in" -> "substitute", "explain away" -> "account for", "the test asks" -> "with a test we can check", "by hand" -> "with pencil and paper" / "without a computer").
- History added to the least-squares Motivation box: Legendre published least squares in 1805 in his work on comet orbits (Nouvelles methodes pour la determination des orbites des cometes).
- Final measured rates after all rulings: we 7.6, you 3.2, questions 2.4 per 1000 (2.5 target; within the dossier's noted 20% measurement noise), mean 18.0, 16% short (run-in labels and math lead-ins). check_handout 0 findings; check_finals passes.

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. The terse stubs (C1-C5, P1-P11, T3-T10) expanded into full sentences with every intermediate value; P1 bootstrap distribution in a table; part labels removed where the statement has none (P2, P6, P9, P10, P11, T12); T10 display split to fix an overfull box. All numbers re-run in python3. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Section openings rewritten from the concrete case of each section (five penguins, the yawning experiment, five tosses, comet orbits, degree 9 against a line, the spam filter). Content, theorems, proofs, figures and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
