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

## Canonical Notation

| Concept | Canonical LaTeX / Code | Avoid |
| --- | --- | --- |
| Inline R code | `\cd{...}` for identifiers; `\rcd@...@` for highlighted R expressions | splitting `snake_case` across lines |
| Pipe operator | `|>` (noting legacy `%>%`) | mixing both in the same snippet |
| Population parameters | `\mu`, `p`, `\sigma`, `\beta_0, \beta_1` | using `\bar x` for a population mean |
| Sample statistics & fits | `\bar x`, `\hat p`, `s`, `b_0, b_1` (or `\hat b_0, \hat b_1`), `\hat y`, residual `e_i = y_i - \hat y_i` | reversing residual sign (`\hat y_i - y_i`) |
| Probability & spread | `\mathbb{P}(\cdot)`, `\mathbb{E}[\cdot]`, `\mathrm{Var}(\cdot)`, `\mathrm{SD}(\cdot)`, `\mathrm{SE}(\cdot)` | `P()`, `E()` in italics |
| Causal inference | `Y_i(0), Y_i(1)` (or `Y_{c,i}, Y_{t,i}`), treatment `X \in \{0,1\}`, `\mathrm{ATE}`, `\mathrm{SMD}` | reusing `T` for both treatment and test statistic |
