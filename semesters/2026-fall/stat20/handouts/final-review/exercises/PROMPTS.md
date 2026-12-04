# Final Exam Review — Case Study Prompts & Self-Review Criteria

## Case Study 1: Course Surveys (`datasets/course_surveys.csv`, n = 60)
- **Q1.1:** Is `student_id` (1001–1060) numerical or nominal categorical, and why is `mean(student_id) = 1030.5` meaningless?
  - *Self-review:* Nominal categorical. Digits act purely as labels with no quantitative magnitude or spacing.
- **Q1.2:** Contrast the joint proportion `13/60` (`0.217`), conditional proportion `13/30` (`0.433`), and conditional proportion `13/38` (`0.342`).
  - *Self-review:* `13/60` divides by all 60 students; `13/30` conditions on the 30 Morning students; `13/38` conditions on the 38 OH attendees.
- **Tasks `1a`, `1b`, `1c`:** Filter/group/summarize + `arrange(desc(...))`, compute joint/conditional/marginal proportions and major OH rates, and debug an unpiped/quoted/`group_by`-omitted snippet.

## Case Study 2: Warranty Payouts & Sensor Crate (`datasets/warranty_pmf.csv`, 5 support points)
- **Q2.1:** Why does `sample(3:18, size = 1)` fail to simulate the sum of three fair 6-sided dice, and why does `sample(1:6, size = 10)` error?
  - *Self-review:* Sums 3–18 are not equally likely (`10` has 27 outcomes vs `1` for `3`), and drawing 10 items without replacement from 6 tickets is impossible; use `sum(sample(1:6, size = 3, replace = TRUE))`.
- **Q2.2:** On a discrete step-function CDF, what is $P(X = 10)$ when $10$ lies on a flat segment, and how do $E(aX+b)$ and $\mathrm{SD}(aX+b)$ scale when $a = -3$?
  - *Self-review:* Flat CDF segments have zero jump, so $P(X = 10) = 0$. For $Y = -3X + 25$, $E(Y) = -3E(X) + 25 = 4$ and $\mathrm{SD}(Y) = |-3|\mathrm{SD}(X) \approx 88.79 > 0$.
- **Tasks `2a`, `2b`:** Compare `dbinom`, `dhyper`, `1 - pbinom(7, ...)`, and 3-dice simulation; evaluate discrete CDF/PMF moments and linear transformation $Y = -3X + 25$.

## Case Study 3: Battery Testing (`datasets/battery_pairs.csv`, n = 30; `datasets/battery_lot.csv`, n = 40)
- **Q3.1:** Why must a paired bootstrap resample entire rows `(hrs_cool, hrs_warm)` rather than resampling `hrs_cool` and `hrs_warm` independently?
  - *Self-review:* The two measurements share a strong within-cell correlation ($r \approx 0.95$); breaking pairs ignores within-cell pairing and inflates the SE from $\approx 0.25$ to $\approx 1.13$.
- **Q3.2:** Which quantiles form a 95% bootstrap percentile CI, where does the bootstrap distribution center, and how do one-sided and two-sided permutation $p$-values relate?
  - *Self-review:* Use the 2.5th and 97.5th percentiles (`c(0.025, 0.975)`); bootstrap centers at the observed sample statistic, not the population parameter; when `obs_diff > 0`, `perm_p_two = min(1, 2 * mean(perm_diffs >= obs_diff))`.
- **Tasks `3a`, `3b`:** Paired 95% bootstrap percentile CI (`c(0.025, 0.975)`) and permutation null distribution with one-sided/two-sided $p$-values.

## Case Study 4: Housing Prediction (`datasets/housing_predict.csv`, n = 80)
- **Q4.1:** Why must `slice_sample()` use `replace = FALSE` for a 70/30 train/test split ($56$/$24$), and what does a residual of `-25` mean?
  - *Self-review:* `replace = FALSE` prevents duplicate training rows and train/test leakage. Residuals are always `obs - pred`, so `-25` means actual price was `$25k` below prediction.
- **Q4.2:** Why does $R^2$ stay invariant when USD prices are converted to EUR (`0.92 * price_k`), and how does raising logistic cutoff $\tau$ from $0.5$ to $0.7$ affect precision and recall?
  - *Self-review:* Both model MSE and baseline MSE scale by $0.92^2$, which cancels in $R^2 = 1 - \mathrm{MSE}/\mathrm{MSE}_{\text{base}}$. Raising $\tau$ makes positive predictions stricter, lowering recall (more false negatives) while typically maintaining or raising precision.
- **Tasks `4a`, `4b`, `4c`:** Deterministic 70/30 split + overfitting MSE comparison, logistic regression confusion-matrix metrics (`accuracy`, `misclass`, `precision`, `recall`), and held-out $R^2$ unit invariance + $\tau = 0.7$ trade-off.

## Case Study 5: Tutoring Program (`datasets/tutoring_obs.csv`, n = 64)
- **Q5.1:** Which causal assumption fails above `pre_score = 75.8`, and why check balance with $|\mathrm{SMD}| < 0.1$ rather than $t$-test $p$-values?
  - *Self-review:* Positivity (common support) fails because 13 controls have `pre_score > 75.8` with zero treated peers. Dropping unmatched controls shrinks $n$, inflating $p$-values even when large imbalance remains; $|\mathrm{SMD}| < 0.1$ measures balance directly.
- **Q5.2 (Self-Review Interpretation, 5b):** Contrast `tut_cs_est` ($\approx +4.29$) with the naive difference ($-2.45$) and mediator-adjusted estimate ($+0.51$), and interpret `gamma_star` ($\approx 14.15$) when $\Delta p = 0.30$.
  - *Self-review:* Naive $-2.45$ suffers from Simpson's reversal and non-overlap; `tut_med_trap = +0.51` blocks the causal pathway through post-treatment `post_study_hours`. An unmeasured binary confounder with a $0.30$ prevalence gap would need an outcome effect exceeding $14.15$ points to completely explain away `matched_att = +4.245`.
- **Tasks `5a`, `5b`:** Common-support filter + pooled SMD check + 1-to-1 matching (`which.min`), and independent mediator-bias + omitted-confounder sensitivity transfer.
