# STAT 20 Final Exam Review — Hands-On Practice (12 Tasks across 5 Case Studies)
library(tidyverse)

course_surveys  <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
warranty_pmf    <- read_csv("datasets/warranty_pmf.csv", show_col_types = FALSE)
battery_pairs   <- read_csv("datasets/battery_pairs.csv", show_col_types = FALSE)
battery_lot     <- read_csv("datasets/battery_lot.csv", show_col_types = FALSE)
housing_predict <- read_csv("datasets/housing_predict.csv", show_col_types = FALSE)
tutoring_obs    <- read_csv("datasets/tutoring_obs.csv", show_col_types = FALSE)

# --- f1a ---
# Filter course_surveys to study_hours >= 6, group by major, summarize n and mean_final,
# and sort descending by mean_final into major_summary.
# Also compute section_oh grouped by section with n and oh_rate = mean(attended_oh), sorted descending.
major_summary <- course_surveys |>
  filter(___) |>
  group_by(___) |>
  summarize(n = n(), mean_final = ___) |>
  arrange(___)
major_summary

section_oh <- course_surveys |>
  group_by(___) |>
  summarize(n = n(), oh_rate = ___) |>
  arrange(desc(___))
section_oh

# --- f1b ---
# Compute joint, conditional, and marginal proportions from course_surveys:
# p_joint_morn_oh = P(Morning and OH), p_oh_given_morn = P(OH | Morning),
# p_morn_given_oh = P(Morning | OH), p_marg_oh = P(OH).
# Also compute major_oh_rates across major strata sorted descending by oh_rate.
n_tot     <- nrow(course_surveys)
n_morn_oh <- sum(course_surveys$section == "Morning" & course_surveys$attended_oh == 1)
n_morn    <- sum(course_surveys$section == "Morning")
n_oh      <- sum(course_surveys$attended_oh == 1)

p_joint_morn_oh <- ___
p_oh_given_morn <- ___
p_morn_given_oh <- ___
p_marg_oh       <- ___

major_oh_rates <- course_surveys |>
  group_by(___) |>
  summarize(n = n(), oh_rate = ___) |>
  arrange(desc(oh_rate))

list(
  props = c(joint = p_joint_morn_oh, oh_given_morn = p_oh_given_morn,
            morn_given_oh = p_morn_given_oh, marg_oh = p_marg_oh),
  major_oh_rates = major_oh_rates
)

# --- f1c ---
# Fix the buggy unpiped snippet below so it filters study_hours >= 5, groups by major,
# computes n = n() and avg_mid = mean(midterm_score), and arranges descending by avg_mid:
fixed_mid_summary <- arrange(
  summarize(
    filter(course_surveys, study_hours >= 5),
    n = n(),
    avg_mid = mean("midterm_score")
  ),
  avg_mid
)
fixed_mid_summary

# --- f2a ---
# Exact Binomial (with replacement) vs Hypergeometric (without replacement) for k = 6
# passing sensors out of n = 10 drawn from N = 30 (18 passing, 12 failing), plus P(X >= 8) under Binomial.
# Then simulate 3000 rolls of 3 fair 6-sided dice using sample(..., replace = TRUE).
p_binom_6   <- dbinom(___, size = 10, prob = 18 / 30)
p_hyper_6   <- dhyper(___, m = 18, n = 12, k = 10)
p_binom_ge8 <- 1 - pbinom(___, size = 10, prob = 18 / 30)

set.seed(2026)
sim_dice_3    <- replicate(3000, sum(sample(1:6, size = 3, replace = ___)))
sim_mean_dice <- mean(sim_dice_3)
sim_var_dice  <- var(sim_dice_3)
c(p_binom_6 = p_binom_6, p_hyper_6 = p_hyper_6, p_binom_ge8 = p_binom_ge8,
  sim_mean = sim_mean_dice, sim_var = sim_var_dice)

# --- f2b ---
# Use warranty_pmf (columns: payout, prob, cdf) to compute:
# p_exact_10 = P(X = 10), cdf_at_15 = P(X <= 15), ev_x = E(X), var_x = Var(X), sd_x = SD(X),
# and for Y = -3 * X + 25: ev_y = E(Y) and sd_y = SD(Y).
x <- warranty_pmf$payout
p <- warranty_pmf$prob

p_exact_10 <- sum(p[x == 10])
cdf_at_15  <- ___
ev_x       <- sum(___)
var_x      <- sum((x - ev_x)^2 * p)
sd_x       <- sqrt(var_x)

ev_y <- ___
sd_y <- ___
c(p10 = p_exact_10, F15 = cdf_at_15, ev_x = ev_x, var_x = var_x, sd_x = sd_x,
  ev_y = ev_y, sd_y = sd_y)

# --- f3a ---
# Paired 95% bootstrap percentile CI (0.025, 0.975) for mean(hrs_cool - hrs_warm)
# in battery_pairs, keeping each cell's (hrs_cool, hrs_warm) pair intact.
obs_paired_diff <- mean(battery_pairs$hrs_cool - battery_pairs$hrs_warm)

set.seed(2026)
n_cells <- nrow(battery_pairs)
boot_paired_diffs <- replicate(1000, {
  idx <- sample(seq_len(n_cells), size = ___, replace = ___)
  mean(battery_pairs$hrs_cool[idx] - battery_pairs$hrs_warm[idx])
})
boot_ci_95 <- quantile(boot_paired_diffs, probs = ___)
list(obs_paired_diff = obs_paired_diff, boot_ci_95 = boot_ci_95)

# --- f3b ---
# 1000-replicate permutation test comparing type "B" minus type "A" in battery_lot:
# compute one-sided (perm_p_one) and two-sided (perm_p_two) p-values.
obs_diff <- mean(battery_lot$hours[battery_lot$type == "B"]) -
            mean(battery_lot$hours[battery_lot$type == "A"])

set.seed(2026)
perm_diffs <- replicate(1000, {
  shuf <- sample(battery_lot$type, size = nrow(battery_lot), replace = ___)
  mean(battery_lot$hours[shuf == "B"]) - mean(battery_lot$hours[shuf == "A"])
})
perm_p_one <- mean(perm_diffs >= ___)
perm_p_two <- min(1, 2 * ___)
c(obs_diff = obs_diff, perm_p_one = perm_p_one, perm_p_two = perm_p_two)

# --- f4a ---
# Split housing_predict 70% train (n = 56) / 30% test (n = 24) using slice_sample(replace = FALSE).
# Compare linear m_lin vs overfitted polynomial m_poly MSEs and compute obs - pred on row 1 of test_df.
set.seed(2026)
train_df <- housing_predict |> slice_sample(n = ___, replace = ___)
test_df  <- housing_predict |> filter(!(house_id %in% train_df$house_id))

m_lin  <- lm(price_k ~ sqft + bedrooms + transit_km, data = train_df)
m_poly <- lm(price_k ~ poly(I((sqft - 1600) / 500), 12, raw = TRUE) +
                       poly(I(transit_km - 3), 8, raw = TRUE) + bedrooms, data = train_df)

mse <- function(y, yhat) mean((y - yhat)^2)
train_mse_lin  <- mse(train_df$price_k, predict(m_lin))
test_mse_lin   <- mse(test_df$price_k, predict(m_lin, newdata = ___))
train_mse_poly <- mse(train_df$price_k, predict(m_poly))
test_mse_poly  <- mse(test_df$price_k, predict(m_poly, newdata = ___))
first_test_resid <- ___
c(train_lin = train_mse_lin, test_lin = test_mse_lin,
  train_poly = train_mse_poly, test_poly = test_mse_poly, resid1 = first_test_resid)

# --- f4b ---
# Prerequisite: run task 4a first to define train_df and test_df.
# Fit logistic model m_hv, predict probabilities on test_df, classify at threshold 0.5,
# and compute accuracy, misclass, precision, and recall.
m_hv   <- glm(high_value ~ sqft + transit_km, data = train_df, family = ___)
p_test <- predict(m_hv, newdata = test_df, type = ___)
y_hat  <- as.integer(p_test >= 0.5)
y_true <- test_df$high_value

tp <- sum(y_true == 1 & y_hat == 1)
fp <- sum(y_true == 0 & y_hat == 1)
fn <- sum(y_true == 1 & y_hat == 0)
tn <- sum(y_true == 0 & y_hat == 0)
cls_metrics <- c(
  accuracy  = ___,
  misclass  = ___,
  precision = ___,
  recall    = ___
)
cls_metrics

# --- f4c ---
# Prerequisite: run tasks 4a and 4b first.
# Compute test_mse_base, test_r2_lin, EUR-converted test_mse_eur and test_r2_eur (1 USD = 0.92 EUR),
# and logistic precision_07 / recall_07 at threshold 0.7.
pred_lin      <- unname(predict(m_lin, newdata = test_df))
test_mse_base <- mean((test_df$price_k - mean(test_df$price_k))^2)
test_r2_lin   <- 1 - ___

eur_rate      <- 0.92
test_mse_eur  <- mean((eur_rate * test_df$price_k - eur_rate * pred_lin)^2)
test_base_eur <- mean((eur_rate * test_df$price_k - mean(eur_rate * test_df$price_k))^2)
test_r2_eur   <- 1 - ___

y_hat_07 <- as.integer(p_test >= ___)
tp07 <- sum(test_df$high_value == 1 & y_hat_07 == 1)
fp07 <- sum(test_df$high_value == 0 & y_hat_07 == 1)
fn07 <- sum(test_df$high_value == 1 & y_hat_07 == 0)
precision_07 <- ___
recall_07    <- ___
c(r2_usd = test_r2_lin, r2_eur = test_r2_eur, mse_eur = test_mse_eur,
  prec_07 = precision_07, rec_07 = recall_07)

# --- f5a ---
# Compute naive difference tut_naive, pre-matching SMDs, filter to treated pre_score common support
# (tut_cs), run 1-to-1 nearest-neighbor matching without replacement on standardized (pre_score, work_hours),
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

t_range <- range(tutoring_obs$pre_score[tutoring_obs$program == 1])
tut_cs  <- tutoring_obs |> filter(pre_score >= ___, pre_score <= ___)

treated_df <- tut_cs |> filter(program == 1)
control_df <- tut_cs |> filter(program == 0)
sd_pre  <- sd(tut_cs$pre_score)
sd_work <- sd(tut_cs$work_hours)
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
c(naive = tut_naive, cs_rows = nrow(tut_cs), smd_pre_post = smd_pre_score_post,
  smd_work_post = smd_work_post, matched_att = matched_att)

# --- f5b ---
# Prerequisite: run task 5a first to define tut_cs and matched_att.
# Independently estimate tut_cs_est (pre-treatment covariates only) vs tut_med_trap (with mediator).
# Then run omitted-confounder sensitivity for delta_p = 0.30 and gammas = c(0, 2, 4, 6, 8).
tut_cs_est   <- ___
tut_med_trap <- ___

delta_p    <- 0.30
gammas     <- c(0, 2, 4, 6, 8)
att_sens   <- ___
gamma_star <- ___
list(cs_pre_only = tut_cs_est, with_mediator = tut_med_trap,
     att_sens = att_sens, gamma_star = gamma_star)
