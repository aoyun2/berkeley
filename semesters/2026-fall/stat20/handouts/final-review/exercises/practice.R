# STAT 20 Final Exam Review — Hands-On Practice
library(tidyverse)

course_surveys <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
battery_lot    <- read_csv("datasets/battery_lot.csv", show_col_types = FALSE)
housing_predict <- read_csv("datasets/housing_predict.csv", show_col_types = FALSE)
tutoring_obs   <- read_csv("datasets/tutoring_obs.csv", show_col_types = FALSE)

# --- f1a ---
# Filter course_surveys to study_hours >= 6, group by major, and summarize n and mean_final.
# Also compute section_oh: group by section and summarize n and oh_rate = mean(attended_oh).
major_summary <- course_surveys |>
  filter(___) |>
  group_by(___) |>
  summarize(n = n(), mean_final = ___)
major_summary

section_oh <- course_surveys |>
  group_by(___) |>
  summarize(n = n(), oh_rate = ___)
section_oh

# --- f1b ---
# Compute joint, conditional, and marginal proportions from course_surveys:
# p_joint_morn_oh = P(Morning and OH), p_oh_given_morn = P(OH | Morning),
# p_morn_given_oh = P(Morning | OH), p_marg_oh = P(OH), plus mean_final.
n_tot <- nrow(course_surveys)
n_morn_oh <- sum(course_surveys$section == "Morning" & course_surveys$attended_oh == 1)
n_morn <- sum(course_surveys$section == "Morning")
n_oh <- sum(course_surveys$attended_oh == 1)

p_joint_morn_oh <- ___
p_oh_given_morn <- ___
p_morn_given_oh <- ___
p_marg_oh       <- ___
mean_final      <- mean(course_surveys$final_score)
c(joint = p_joint_morn_oh, oh_given_morn = p_oh_given_morn,
  morn_given_oh = p_morn_given_oh, marg_oh = p_marg_oh, mean_final = mean_final)

# --- f2a ---
# Exact Binomial (with replacement) vs Hypergeometric (without replacement) for k = 6
# passing batteries out of n = 10 drawn from N = 30 (18 passing, 12 failing).
# Then simulate 3000 rolls of 3 fair 6-sided dice using sample(..., replace = TRUE).
p_binom_6 <- dbinom(___, size = 10, prob = 18 / 30)
p_hyper_6 <- dhyper(___, m = 18, n = 12, k = 10)

set.seed(2026)
sim_dice_3 <- replicate(3000, sum(sample(1:6, size = 3, replace = ___)))
sim_mean_dice <- mean(sim_dice_3)
c(p_binom_6 = p_binom_6, p_hyper_6 = p_hyper_6, sim_mean_dice = sim_mean_dice)

# --- f2b ---
# 1000-replicate 95% percentile bootstrap CI (2.5th and 97.5th percentiles) for mean(battery_lot$hours)
# and 1000-replicate permutation test comparing type "B" minus type "A" (two-sided p-value).
hrs <- battery_lot$hours
set.seed(2026)
boot_means <- replicate(1000, mean(sample(hrs, size = length(hrs), replace = ___)))
boot_ci_95 <- quantile(boot_means, probs = ___)
boot_ci_95

obs_diff <- mean(battery_lot$hours[battery_lot$type == "B"]) -
            mean(battery_lot$hours[battery_lot$type == "A"])
set.seed(2026)
perm_diffs <- replicate(1000, {
  shuf <- sample(battery_lot$type, size = nrow(battery_lot), replace = FALSE)
  mean(battery_lot$hours[shuf == "B"]) - mean(battery_lot$hours[shuf == "A"])
})
perm_p_val <- min(1, 2 * mean(perm_diffs >= ___))
c(obs_diff = obs_diff, perm_p_val = perm_p_val)

# --- f3a ---
# Split housing_predict 60% train (n = 48) / 40% test (n = 32) using slice_sample(replace = FALSE).
# Fit linear m_lin and overfitted polynomial m_poly, compare MSEs, and compute obs - pred residual
# on row 1 of test_df.
set.seed(2026)
train_df <- housing_predict |> slice_sample(n = ___, replace = ___)
test_df  <- housing_predict |> filter(!(house_id %in% train_df$house_id))

m_lin  <- lm(price_k ~ sqft + bedrooms + transit_km, data = train_df)
m_poly <- lm(price_k ~ poly(I(sqft / 1000), 14, raw = TRUE) +
                       poly(transit_km, 5, raw = TRUE) + bedrooms, data = train_df)

mse <- function(y, yhat) mean((y - yhat)^2)
train_mse_lin  <- mse(train_df$price_k, predict(m_lin))
test_mse_lin   <- mse(test_df$price_k, predict(m_lin, newdata = ___))
train_mse_poly <- mse(train_df$price_k, predict(m_poly))
test_mse_poly  <- mse(test_df$price_k, predict(m_poly, newdata = ___))
first_test_resid <- ___
c(train_lin = train_mse_lin, test_lin = test_mse_lin,
  train_poly = train_mse_poly, test_poly = test_mse_poly, resid1 = first_test_resid)

# --- f3b ---
# Fit logistic model m_hv on train_df, predict probabilities on test_df with type = "response",
# classify at threshold 0.5, and compute misclass, precision, and recall.
m_hv <- glm(high_value ~ sqft + transit_km, data = train_df, family = ___)
p_test <- predict(m_hv, newdata = test_df, type = ___)
y_hat <- as.integer(p_test >= 0.5)
y_true <- test_df$high_value
tp <- sum(y_true == 1 & y_hat == 1)
fp <- sum(y_true == 0 & y_hat == 1)
fn <- sum(y_true == 1 & y_hat == 0)
cls_metrics <- c(
  misclass  = ___,
  precision = ___,
  recall    = ___
)
cls_metrics

# --- f4a ---
# Compute naive difference tut_naive, define calc_smd, compute pre-matching SMDs,
# perform 1-to-1 nearest-neighbor matching without replacement on standardized (pre_score, work_hours),
# check post-matching SMDs (< 0.1), and compute matched_att.
calc_smd <- function(x_t, x_c) {
  (mean(x_t) - mean(x_c)) / sqrt(0.5 * (var(x_t) + var(x_c)))
}
tut_naive <- with(tutoring_obs,
  mean(post_score[program == 1]) - mean(post_score[program == 0]))
smd_pre_score_pre <- calc_smd(tutoring_obs$pre_score[tutoring_obs$program == 1],
                              tutoring_obs$pre_score[tutoring_obs$program == 0])
smd_work_pre      <- calc_smd(tutoring_obs$work_hours[tutoring_obs$program == 1],
                              tutoring_obs$work_hours[tutoring_obs$program == 0])

treated_df <- tutoring_obs |> filter(program == 1)
control_df <- tutoring_obs |> filter(program == 0)
sd_pre  <- sd(tutoring_obs$pre_score)
sd_work <- sd(tutoring_obs$work_hours)
used_ids <- character(0)
matched_c_ids <- character(nrow(treated_df))
for (i in seq_len(nrow(treated_df))) {
  cands <- control_df[!(control_df$student_id %in% used_ids), ]
  dists <- ((cands$pre_score - treated_df$pre_score[i]) / sd_pre)^2 +
           ((cands$work_hours - treated_df$work_hours[i]) / sd_work)^2
  best_idx <- which.min(___)
  matched_c_ids[i] <- cands$student_id[best_idx]
  used_ids <- c(used_ids, matched_c_ids[i])
}
matched_c <- control_df[match(matched_c_ids, control_df$student_id), ]
smd_pre_score_post <- calc_smd(treated_df$pre_score, matched_c$pre_score)
smd_work_post      <- calc_smd(treated_df$work_hours, matched_c$work_hours)
matched_att        <- ___
c(naive = tut_naive, smd_pre_post = smd_pre_score_post,
  smd_work_post = smd_work_post, matched_att = matched_att)

# --- f4b ---
# Independent transfer: estimate the causal effect of program on post_score within common support
# of pre_score using pre-treatment covariates only (assign to tut_cs_est), and also demonstrate
# mediator bias when post_study_hours is wrongly included (assign to tut_med_trap).
tut_cs_est   <- ___
tut_med_trap <- ___
c(cs_pre_only = tut_cs_est, with_mediator = tut_med_trap)
