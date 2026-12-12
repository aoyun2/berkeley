# Weeks 9-12 review exercises (STAT 20)

The eight CSV files in `data/` are simulated datasets; they are the same tables that `exercises.html` loads.

Run from this folder with R, `tidyverse`, `infer`, and `broom` installed:

    Rscript tests.R exercises.R
    Rscript tests.R ../solutions/solutions.R

The first command reports each unfinished block as a failure; the second should print `all passed`. The prompts are in `PROMPTS.md`.

In the browser, `exercises.html` runs WebR with stand-ins for the parts of `dplyr`, `broom::glance`, and the `infer` bootstrap pipeline (`specify`, `generate(type = "bootstrap")`, `calculate`, `get_ci`) that these exercises use. With the same seed they give the same numbers as `infer` 1.1.0.
