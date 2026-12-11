# Final review.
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
# The lines below are the pipe. Write each numbered piece in the matching block.
# major_summary <- course_surveys |>
#   (1)
# 
# section_oh <- course_surveys |>
#   (2)

# (1) Among students with study_hours >= 6, one row per major, with n and mean_final = mean(final_score), highest mean first.

# (2) One row per section, with n and oh_rate = mean(attended_oh), highest rate first.


# --- f1b ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# (1)
# 
# (2)
# 
# list(
#   props = c(joint = p_joint_morn_oh, oh_given_morn = p_oh_given_morn,
#             morn_given_oh = p_morn_given_oh, marg_oh = p_marg_oh),
#   major_oh_rates = major_oh_rates
# )

# (1) p_joint_morn_oh is morning and office hours among all students. p_oh_given_morn is office hours among morning students. p_morn_given_oh is morning among office-hour students. p_marg_oh is office hours among all students.

# (2) major_oh_rates has columns major, n, and oh_rate, highest office-hour rate first.


# --- f1c ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# fixed_mid_summary <- course_surveys |>
#   (1)

# (1) Students with study_hours >= 5, one row per major, with n and avg_mid = mean(midterm_score), highest mean first.


# --- f2a ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# (1)
# 
# set.seed(2026)
# (2)
# c(p_binom_6 = p_binom_6, p_hyper_6 = p_hyper_6, p_binom_ge8 = p_binom_ge8,
#   sim_mean = sim_mean_dice, sim_var = sim_var_dice)

# (1) p_binom_6 is exactly 6 passing sensors in 10 draws with replacement. p_hyper_6 is the same count without replacement. p_binom_ge8 is the with-replacement probability of at least 8.

# (2) sim_dice_3 holds 3,000 sums of three fair dice. Each face is drawn with replacement.


# --- f2b ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# (1)
# 
# (2)
# c(p10 = p_exact_10, F15 = cdf_at_15, ev_x = ev_x, var_x = var_x, sd_x = sd_x,
#   ev_y = ev_y, sd_y = sd_y)

# (1) From warranty_pmf, P(X = 10), P(X <= 15), E(X), Var(X), and SD(X).

# (2) For Y = -3X + 25, E(Y) and SD(Y).


# --- f3a ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# set.seed(2026)
# (1)
# 
# (2)
# 
# (3)

# (1) diff is hrs_cool - hrs_warm on each cell.

# (2) obs_stat is the mean of diff. boot holds 1,000 bootstrap means of diff.

# (3) ci is the 95% percentile interval.


# --- f3b ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# set.seed(2026)
# (1)
# 
# (2)
# 
# (3)

# (1) obs_stat is the difference in mean hours, type "B" minus type "A".

# (2) null_dist holds 1,000 permutations under independence, using that same difference.

# (3) p_greater uses direction "greater". p_both uses direction "both".


# --- f4a ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# train <- fuel_train
# test <- fuel_test
# (1)
# 
# (2)

# (1) Y_bar is the training mean of Y and Y_tilde is the training median. Both sets get Y_hat_mean and Y_hat_median from those two training numbers.

# (2) train_err and test_err hold the MSE and RMSE of each baseline.


# --- f4b ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# train <- fuel_train
# test <- fuel_test
# (1)
# 
# (2)

# (1) Add X_1_t = (X_1 - 70)^2 to both sets. Y_bar is the training mean. model_1_t is lm(Y ~ X_1_t) on the training set.

# (2) train_metrics and test_metrics hold MSE, RMSE, and R2. R2 = 1 - MSE / mean((Y - Y_bar)^2), and Y_bar is the training mean on both sets.


# --- f4c ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# train <- fuel_train
# test <- fuel_test
# (1)
# 
# (2)

# (1) Keep X_1_t = (X_1 - 70)^2. Fit poly(X_4, 1) and poly(X_4, 20) beside X_1, X_2, X_3, and X_1_t.

# (2) The training and test RMSE of each fit.


# --- f5a ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# train <- parts_train
# test <- parts_test
# (1)
# 
# (2)

# (1) prop_1 is the mean of Y on parts_train. Both sets get p_hat and Y_hat = ifelse(p_hat > 0.5, 1, 0), using that training proportion.

# (2) train_cls and test_cls hold TP, FP, TN, FN, MCR, Precision, and Recall.


# --- f5b ---
# The lines below are the pipe. Write each numbered piece in the matching block.
# train <- parts_train
# test <- parts_test
# (1)
# 
# (2)

# (1) model_all is glm(Y ~ X_1 + X_2 + X_3 + X_4, family = "binomial") on parts_train. Predicted probabilities use type = "response". The decision is 1 when the probability is above 0.5.

# (2) train_logit and test_logit hold MCR, Precision, and Recall on each set.

