# Offline behavioral checks for STAT 20 Final Exam Review exercises (12 tasks).
# Run locally with Rscript (with tidyverse installed) after editing practice.R:
#   Rscript tests.R practice.R
#   Rscript tests.R solutions.R
suppressPackageStartupMessages(library(tidyverse))
if (!requireNamespace("infer", quietly = TRUE)) {
  stop("The battery tasks use infer. Install it with install.packages(\"infer\").", call. = FALSE)
}
suppressPackageStartupMessages(library(infer))

course_surveys  <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
warranty_pmf    <- read_csv("datasets/warranty_pmf.csv", show_col_types = FALSE)
battery_pairs   <- read_csv("datasets/battery_pairs.csv", show_col_types = FALSE)
battery_lot     <- read_csv("datasets/battery_lot.csv", show_col_types = FALSE)
fuel_train <- read_csv("datasets/fuel_train.csv", show_col_types = FALSE)
fuel_test  <- read_csv("datasets/fuel_test.csv", show_col_types = FALSE)
parts_train <- read_csv("datasets/parts_train.csv", show_col_types = FALSE)
parts_test  <- read_csv("datasets/parts_test.csv", show_col_types = FALSE)

assert_true <- function(cond, msg) {
  if (!isTRUE(cond)) stop(msg, call. = FALSE)
}

target_file <- commandArgs(trailingOnly = TRUE)
src <- if (length(target_file) >= 1) target_file[1] else "practice.R"
blocks <- list()
cur <- NULL
for (ln in readLines(src, warn = FALSE)) {
  m <- regmatches(ln, regexec("^# --- ([a-z0-9_]+) ---$", ln))[[1]]
  if (length(m) == 2) { cur <- m[2]; blocks[[cur]] <- character(0) }
  else if (!is.null(cur)) { blocks[[cur]] <- c(blocks[[cur]], ln) }
}

checks <- list(
  f1a = function(env) {
    assert_true(exists("major_summary", envir = env) && exists("section_oh", envir = env),
                "Assign major_summary and section_oh")
    ms <- get("major_summary", envir = env)
    so <- get("section_oh", envir = env)
    assert_true(nrow(ms) == 3 && all(c("major", "n", "mean_final") %in% names(ms)),
                "major_summary must have 3 rows and columns major, n, mean_final")
    assert_true(identical(as.character(ms$major), c("Data", "Bio", "Econ")),
                "major_summary must be arranged descending by mean_final (Data, Bio, Econ)")
    assert_true(abs(ms$mean_final[1] - 84.47333) < 0.05 && ms$n[ms$major == "Econ"] == 9,
                "major_summary must filter study_hours >= 6 before summarizing")
    assert_true(nrow(so) == 2 && identical(as.character(so$section), c("Afternoon", "Morning")),
                "section_oh must be arranged descending by oh_rate (Afternoon, Morning)")
    assert_true(abs(so$oh_rate[1] - (25 / 30)) < 1e-4 && abs(so$oh_rate[2] - (13 / 30)) < 1e-4,
                "section_oh oh_rate mismatch")
  },
  f1b = function(env) {
    assert_true(abs(get("p_joint_morn_oh", envir = env) - (13 / 60)) < 1e-4, "p_joint_morn_oh = 13/60")
    assert_true(abs(get("p_oh_given_morn", envir = env) - (13 / 30)) < 1e-4, "p_oh_given_morn = 13/30")
    assert_true(abs(get("p_morn_given_oh", envir = env) - (13 / 38)) < 1e-4, "p_morn_given_oh = 13/38")
    assert_true(abs(get("p_marg_oh", envir = env) - (38 / 60)) < 1e-4, "p_marg_oh = 38/60")
    mo <- get("major_oh_rates", envir = env)
    assert_true(nrow(mo) == 3 && identical(as.character(mo$major), c("Econ", "Bio", "Data")),
                "major_oh_rates must group by major and arrange descending by oh_rate (Econ, Bio, Data)")
    assert_true(max(abs(mo$oh_rate - c(0.75, 0.65, 0.50))) < 1e-4,
                "major_oh_rates values mismatch (expected 0.75, 0.65, 0.50)")
  },
  f1c = function(env) {
    assert_true(exists("fixed_mid_summary", envir = env), "Assign fixed_mid_summary")
    fm <- get("fixed_mid_summary", envir = env)
    assert_true(nrow(fm) == 3 && all(c("major", "n", "avg_mid") %in% names(fm)),
                "fixed_mid_summary must group by major (3 rows) with columns major, n, avg_mid")
    assert_true(!any(is.na(fm$avg_mid)),
                "avg_mid is NA: remove quotes around midterm_score inside mean()")
    assert_true(identical(as.character(fm$major), c("Data", "Bio", "Econ")),
                "fixed_mid_summary must arrange(desc(avg_mid)) (Data, Bio, Econ)")
    assert_true(abs(fm$avg_mid[1] - 77.7125) < 0.05 && fm$n[3] == 14,
                "fixed_mid_summary values mismatch (filter study_hours >= 5)")
  },
  f2a = function(env) {
    assert_true(abs(get("p_binom_6", envir = env) - 0.2508227) < 1e-4, "p_binom_6 mismatch")
    assert_true(abs(get("p_hyper_6", envir = env) - 0.3058471) < 1e-4, "p_hyper_6 mismatch")
    assert_true(abs(get("p_binom_ge8", envir = env) - 0.1672898) < 1e-4,
                "p_binom_ge8 must equal 1 - pbinom(7, 10, 18/30)")
    sd3 <- get("sim_dice_3", envir = env)
    assert_true(length(sd3) == 3000 && min(sd3) >= 3 && max(sd3) <= 18,
                "sim_dice_3 must simulate 3000 sums of 3 dice")
    assert_true(abs(mean(sd3) - 10.5) < 0.25 && abs(var(sd3) - 8.75) < 0.9,
                "sim_dice_3 mean (~10.5) or variance (~8.75) wrong: use sum(sample(1:6, 3, replace = TRUE))")
  },
  f2b = function(env) {
    assert_true(abs(get("p_exact_10", envir = env) - 0) < 1e-8, "p_exact_10 must be 0")
    assert_true(abs(get("cdf_at_15", envir = env) - 0.80) < 1e-6, "cdf_at_15 must be 0.80")
    assert_true(abs(get("ev_x", envir = env) - 7.0) < 1e-4, "ev_x must equal 7")
    assert_true(abs(get("var_x", envir = env) - 876.0) < 1e-3, "var_x must equal 876")
    assert_true(abs(get("sd_x", envir = env) - sqrt(876)) < 1e-3, "sd_x mismatch")
    assert_true(abs(get("ev_y", envir = env) - 4.0) < 1e-4, "ev_y = -3*E(X) + 25 = 4")
    assert_true(abs(get("sd_y", envir = env) - (3 * sqrt(876))) < 1e-3,
                "sd_y must equal |-3| * SD(X) > 0 (never negative)")
  },
  f3a = function(env) {
    obs <- get("obs_stat", envir = env)
    bt <- get("boot", envir = env)
    ci <- get("ci", envir = env)
    assert_true(is.data.frame(obs) && abs(obs$stat - 3.627667) < 1e-3,
                "obs_stat must be the mean of hrs_cool - hrs_warm")
    assert_true(is.data.frame(bt) && nrow(bt) == 1000,
                "boot must have 1000 bootstrap replicates")
    assert_true(all(c("lower_ci", "upper_ci") %in% names(ci)),
                "ci must be get_ci(level = 0.95, type = 'percentile')")
    lo <- ci$lower_ci
    hi <- ci$upper_ci
    assert_true(lo < obs$stat && hi > obs$stat,
                "the percentile interval must cover the observed mean")
    assert_true((hi - lo) > 0.4 && (hi - lo) < 2,
                "95% percentile interval width is off")
  },
  f3b = function(env) {
    obs <- get("obs_stat", envir = env)
    nd <- get("null_dist", envir = env)
    pg <- get("p_greater", envir = env)
    pb <- get("p_both", envir = env)
    assert_true(is.data.frame(obs) && abs(obs$stat - 3.9425) < 0.02,
                "obs_stat must be mean hours for B minus mean hours for A")
    assert_true(is.data.frame(nd) && nrow(nd) == 1000,
                "null_dist must have 1000 permutations")
    assert_true(is.data.frame(pg) && pg$p_value >= 0 && pg$p_value < 0.05,
                "direction = greater should be a small p-value")
    assert_true(is.data.frame(pb) && pb$p_value < 0.1 && pb$p_value + 1e-8 >= pg$p_value,
                "direction = both stays small and is at least the greater-tail p-value")
  },
  f4a = function(env) {
    tr <- get("train_err", envir = env)
    te <- get("test_err", envir = env)
    ybar <- mean(fuel_train$Y)
    ytil <- median(fuel_train$Y)
    assert_true(abs(tr$MSE_mean - mean((fuel_train$Y - ybar)^2)) < 1e-6,
                "Training MSE of the mean must be mean((Y - Y_bar)^2) on fuel_train")
    assert_true(abs(tr$MSE_median - mean((fuel_train$Y - ytil)^2)) < 1e-6,
                "Training MSE of the median must use the training median on both columns")
    assert_true(abs(te$MSE_mean - mean((fuel_test$Y - ybar)^2)) < 1e-6,
                "The test set must be scored with the training mean, not its own mean")
    assert_true(abs(te$MSE_median - mean((fuel_test$Y - ytil)^2)) < 1e-6,
                "The test set must be scored with the training median")
    assert_true(abs(tr$RMSE_mean - sqrt(tr$MSE_mean)) < 1e-6, "RMSE_mean = sqrt(MSE_mean)")
    assert_true(abs(te$RMSE_median - sqrt(te$MSE_median)) < 1e-6, "RMSE_median = sqrt(MSE_median)")
  },
  f4b = function(env) {
    tm <- get("train_metrics", envir = env)
    em <- get("test_metrics", envir = env)
    tr <- fuel_train
    te <- fuel_test
    tr$X_1_t <- (tr$X_1 - 70)^2
    te$X_1_t <- (te$X_1 - 70)^2
    ybar <- mean(tr$Y)
    fit <- lm(Y ~ X_1_t, data = tr)
    ptr <- predict(fit, newdata = tr)
    pte <- predict(fit, newdata = te)
    mse_tr <- mean((tr$Y - ptr)^2)
    mse_te <- mean((te$Y - pte)^2)
    assert_true(abs(tm$MSE - mse_tr) < 1e-4, "train MSE of lm(Y ~ X_1_t) mismatch")
    assert_true(abs(em$MSE - mse_te) < 1e-4, "test MSE of lm(Y ~ X_1_t) mismatch")
    assert_true(abs(tm$RMSE - sqrt(mse_tr)) < 1e-4, "train RMSE = sqrt(MSE)")
    assert_true(abs(tm$R2 - (1 - mse_tr / mean((tr$Y - ybar)^2))) < 1e-4,
                "R2 = 1 - MSE / mean((Y - Y_bar)^2), with Y_bar from the training set")
    assert_true(abs(em$R2 - (1 - mse_te / mean((te$Y - ybar)^2))) < 1e-4,
                "Test R2 must use the training mean in the baseline MSE")
  },
  f4c = function(env) {
    tr <- fuel_train
    te <- fuel_test
    tr$X_1_t <- (tr$X_1 - 70)^2
    te$X_1_t <- (te$X_1 - 70)^2
    ref1 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 1), data = tr)
    ref20 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 20), data = tr)
    r_tr1 <- sqrt(mean((tr$Y - predict(ref1, newdata = tr))^2))
    r_te1 <- sqrt(mean((te$Y - predict(ref1, newdata = te))^2))
    r_tr20 <- sqrt(mean((tr$Y - predict(ref20, newdata = tr))^2))
    r_te20 <- sqrt(mean((te$Y - predict(ref20, newdata = te))^2))
    assert_true(abs(get("rmse_train_d1", envir = env) - r_tr1) < 1e-3, "degree-1 training RMSE mismatch")
    assert_true(abs(get("rmse_test_d1", envir = env) - r_te1) < 1e-3, "degree-1 test RMSE mismatch")
    assert_true(abs(get("rmse_train_d20", envir = env) - r_tr20) < 1e-3, "degree-20 training RMSE mismatch")
    assert_true(abs(get("rmse_test_d20", envir = env) - r_te20) < 1e-3,
                "degree-20 test RMSE mismatch: use poly(X_4, 20)")
    assert_true(get("rmse_test_d20", envir = env) > get("rmse_test_d1", envir = env) &&
                get("rmse_train_d20", envir = env) < get("rmse_train_d1", envir = env),
                "Degree 20 must lower the training RMSE and raise the test RMSE")
  },
  f5a = function(env) {
    tr <- parts_train
    te <- parts_test
    p1 <- mean(tr$Y)
    yh_tr <- ifelse(rep(p1, nrow(tr)) > 0.5, 1, 0)
    yh_te <- ifelse(rep(p1, nrow(te)) > 0.5, 1, 0)
    cls <- function(y, yh) {
      tp <- sum(y == 1 & yh == 1); fp <- sum(y == 0 & yh == 1)
      tn <- sum(y == 0 & yh == 0); fn <- sum(y == 1 & yh == 0)
      c(MCR = (fp + fn) / (tp + fp + tn + fn), Recall = tp / (tp + fn))
    }
    got_tr <- get("train_cls", envir = env)
    got_te <- get("test_cls", envir = env)
    exp_tr <- cls(tr$Y, yh_tr)
    exp_te <- cls(te$Y, yh_te)
    assert_true(abs(got_tr$MCR - exp_tr["MCR"]) < 1e-6, "Training MCR of the baseline mismatch")
    assert_true(abs(got_tr$Recall - 0) < 1e-8, "Training recall of the baseline is 0")
    assert_true(is.nan(got_tr$Precision), "Training precision is NaN when no part is called defective")
    assert_true(abs(got_te$MCR - exp_te["MCR"]) < 1e-6, "Test MCR must use the training proportion")
    assert_true(abs(got_te$Recall - 0) < 1e-8, "Test recall of the baseline is 0")
  },
  f5b = function(env) {
    tr <- parts_train
    te <- parts_test
    fit <- glm(Y ~ X_1 + X_2 + X_3 + X_4, data = tr, family = "binomial")
    dec <- function(df) ifelse(predict(fit, newdata = df, type = "response") > 0.5, 1, 0)
    cls <- function(y, d) {
      tp <- sum(y == 1 & d == 1); fp <- sum(y == 0 & d == 1)
      tn <- sum(y == 0 & d == 0); fn <- sum(y == 1 & d == 0)
      prec <- if ((tp + fp) == 0) NaN else tp / (tp + fp)
      c(MCR = (fp + fn) / length(y), Precision = prec, Recall = tp / (tp + fn))
    }
    got_tr <- get("train_logit", envir = env)
    got_te <- get("test_logit", envir = env)
    exp_tr <- cls(tr$Y, dec(tr))
    exp_te <- cls(te$Y, dec(te))
    assert_true(abs(got_tr$MCR - exp_tr["MCR"]) < 1e-4, "Training MCR mismatch")
    assert_true(abs(got_tr$Recall - exp_tr["Recall"]) < 1e-4, "Training recall mismatch")
    assert_true(abs(got_te$MCR - exp_te["MCR"]) < 1e-4, "Test MCR mismatch")
    assert_true(abs(got_te$Precision - exp_te["Precision"]) < 1e-4, "Test precision mismatch")
    assert_true(abs(got_te$Recall - exp_te["Recall"]) < 1e-4, "Test recall mismatch")
    assert_true(get("model_all", envir = env)$family$family == "binomial",
                "model_all must use family = binomial")
  }
)

env <- new.env(parent = globalenv())
failed <- 0L
for (k in names(checks)) {
  ok <- tryCatch({
    exprs <- parse(text = paste(blocks[[k]], collapse = "\n"))
    for (ex in exprs) eval(ex, envir = env)
    checks[[k]](env)
    TRUE
  }, error = function(e) {
    cat(sprintf("%s: FAIL (%s)\n", k, conditionMessage(e)))
    FALSE
  })
  if (ok) cat(sprintf("%s: ok\n", k)) else failed <- failed + 1L
}
if (failed > 0L) { cat(sprintf("%d failed\n", failed)); quit(status = 1L) }
cat("all passed\n")
