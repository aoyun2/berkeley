# STAT 20 final review: R exercises

42 R exercises in course order, from data frames to matching. `practice.R` has one block per exercise, with
`___` where your code goes; `PROMPTS.md` lists every question, including the ones answered in words on the page.

## Setup

R 4.1 or newer (for `|>`), with the packages dplyr, ggplot2, infer, Matching and cobalt:

    install.packages(c("dplyr", "ggplot2", "infer", "Matching", "cobalt"))

Run a block's setup section (marked `# ---- setup ... ----`) before the exercises under it. Every dataset is
simulated by that setup code; the scenarios follow the final-review practice problems.

## Checking

    Rscript tests.R practice.R

Each exercise block runs in a fresh environment built from its setup. The objects it creates are compared with the
reference answer's, on the data and, for most exercises, on a second dataset with the same columns and different
values, so a typed-in number does not pass. Simulations use a fixed seed and a stated tolerance. The web page
`exercises.html` runs the same grader in the browser (WebR). The reference answers are `solutions.R` on the page; saved
next to `tests.R`, `Rscript tests.R solutions.R` checks them.

## Exercises

| id | topic | level | data |
| --- | --- | --- | --- |
| `build-frame` | Vectors and data frames: Build a small commuter table | Easy | plain |
| `late-rate` | Vectors and data frames: Proportion of late commuters | Easy | commuters |
| `top-gold` | Data pipelines with dplyr: The three longest Gold waits | Easy | orders |
| `wait-by-tier` | Data pipelines with dplyr: Mean wait in each tier | Easy | orders |
| `late-by-mode` | Data pipelines with dplyr: Conditional proportions | Normal | commuters |
| `long-orders` | Data pipelines with dplyr: Mean wait of long deliveries per tier | Normal | orders |
| `fix-pipeline` | Data pipelines with dplyr: Fix a broken pipeline | Normal | commuters |
| `in-and-na` | Data pipelines with dplyr: Two tiers at once, and missing ratings | Normal | orders |
| `nested` | Data pipelines with dplyr: The same pipeline without the pipe | Normal | orders |
| `ontime-share` | Data pipelines with dplyr: On-time share by tier, best first | Hard | orders |
| `histogram` | Plots with ggplot2: The distribution of commute times | Easy | commuters |
| `box-by-tier` | Plots with ggplot2: Wait times by tier | Easy | orders |
| `fill-bars` | Plots with ggplot2: On-time share within each tier | Normal | orders |
| `fix-labels` | Plots with ggplot2: Fix the labels and the color | Normal | orders |
| `binom-four` | Probability with R: Exactly, at most, at least, between | Easy | plain |
| `sensor-crate` | Probability with R: Draws without replacement | Normal | plain |
| `first-defect` | Probability with R: The first defect on the fourth test | Normal | plain |
| `dice-product` | Probability with R: The product of two four-sided dice | Normal | plain |
| `three-dice` | Probability with R: The sum of three dice | Normal | plain |
| `coffee-box` | Probability with R: A box model for the coffee claim | Normal | plain |
| `pmf-ev` | Probability with R: Expected value and variance from a CDF | Normal | plain |
| `attendance` | Probability with R: Shift and scale, checked by simulation | Hard | plain |
| `obs-prop` | Bootstrap intervals and hypothesis tests: The observed proportion | Easy | inference |
| `normal-approx` | Bootstrap intervals and hypothesis tests: The Normal approximation for a sample mean | Normal | plain |
| `coffee-test` | Bootstrap intervals and hypothesis tests: Testing the 80% claim | Normal | inference |
| `perm-test` | Bootstrap intervals and hypothesis tests: A permutation test for the bootcamp | Normal | inference |
| `boot-ci` | Bootstrap intervals and hypothesis tests: A percentile interval for a mean | Normal | inference |
| `paired-gain` | Bootstrap intervals and hypothesis tests: Paired gains | Hard | inference |
| `fit-coef` | Linear regression and test error: Fit the model and read the baseline | Easy | orders |
| `split` | Linear regression and test error: Split into training and test rows | Easy | apartments |
| `gold-silver` | Linear regression and test error: Gold minus Silver at the same distance | Normal | orders |
| `cor-slope` | Linear regression and test error: Correlation and the least-squares slope | Normal | orders |
| `test-score` | Linear regression and test error: Test MSE, RMSE and R² | Normal | apartments |
| `interaction` | Linear regression and test error: An interaction adds slopes | Normal | orders |
| `overfit` | Linear regression and test error: Overfitting with a high-degree polynomial | Hard | apartments |
| `churn-prob` | Logistic regression and classification: One customer's churn probability | Easy | churn |
| `confusion` | Logistic regression and classification: Confusion counts and rates | Normal | churn |
| `threshold` | Logistic regression and classification: Raising the threshold | Hard | churn |
| `experiment` | Experiments, confounding and matching: Difference in means in an experiment | Easy | causation |
| `simpson` | Experiments, confounding and matching: Simpson's paradox in a clinic | Normal | causation |
| `smd` | Experiments, confounding and matching: Balance before matching | Normal | causation |
| `match` | Experiments, confounding and matching: Nearest-neighbor matching | Hard | causation |
