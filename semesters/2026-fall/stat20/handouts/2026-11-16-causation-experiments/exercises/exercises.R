# STAT 20 Week 13 exercises: causation and randomized experiments
# Simulated teaching data except grad_job (the course matching tutorial).
library(dplyr)
library(infer)
salaries <- read.csv("data/salaries.csv")
notes_study <- read.csv("data/notes_study.csv")
gym_warmup <- read.csv("data/gym_warmup.csv")
outreach_sim <- read.csv("data/outreach_sim.csv")

# --- w1a ---
# 1a. Mean salary of each group: Compute the mean salary and the number of employees in each group. Name the columns mean_sal and n.
sal_by_group <- salaries |>
  group_by(___) |>
  summarize(___)
sal_by_group

# --- w1b ---
# 1b. Mean salary of each group within each department: Compute the mean salary of each group within each department.
sal_by_dept <- salaries |>
  group_by(___) |>
  summarize(mean_sal = ___, n = n())
sal_by_dept

# --- w1c ---
# 1c. Regression on group and department: Fit the linear model of salary_k on group and dept, and print its coefficients.
m_sal <- lm(___, data = salaries)
coef(m_sal)

# --- w2a ---
# 2a. Mean and variance of prior GPA in each group: Compute the mean and the variance of prior_gpa in each group. Name the columns mean_gpa and var_gpa.
gpa_bal <- notes_study |>
  group_by(method) |>
  summarize(___)
gpa_bal

# --- w2b ---
# 2b. Observed difference in mean quiz score: Compute the observed difference in mean quiz score, Longhand minus Laptop.
obs_stat <- notes_study |>
  specify(___) |>
  calculate(___)
obs_stat

# --- w2c ---
# 2c. Permutation p-value: Compute the two-sided permutation \(p\)-value of the difference in 2b from \(1000\) shuffles of method.
set.seed(20)
obs_stat <- notes_study |>
  specify(response = quiz_score, explanatory = method) |>
  calculate(stat = "diff in means", order = c("Longhand", "Laptop"))

null_dist <- notes_study |>
  specify(response = quiz_score, explanatory = method) |>
  ___

p_val <- null_dist |>
  get_p_value(obs_stat = obs_stat, direction = ___)
p_val

# --- w3a ---
# 3a. Mean visits in each campus and period: Compute the mean weekly visits for each combination of treated and post.
cells <- gym_warmup |>
  group_by(___) |>
  summarize(mean_visits = mean(visits_wk))
cells

# --- w3b ---
# 3b. Interaction regression: Fit the linear model of visits_wk on treated, post and their interaction, and print the coefficient of treated:post.
m_did <- lm(___, data = gym_warmup)
coef(m_did)["treated:post"]

# --- w4 ---
# 4. Effect of the weekend hours: Estimate the effect of the extended weekend hours on weekly checkups at Clinic A, and store the estimate in outreach_est.
___
outreach_est
