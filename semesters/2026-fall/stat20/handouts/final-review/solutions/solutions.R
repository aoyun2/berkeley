# STAT 20 Final Exam Review — Reference Solutions (12 Tasks)
library(tidyverse)

course_surveys  <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
warranty_pmf    <- read_csv("datasets/warranty_pmf.csv", show_col_types = FALSE)
battery_pairs   <- read_csv("datasets/battery_pairs.csv", show_col_types = FALSE)
battery_lot     <- read_csv("datasets/battery_lot.csv", show_col_types = FALSE)
housing_predict <- read_csv("datasets/housing_predict.csv", show_col_types = FALSE)
tutoring_obs    <- read_csv("datasets/tutoring_obs.csv", show_col_types = FALSE)

# --- f1a ---
major_summary <- course_surveys |>
  filter(study_hours >= 6) |>
  group_by(major) |>
  summarize(n = n(), mean_final = mean(final_score)) |>
  arrange(desc(mean_final))
major_summary

section_oh <- course_surveys |>
  group_by(section) |>
  summarize(n = n(), oh_rate = mean(attended_oh)) |>
  arrange(desc(oh_rate))
section_oh

# --- f1b ---
n_tot     <- nrow(course_surveys)
n_morn_oh <- sum(course_surveys$section == "Morning" & course_surveys$attended_oh == 1)
n_morn    <- sum(course_surveys$section == "Morning")
n_oh      <- sum(course_surveys$attended_oh == 1)

p_joint_morn_oh <- n_morn_oh / n_tot
p_oh_given_morn <- n_morn_oh / n_morn
p_morn_given_oh <- n_morn_oh / n_oh
p_marg_oh       <- n_oh / n_tot

major_oh_rates <- course_surveys |>
  group_by(major) |>
  summarize(n = n(), oh_rate = mean(attended_oh)) |>
  arrange(desc(oh_rate))

list(
  props = c(joint = p_joint_morn_oh, oh_given_morn = p_oh_given_morn,
            morn_given_oh = p_morn_given_oh, marg_oh = p_marg_oh),
  major_oh_rates = major_oh_rates
)

# --- f1c ---
fixed_mid_summary <- course_surveys |>
  filter(study_hours >= 5) |>
  group_by(major) |>
  summarize(n = n(), avg_mid = mean(midterm_score)) |>
  arrange(desc(avg_mid))
fixed_mid_summary

# --- f2a ---
p_binom_6   <- dbinom(6, size = 10, prob = 18 / 30)
p_hyper_6   <- dhyper(6, m = 18, n = 12, k = 10)
p_binom_ge8 <- 1 - pbinom(7, size = 10, prob = 18 / 30)

set.seed(2026)
sim_dice_3    <- replicate(3000, sum(sample(1:6, size = 3, replace = TRUE)))
sim_mean_dice <- mean(sim_dice_3)
sim_var_dice  <- var(sim_dice_3)
c(p_binom_6 = p_binom_6, p_hyper_6 = p_hyper_6, p_binom_ge8 = p_binom_ge8,
  sim_mean = sim_mean_dice, sim_var = sim_var_dice)

# --- f2b ---
x <- warranty_pmf$payout
p <- warranty_pmf$prob

p_exact_10 <- sum(p[x == 10])
cdf_at_15  <- sum(p[x <= 15])
ev_x       <- sum(x * p)
var_x      <- sum((x - ev_x)^2 * p)
sd_x       <- sqrt(var_x)

ev_y <- -3 * ev_x + 25
sd_y <- abs(-3) * sd_x
c(p10 = p_exact_10, F15 = cdf_at_15, ev_x = ev_x, var_x = var_x, sd_x = sd_x,
  ev_y = ev_y, sd_y = sd_y)

# --- f3a ---
obs_paired_diff <- mean(battery_pairs$hrs_cool - battery_pairs$hrs_warm)

set.seed(2026)
n_cells <- nrow(battery_pairs)
boot_paired_diffs <- replicate(1000, {
  idx <- sample(seq_len(n_cells), size = n_cells, replace = TRUE)
  mean(battery_pairs$hrs_cool[idx] - battery_pairs$hrs_warm[idx])
})
boot_ci_95 <- quantile(boot_paired_diffs, probs = c(0.025, 0.975))
list(obs_paired_diff = obs_paired_diff, boot_ci_95 = boot_ci_95)

# --- f3b ---
obs_diff <- mean(battery_lot$hours[battery_lot$type == "B"]) -
            mean(battery_lot$hours[battery_lot$type == "A"])

set.seed(2026)
perm_diffs <- replicate(1000, {
  shuf <- sample(battery_lot$type, size = nrow(battery_lot), replace = FALSE)
  mean(battery_lot$hours[shuf == "B"]) - mean(battery_lot$hours[shuf == "A"])
})
perm_p_one <- mean(perm_diffs >= obs_diff)
perm_p_two <- min(1, 2 * perm_p_one)
c(obs_diff = obs_diff, perm_p_one = perm_p_one, perm_p_two = perm_p_two)

# --- f4a ---
set.seed(2026)
train_df <- housing_predict |> slice_sample(n = 56, replace = FALSE)
test_df  <- housing_predict |> filter(!(house_id %in% train_df$house_id))

m_lin  <- lm(price_k ~ sqft + bedrooms + transit_km, data = train_df)
m_poly <- lm(price_k ~ poly(I((sqft - 1600) / 500), 12, raw = TRUE) +
                       poly(I(transit_km - 3), 8, raw = TRUE) + bedrooms, data = train_df)

mse <- function(y, yhat) mean((y - yhat)^2)
train_mse_lin  <- mse(train_df$price_k, predict(m_lin))
test_mse_lin   <- mse(test_df$price_k, predict(m_lin, newdata = test_df))
train_mse_poly <- mse(train_df$price_k, predict(m_poly))
test_mse_poly  <- mse(test_df$price_k, predict(m_poly, newdata = test_df))
first_test_resid <- test_df$price_k[1] - unname(predict(m_lin, newdata = test_df)[1])
c(train_lin = train_mse_lin, test_lin = test_mse_lin,
  train_poly = train_mse_poly, test_poly = test_mse_poly, resid1 = first_test_resid)

# --- f4b ---
m_hv   <- glm(high_value ~ sqft + transit_km, data = train_df, family = "binomial")
p_test <- predict(m_hv, newdata = test_df, type = "response")
y_hat  <- as.integer(p_test >= 0.5)
y_true <- test_df$high_value

tp <- sum(y_true == 1 & y_hat == 1)
fp <- sum(y_true == 0 & y_hat == 1)
fn <- sum(y_true == 1 & y_hat == 0)
tn <- sum(y_true == 0 & y_hat == 0)
cls_metrics <- c(
  accuracy  = (tp + tn) / length(y_true),
  misclass  = (fp + fn) / length(y_true),
  precision = tp / (tp + fp),
  recall    = tp / (tp + fn)
)
cls_metrics

# --- f4c ---
pred_lin      <- unname(predict(m_lin, newdata = test_df))
test_mse_base <- mean((test_df$price_k - mean(test_df$price_k))^2)
test_r2_lin   <- 1 - test_mse_lin / test_mse_base

eur_rate      <- 0.92
test_mse_eur  <- mean((eur_rate * test_df$price_k - eur_rate * pred_lin)^2)
test_base_eur <- mean((eur_rate * test_df$price_k - mean(eur_rate * test_df$price_k))^2)
test_r2_eur   <- 1 - test_mse_eur / test_base_eur

y_hat_07 <- as.integer(p_test >= 0.7)
tp07 <- sum(test_df$high_value == 1 & y_hat_07 == 1)
fp07 <- sum(test_df$high_value == 0 & y_hat_07 == 1)
fn07 <- sum(test_df$high_value == 1 & y_hat_07 == 0)
precision_07 <- tp07 / (tp07 + fp07)
recall_07    <- tp07 / (tp07 + fn07)
c(r2_usd = test_r2_lin, r2_eur = test_r2_eur, mse_eur = test_mse_eur,
  prec_07 = precision_07, rec_07 = recall_07)

# --- f5a ---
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
tut_cs  <- tutoring_obs |> filter(pre_score >= t_range[1], pre_score <= t_range[2])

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
  best_idx <- which.min(dists)
  matched_c_ids[i] <- cands$student_id[best_idx]
  used_ids <- c(used_ids, matched_c_ids[i])
}
matched_c <- control_df[match(matched_c_ids, control_df$student_id), ]
smd_pre_score_post <- calc_smd(treated_df$pre_score, matched_c$pre_score)
smd_work_post      <- calc_smd(treated_df$work_hours, matched_c$work_hours)
matched_att        <- mean(treated_df$post_score - matched_c$post_score)
c(naive = tut_naive, cs_rows = nrow(tut_cs), smd_pre_post = smd_pre_score_post,
  smd_work_post = smd_work_post, matched_att = matched_att)

# --- f5b ---
m_tut_pre <- lm(post_score ~ program + pre_score + work_hours, data = tut_cs)
m_tut_med <- lm(post_score ~ program + pre_score + work_hours + post_study_hours, data = tut_cs)
tut_cs_est   <- unname(coef(m_tut_pre)["program"])
tut_med_trap <- unname(coef(m_tut_med)["program"])

delta_p    <- 0.30
gammas     <- c(0, 2, 4, 6, 8)
att_sens   <- matched_att - gammas * delta_p
gamma_star <- matched_att / delta_p
list(cs_pre_only = tut_cs_est, with_mediator = tut_med_trap,
     att_sens = att_sens, gamma_star = gamma_star)
