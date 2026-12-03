# Course Profile: STAT 20 (Fall 2026)

- **Term:** Fall 2026
- **Course:** STAT 20 — Introduction to Probability and Statistics
- **Runtimes & Libraries:**
  - Local execution: R with `library(tidyverse)` (scripts in `exercises/` and `solutions/`).
  - Browser execution: `webr` (`webr.r-wasm.org`) preloading a documented custom subset of tidy-like verbs (`filter`, `mutate`, `group_by`, `summarize`/`summarise`, `arrange`, `select`, `count`, `pull`, `slice_head`, `slice_sample`, `|>`, `%>%`) plus base `lm`, `glm`, `predict`, `sample`, `replicate`, `quantile`. This subset is a teaching helper, not a full replacement for `dplyr` or `infer`.
- **Datasets:** All embedded tables and CSVs in `exercises/data/` are simulated teaching datasets created specifically for these packets.
- **Covered Packets:**
  - `2026-11-16-causation-experiments` (Simpson's paradox, randomization balance, permutation testing, difference-in-differences, independent transfer)
  - `review-weeks-9-12` (OLS, nonlinearity, interaction vs high-degree regression, percentile bootstrap, logistic regression, threshold selection transfer)
  - `2026-11-30-observational-studies-impromptu-science` (conditional exchangeability, positivity/common support, stratification vs 1-to-1 matching, SMDs and Love plots, mediator/collider bias, omitted-confounder sensitivity, 4-question Impromptu Science critique)

## Publication Settings
`publish_solutions: true` (authorized by Aaron on 2026-12-03 for STAT 20 finals prep, Final Review packet, hands-on implementation exercises, and Mock Finals on the course site).

- **Observed existing state:** `semesters/2026-fall/stat20/index.html` links Weeks 13 and 15, Quiz 4 Review, and Final Exam Prep (`handout.pdf`, `solutions.pdf`, `exercises.html`, `exercises.zip`, plus Mock Finals 1--2 and official past final PDFs); self-review solutions inside `exercises.html` remain gated behind explicit `<details>` disclosures (`Show solution`).
