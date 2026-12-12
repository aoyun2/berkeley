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
# 1a. Mean recovery with and without a visit: Compute the mean recovery score and the number of patients for each value of clinic_visit. Name the columns mean_rec and n.
by_visit <- clinic_obs |>
  group_by(___) |>
  summarize(___)
by_visit

# --- w1b ---
# 1b. Mean recovery within each severity: Compute the mean recovery score and the number of patients for each combination of severity and clinic_visit.
by_sev <- clinic_obs |>
  group_by(___) |>
  summarize(mean_rec = mean(recovery_score), n = n())
by_sev

# --- w1c ---
# 1c. The same table inside the overlap: Repeat 1b using only the patients aged \(65\) or younger.
by_sev_65 <- clinic_obs |>
  ___
  group_by(severity, clinic_visit) |>
  summarize(mean_rec = mean(recovery_score), n = n())
by_sev_65

# --- w2a ---
# 2a. Prior GPA in each group: Compute the mean and the variance of prior_gpa for the mentored and the other students. Name the columns mean_prior and var_prior.
prior_bal <- mentorship |>
  group_by(mentorship) |>
  summarize(___)
prior_bal

# --- w2b ---
# 2b. Mean term GPA in the matched sample: Keep only the students with a pair, and compute the mean term_gpa of the mentored students and of their matched controls.
matched <- mentorship |>
  ___
  group_by(mentorship) |>
  summarize(mean_term = mean(term_gpa), n = n())
matched

# --- w2c ---
# 2c. Regression with and without office hours: Fit the model of term_gpa on mentorship and the three pre-term covariates, then the same model with office_hours added, and print both coefficients of mentorship.
m_pre <- lm(term_gpa ~ mentorship + prior_gpa + first_gen + units_enrolled, data = mentorship)
m_post <- lm(___, data = mentorship)
coef(m_pre)["mentorship"]
coef(m_post)["mentorship"]

# --- w3a ---
# 3a. Matched estimate of the ATE: Estimate the ATE of cal_grad on getting a good job by one-nearest-neighbor matching on the scaled covariates, with matches reused.
X <- model.matrix(~ GPA + years_exp + rec, data = grad_job)[, -1]

out <- with(grad_job,
  Match(Y = ifelse(good_job == "yes", 1, 0),
        Tr = ___,
        X = X,
        estimand = "ATE",
        M = 1,
        replace = TRUE,
        Weight = ___))
summary(out)

# --- w4 ---
# 4. Effect of the drop-in lab: Estimate the effect of attending the lab on final_score for students who have comparable students in the other group, and store the estimate in lab_est.
___
lab_est
