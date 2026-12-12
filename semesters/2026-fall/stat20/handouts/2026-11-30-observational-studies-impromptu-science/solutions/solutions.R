# STAT 20 Week 15 exercises: observational studies and matching
# Simulated teaching data except grad_job (the course matching tutorial).
library(dplyr)
library(tidyr)
library(Matching)
clinic_observational <- read.csv("data/clinic_observational.csv")
mentorship_match <- read.csv("data/mentorship_match.csv")
study_habits_obs <- read.csv("data/study_habits_obs.csv")
grad_job <- read.csv("data/grad_job.csv")
clinic_obs <- clinic_observational
mentorship <- mentorship_match
study_obs <- study_habits_obs

# --- w1a ---
by_visit <- clinic_obs |>
  group_by(clinic_visit) |>
  summarize(mean_rec = mean(recovery_score), n = n())
by_visit

# --- w1b ---
by_sev <- clinic_obs |>
  group_by(severity, clinic_visit) |>
  summarize(mean_rec = mean(recovery_score), n = n())
by_sev

# --- w1c ---
by_sev_65 <- clinic_obs |>
  filter(age <= 65) |>
  group_by(severity, clinic_visit) |>
  summarize(mean_rec = mean(recovery_score), n = n())
by_sev_65

# --- w2a ---
prior_bal <- mentorship |>
  group_by(mentorship) |>
  summarize(mean_prior = mean(prior_gpa), var_prior = var(prior_gpa))
prior_bal

# --- w2b ---
matched <- mentorship |>
  drop_na(pair) |>
  group_by(mentorship) |>
  summarize(mean_term = mean(term_gpa), n = n())
matched

# --- w2c ---
m_pre <- lm(term_gpa ~ mentorship + prior_gpa + first_gen + units_enrolled, data = mentorship)
m_post <- lm(term_gpa ~ mentorship + prior_gpa + first_gen + units_enrolled + office_hours, data = mentorship)
coef(m_pre)["mentorship"]
coef(m_post)["mentorship"]

# --- w3a ---
X <- model.matrix(~ GPA + years_exp + rec, data = grad_job)[, -1]

out <- with(grad_job,
  Match(Y = ifelse(good_job == "yes", 1, 0),
        Tr = cal_grad,
        X = X,
        estimand = "ATE",
        M = 1,
        replace = TRUE,
        Weight = 1))
summary(out)

# --- w4 ---
study_obs |>
  group_by(dropin_lab) |>
  summarize(lo = min(prior_score), hi = max(prior_score))
study_cs <- study_obs |>
  filter(prior_score >= 50.1, prior_score <= 81.9)
m_lab <- lm(final_score ~ dropin_lab + prior_score + job_hours, data = study_cs)
lab_est <- coef(m_lab)["dropin_lab"]
lab_est
