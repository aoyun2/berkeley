# Week 15 Exercises — Observational Studies, Matching, Sensitivity & Impromptu Science (STAT 20)

All three datasets in `data/` (`clinic_observational.csv`, `mentorship_match.csv`, `study_habits_obs.csv`) are simulated teaching datasets created for this packet.

## Browser vs. Local Runtime
- `exercises.html` uses WebR with a custom documented subset of tidy verbs (`filter`, `mutate`, `group_by`, `summarize`, `arrange`, `select`, `count`, `pull`, `|>`, `%>%`) plus base R `lm()`, not full `dplyr` or `MatchIt`.
- Local execution uses `library(tidyverse)`:

    Rscript tests.R exercises.R
    Rscript tests.R ../solutions/solutions.R

See `PROMPTS.md` for all conceptual questions, expected console outputs, and self-review criteria (kept synchronized with `exercises.html`).
