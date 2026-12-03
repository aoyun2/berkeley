# Final Exam Review — Case Study Prompts & Self-Review Criteria

## Case Study 1: Course Surveys (`datasets/course_surveys.csv`, n = 60)
- **Q1.1:** Is `student_id` (1001–1060) numerical or nominal categorical, and what happens if you run `mean(student_id)`?
  - *Self-review:* Nominal categorical. Averaging `student_id` produces `1030.5`, which has no substantive meaning.
- **Q1.2:** Distinguish the joint proportion `13/60` (`0.217`), conditional proportion `13/30` (`0.433`), and conditional proportion `13/38` (`0.342`).
  - *Self-review:* `13/60` is the share of all students who are both Morning and attended OH; `13/30` conditions on Morning section; `13/38` conditions on OH attendees.
- **Tasks `f1a`, `f1b`:** Filter `study_hours >= 6`, group by `major`, compute section OH rates, and compute joint/conditional/marginal proportions.

## Case Study 2: Battery Lot (`datasets/battery_lot.csv`, n = 40)
- **Q2.1:** Why does `sample(3:18, 1)` fail to simulate the sum of three fair 6-sided dice?
  - *Self-review:* Sums 3–18 are not equally likely (e.g., 10 has 27 ways while 3 has 1 way); `sample(3:18, 1)` draws uniformly. Correct simulation draws 3 independent dice with `replace = TRUE`.
- **Q2.2:** Why do we take the 2.5th and 97.5th percentiles for a 95% bootstrap CI, and where does the bootstrap distribution center?
  - *Self-review:* Centering 95% leaves 2.5% in each tail; the bootstrap distribution centers at the sample mean (`18.514`), not the unknown population mean.
- **Tasks `f2a`, `f2b`:** Compare `dbinom` vs `dhyper`, simulate 3-dice sums, construct a 95% percentile bootstrap CI, and run a two-sided permutation test (`obs_diff = 3.943`, two-sided `p ~ 0.012`).

## Case Study 3: Housing Prediction (`datasets/housing_predict.csv`, n = 80)
- **Q3.1:** If you start with an 80%/20% train/test split via `slice_sample(replace = FALSE)` and double the test set, what share remains for training?
  - *Self-review:* Doubling the 20% test set to 40% leaves 60% (`n = 48`) for training.
- **Q3.2:** Why is lower MSE better, what are MSE units, and what does a residual of `-25` mean?
  - *Self-review:* MSE measures average squared error in squared `$k` units (`($1,000)^2`); lower MSE indicates closer predictions. A residual `obs - pred = -25` means actual price was `$25k` below prediction.
- **Tasks `f3a`, `f3b`:** Perform a 60/40 split, compare linear vs degree-14 polynomial train/test MSEs, compute `obs - pred`, and compute confusion-matrix misclassification, precision, and recall.

## Case Study 4: Tutoring Program (`datasets/tutoring_obs.csv`, n = 64)
- **Q4.1:** Naive post-score difference is `-2.45`, yet matching gives `+4.55`. What caused the reversal, and which assumption fails above `pre_score = 75.8`?
  - *Self-review:* Simpson's reversal driven by lower-scoring, harder-working students self-selecting into tutoring while 12 top controls (`pre_score` 86–97) lie outside common support (positivity failure).
- **Q4.2:** Why does adding `post_study_hours` shrink the estimated program effect from `+4.29` to `+0.51`?
  - *Self-review:* `post_study_hours` is a post-treatment mediator (`program -> post_study_hours -> post_score`); conditioning on it blocks the indirect causal pathway.
- **Tasks `f4a`, `f4b`:** Compute pre/post SMDs, 1-to-1 nearest-neighbor matching (`|SMD| < 0.1`), and independent common-support vs mediator comparison.
