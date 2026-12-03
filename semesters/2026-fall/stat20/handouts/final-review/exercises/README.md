# Final Exam Review Exercises (STAT 20)

All four datasets in `datasets/` (`course_surveys.csv`, `battery_lot.csv`, `housing_predict.csv`, `tutoring_obs.csv`) are simulated teaching datasets created for this packet.

## Browser vs. Local Runtime
- `exercises.html` runs in the browser via WebR with a documented subset of tidy verbs (`filter`, `mutate`, `group_by`, `summarize`, `arrange`, `select`, `count`, `pull`, `slice_head`, `slice_sample`, `|>`, `%>%`) plus base R (`lm`, `glm`, `predict`, `sample`, `replicate`, `quantile`, `dbinom`, `dhyper`).
- Local execution uses `library(tidyverse)`:

    Rscript tests.R practice.R
    Rscript tests.R ../solutions/solutions.R

See `PROMPTS.md` for all conceptual questions, expected summary outputs, and self-review criteria (kept synchronized with `exercises.html`).
