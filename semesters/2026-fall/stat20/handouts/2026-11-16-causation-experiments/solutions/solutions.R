# STAT 20 Week 13 exercises: causation and randomized experiments
# Simulated teaching data except grad_job (the course matching tutorial).
library(dplyr)
library(infer)
salaries <- read.csv("data/salaries.csv")
notes_study <- read.csv("data/notes_study.csv")
gym_warmup <- read.csv("data/gym_warmup.csv")
outreach_sim <- read.csv("data/outreach_sim.csv")

# --- w1a ---
sal_by_group <- salaries |>
  group_by(group) |>
  summarize(mean_sal = mean(salary_k), n = n())
sal_by_group

# --- w1b ---
sal_by_dept <- salaries |>
  group_by(dept, group) |>
  summarize(mean_sal = mean(salary_k), n = n())
sal_by_dept

# --- w1c ---
m_sal <- lm(salary_k ~ group + dept, data = salaries)
coef(m_sal)

# --- w2a ---
gpa_bal <- notes_study |>
  group_by(method) |>
  summarize(mean_gpa = mean(prior_gpa), var_gpa = var(prior_gpa))
gpa_bal

# --- w2b ---
obs_stat <- notes_study |>
  specify(response = quiz_score, explanatory = method) |>
  calculate(stat = "diff in means", order = c("Longhand", "Laptop"))
obs_stat

# --- w2c ---
set.seed(20)
obs_stat <- notes_study |>
  specify(response = quiz_score, explanatory = method) |>
  calculate(stat = "diff in means", order = c("Longhand", "Laptop"))

null_dist <- notes_study |>
  specify(response = quiz_score, explanatory = method) |>
  hypothesize(null = "independence") |>
  generate(reps = 1000, type = "permute") |>
  calculate(stat = "diff in means", order = c("Longhand", "Laptop"))

p_val <- null_dist |>
  get_p_value(obs_stat = obs_stat, direction = "both")
p_val

# --- w3a ---
cells <- gym_warmup |>
  group_by(treated, post) |>
  summarize(mean_visits = mean(visits_wk))
cells

# --- w3b ---
m_did <- lm(visits_wk ~ treated * post, data = gym_warmup)
coef(m_did)["treated:post"]

# --- w4 ---
m_out <- lm(checkups ~ treated * post, data = outreach_sim)
outreach_est <- coef(m_out)["treated:post"]
outreach_est
