# Final Exam Review Exercises (STAT 20)

All six datasets in `datasets/` (`course_surveys.csv`, `warranty_pmf.csv`, `battery_pairs.csv`, `battery_lot.csv`, `housing_predict.csv`, `tutoring_obs.csv`) are simulated teaching datasets created deterministically for this packet.

## Browser vs. Local Runtime
- `exercises.html` runs 12 live-checked tasks (`1a`–`1c`, `2a`–`2b`, `3a`–`3b`, `4a`–`4c`, `5a`–`5b`) across 5 case studies in the browser via WebR using a documented custom subset of tidy-like verbs (`filter`, `mutate`, `group_by`, `summarize`/`summarise`, `arrange`, `desc`, `select`, `count`, `pull`, `slice_head`, `slice_sample`, `|>`, `%>%`) plus base R (`lm`, `glm`, `predict`, `sample`, `replicate`, `quantile`, `sd`, `var`, `dbinom`, `pbinom`, `dhyper`, `which.min`). This subset is a teaching helper, not a full replacement for `dplyr` or `infer`.
- Local execution uses `library(tidyverse)`:

    Rscript tests.R practice.R
Download the separate R answer file from the course page when you are ready to check it. Save it alongside practice.R, then run:

    Rscript tests.R solutions.R

## Cell Dependencies
- Tasks `4b` and `4c` depend on `train_df`, `test_df`, `m_lin`, `test_mse_lin`, and `p_test` created in `4a` (and `4b`).
- Task `5b` depends on `tut_cs` and `matched_att` created in `5a`.
- All other tasks execute independently in a clean or loaded session.

See `PROMPTS.md` for all conceptual questions, expected summary outputs, and self-review criteria (synchronized with `exercises.html`).
