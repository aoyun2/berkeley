# Course Profile: STAT 20 (Fall 2026)

- **Term:** Fall 2026
- **Course:** STAT 20 — Introduction to Probability and Statistics
- **Runtimes & Libraries:**
  - Local execution: R with `library(tidyverse)` (scripts in `exercises/` and `solutions/`).
  - Browser execution: `webr` (`webr.r-wasm.org`) preloading a documented custom subset of tidy-like verbs (`filter`, `mutate`, `group_by`, `summarize`/`summarise`, `arrange`, `select`, `count`, `pull`, `slice_head`, `slice_sample`, `|>`, `%>%`) plus base `lm`, `glm`, `predict`, `sample`, `replicate`, `quantile`. This subset is a teaching helper, not a full replacement for `dplyr` or `infer`.
- **Course R only (strict).** Student-facing code uses only functions and pipeline shapes printed in the Fall 2026 notes and extra practice at `https://stat20.berkeley.edu/fall-2026/`. Exercises are taken from those pages. See programming-exercise-standard.md, STAT 20. In particular: `mutate`/`summarize` for MSE, RMSE, and \(R^2\), `ifelse(p_hat > 0.5, 1, 0)` for a class label, `predict(model, newdata = test)`, `poly(X, degree)` inside the formula, `specify`/`hypothesize`/`generate`/`calculate`/`get_p_value`/`get_ci` for a bootstrap or a permutation test, and `Match()` where the matching tutorial uses it. A code task is one editor: fixed lines are locked, typing regions that would only be separated by blank space are one region, and the editor highlights R and indents on Enter. `scripts/check_handout.py` reports `stat20-course-r` when student-facing R breaks this.
- **Datasets:** the final-review exercise page (`exercises.html`, built by `scripts/exercise_pages/build_stat20_final.py` from `stat20_final_problems.py`) uses simulated datasets built by its setup code (commuters, delivery orders, coffee tasters, clinic waits, a bootcamp experiment, rehab gains, apartments, churn, a two-severity clinic, a wellness program), following the scenarios of the final-review practice problems. The other embedded tables and CSVs are simulated teaching datasets created for these packets.
- **Covered Packets:**
  - `2026-11-16-causation-experiments` (Simpson's paradox, randomization balance, permutation testing, difference-in-differences, independent transfer)
  - `review-weeks-9-12` (OLS, nonlinearity, interaction vs high-degree regression, percentile bootstrap, logistic regression, threshold selection transfer)
  - `2026-11-30-observational-studies-impromptu-science` (conditional exchangeability, positivity/common support, stratification vs 1-to-1 matching, SMDs and Love plots, mediator/collider bias, omitted-confounder sensitivity, 4-question Impromptu Science critique)

## Publication Settings
`publish_solutions: true` (authorized by Aaron on 2026-12-03 for STAT 20 finals prep, Final Review packet, hands-on implementation exercises, and Mock Finals on the course site).

- **Observed existing state:** `semesters/2026-fall/stat20/index.html` links Weeks 13 and 15, Quiz 4 Review, and Final Exam Prep (`handout.pdf`, `solutions.pdf`, `exercises.html`, `exercises.zip`). The final-review table lists the official Fall 2025 and Spring 2026 finals (`finals/fa25-final`, `finals/sp26-final`, copied from the Fall 2026 extras page) and the original practice finals (`finals/practice-final-1`, `finals/practice-final-2`) in one table, all opened in the site viewer. Self-review solutions inside `exercises.html` remain gated behind explicit `<details>` disclosures (`Show solution`).

## Canonical Notation

| Concept | Canonical LaTeX / Code | Avoid |
| --- | --- | --- |
| Inline R code | `\cd{...}` for identifiers; `\rcd@...@` for highlighted R expressions | splitting `snake_case` across lines |
| Pipe operator | `|>` (noting legacy `%>%`) | mixing both in the same snippet |
| Population parameters | `\mu`, `p`, `\sigma`, `\beta_0, \beta_1` | using `\bar x` for a population mean |
| Sample statistics & fits | `\bar x`, `\hat p`, `s`, `b_0, b_1` (or `\hat b_0, \hat b_1`), `\hat y`, residual `e_i = y_i - \hat y_i` | reversing residual sign (`\hat y_i - y_i`) |
| Probability & spread | `\mathbb{P}(\cdot)`, `\mathbb{E}[\cdot]`, `\mathrm{Var}(\cdot)`, `\mathrm{SD}(\cdot)`, `\mathrm{SE}(\cdot)` | `P()`, `E()` in italics |
| Causal inference | `Y_i(0), Y_i(1)` (or `Y_{c,i}, Y_{t,i}`), treatment `X \in \{0,1\}`, `\mathrm{ATE}`, `\mathrm{SMD}` | reusing `T` for both treatment and test statistic |

- **Practice finals (2026-12-10):** the course's own past finals, Spring 2026 and Fall 2025 with keys, linked from stat20.berkeley.edu/fall-2026. Aaron: real exams from the actual course take precedence over made-up ones, so Mock Finals 1–3 were removed.
