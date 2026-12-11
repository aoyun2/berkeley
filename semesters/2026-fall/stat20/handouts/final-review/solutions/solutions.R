# STAT 20 Final Exam Review — Reference Solutions (12 Tasks)
library(tidyverse)
library(infer)

course_surveys  <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
warranty_pmf    <- read_csv("datasets/warranty_pmf.csv", show_col_types = FALSE)
battery_pairs   <- read_csv("datasets/battery_pairs.csv", show_col_types = FALSE)
battery_lot     <- read_csv("datasets/battery_lot.csv", show_col_types = FALSE)
fuel_train <- read_csv("datasets/fuel_train.csv", show_col_types = FALSE)
fuel_test  <- read_csv("datasets/fuel_test.csv", show_col_types = FALSE)
parts_train <- read_csv("datasets/parts_train.csv", show_col_types = FALSE)
parts_test  <- read_csv("datasets/parts_test.csv", show_col_types = FALSE)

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
n_tot <- course_surveys |>
  summarize(n_tot = n()) |>
  pull(n_tot)
n_morn_oh <- course_surveys |>
  filter(section == "Morning", attended_oh == 1) |>
  summarize(n = n()) |>
  pull(n)
n_morn <- course_surveys |>
  filter(section == "Morning") |>
  summarize(n = n()) |>
  pull(n)
n_oh <- course_surveys |>
  filter(attended_oh == 1) |>
  summarize(n = n()) |>
  pull(n)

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
x <- warranty_pmf |> pull(payout)
p <- warranty_pmf |> pull(prob)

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
set.seed(2026)
battery_pairs <- battery_pairs |>
  mutate(diff = hrs_cool - hrs_warm)

obs_stat <- battery_pairs |>
  specify(response = diff) |>
  calculate(stat = "mean")

boot <- battery_pairs |>
  specify(response = diff) |>
  generate(reps = 1000, type = "bootstrap") |>
  calculate(stat = "mean")

ci <- boot |>
  get_ci(level = 0.95, type = "percentile")
ci

# --- f3b ---
set.seed(2026)
obs_stat <- battery_lot |>
  specify(response = hours, explanatory = type) |>
  calculate(stat = "diff in means", order = c("B", "A"))

null_dist <- battery_lot |>
  specify(response = hours, explanatory = type) |>
  hypothesize(null = "independence") |>
  generate(reps = 1000, type = "permute") |>
  calculate(stat = "diff in means", order = c("B", "A"))

p_greater <- null_dist |>
  get_p_value(obs_stat = obs_stat, direction = "greater")

p_both <- null_dist |>
  get_p_value(obs_stat = obs_stat, direction = "both")

# --- f4a ---
train <- fuel_train
test <- fuel_test
Y_bar <- train |> summarize(Y_bar = mean(Y)) |> pull(Y_bar)
Y_tilde <- train |> summarize(Y_tilde = median(Y)) |> pull(Y_tilde)
train <- train |>
  mutate(Y_hat_mean = Y_bar, Y_hat_median = Y_tilde)
test <- test |>
  mutate(Y_hat_mean = Y_bar, Y_hat_median = Y_tilde)
train_err <- train |>
  summarize(
    MSE_mean = mean((Y - Y_hat_mean)^2),
    MSE_median = mean((Y - Y_hat_median)^2)
  ) |>
  mutate(
    RMSE_mean = sqrt(MSE_mean),
    RMSE_median = sqrt(MSE_median)
  )
test_err <- test |>
  summarize(
    MSE_mean = mean((Y - Y_hat_mean)^2),
    MSE_median = mean((Y - Y_hat_median)^2)
  ) |>
  mutate(
    RMSE_mean = sqrt(MSE_mean),
    RMSE_median = sqrt(MSE_median)
  )
train_err
test_err

# --- f4b ---
train <- fuel_train
test <- fuel_test
train <- mutate(train, X_1_t = (X_1 - 70)^2)
test <- mutate(test, X_1_t = (X_1 - 70)^2)
Y_bar <- train |> summarize(Y_bar = mean(Y)) |> pull(Y_bar)
model_1_t <- lm(Y ~ X_1_t, data = train)
train_metrics <- train |>
  mutate(Y_hat = predict(model_1_t, newdata = train)) |>
  summarize(
    MSE = mean((Y - Y_hat)^2),
    RMSE = sqrt(MSE),
    R2 = 1 - MSE / mean((Y - Y_bar)^2)
  )
test_metrics <- test |>
  mutate(Y_hat = predict(model_1_t, newdata = test)) |>
  summarize(
    MSE = mean((Y - Y_hat)^2),
    RMSE = sqrt(MSE),
    R2 = 1 - MSE / mean((Y - Y_bar)^2)
  )
train_metrics
test_metrics

# --- f4c ---
train <- fuel_train
test <- fuel_test
train <- mutate(train, X_1_t = (X_1 - 70)^2)
test <- mutate(test, X_1_t = (X_1 - 70)^2)
model_d1 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 1), data = train)
model_d20 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 20), data = train)
m_train_d1 <- train |>
  mutate(Y_hat = predict(model_d1, newdata = train)) |>
  summarize(RMSE = sqrt(mean((Y - Y_hat)^2)))
m_test_d1 <- test |>
  mutate(Y_hat = predict(model_d1, newdata = test)) |>
  summarize(RMSE = sqrt(mean((Y - Y_hat)^2)))
m_train_d20 <- train |>
  mutate(Y_hat = predict(model_d20, newdata = train)) |>
  summarize(RMSE = sqrt(mean((Y - Y_hat)^2)))
m_test_d20 <- test |>
  mutate(Y_hat = predict(model_d20, newdata = test)) |>
  summarize(RMSE = sqrt(mean((Y - Y_hat)^2)))
rmse_train_d1 <- m_train_d1 |> pull(RMSE)
rmse_test_d1 <- m_test_d1 |> pull(RMSE)
rmse_train_d20 <- m_train_d20 |> pull(RMSE)
rmse_test_d20 <- m_test_d20 |> pull(RMSE)
c(train_d1 = rmse_train_d1, test_d1 = rmse_test_d1,
  train_d20 = rmse_train_d20, test_d20 = rmse_test_d20)

# --- f5a ---
train <- parts_train
test <- parts_test
prop_1 <- train |> summarize(prop_1 = mean(Y)) |> pull(prop_1)
train <- train |>
  mutate(p_hat = prop_1, Y_hat = ifelse(p_hat > 0.5, 1, 0))
test <- test |>
  mutate(p_hat = prop_1, Y_hat = ifelse(p_hat > 0.5, 1, 0))
train_cls <- train |>
  summarize(
    TP = sum(Y == 1 & Y_hat == 1),
    FP = sum(Y == 0 & Y_hat == 1),
    TN = sum(Y == 0 & Y_hat == 0),
    FN = sum(Y == 1 & Y_hat == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )
test_cls <- test |>
  summarize(
    TP = sum(Y == 1 & Y_hat == 1),
    FP = sum(Y == 0 & Y_hat == 1),
    TN = sum(Y == 0 & Y_hat == 0),
    FN = sum(Y == 1 & Y_hat == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )
train_cls
test_cls

# --- f5b ---
train <- parts_train
test <- parts_test
model_all <- glm(Y ~ X_1 + X_2 + X_3 + X_4, data = train, family = "binomial")
train_scored <- train |>
  mutate(Y_hat = predict(model_all, newdata = train, type = "response"),
         decision = ifelse(Y_hat > 0.5, 1, 0))
test_scored <- test |>
  mutate(Y_hat = predict(model_all, newdata = test, type = "response"),
         decision = ifelse(Y_hat > 0.5, 1, 0))
train_logit <- train_scored |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )
test_logit <- test_scored |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )
train_logit
test_logit
