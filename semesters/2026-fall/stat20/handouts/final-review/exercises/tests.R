# Offline behavioral checks for STAT 20 Final Exam Review exercises.
# Run locally with Rscript (with tidyverse installed) after editing practice.R:
#   Rscript tests.R practice.R
#   Rscript tests.R ../solutions/solutions.R
suppressPackageStartupMessages(library(tidyverse))

course_surveys  <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
battery_lot     <- read_csv("datasets/battery_lot.csv", show_col_types = FALSE)
housing_predict <- read_csv("datasets/housing_predict.csv", show_col_types = FALSE)
tutoring_obs    <- read_csv("datasets/tutoring_obs.csv", show_col_types = FALSE)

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
    assert_true(abs(ms$mean_final[ms$major == "Data"] - 84.47333) < 0.05 &&
                ms$n[ms$major == "Econ"] == 9,
                "major_summary must filter study_hours >= 6 before summarizing")
    assert_true(nrow(so) == 2 && abs(so$oh_rate[so$section == "Morning"] - (13/30)) < 1e-4,
                "section_oh oh_rate mismatch")
  },
  f1b = function(env) {
    assert_true(abs(get("p_joint_morn_oh", envir = env) - (13/60)) < 1e-4, "p_joint_morn_oh = 13/60")
    assert_true(abs(get("p_oh_given_morn", envir = env) - (13/30)) < 1e-4, "p_oh_given_morn = 13/30")
    assert_true(abs(get("p_morn_given_oh", envir = env) - (13/38)) < 1e-4, "p_morn_given_oh = 13/38")
    assert_true(abs(get("p_marg_oh", envir = env) - (38/60)) < 1e-4, "p_marg_oh = 38/60")
    assert_true(abs(get("mean_final", envir = env) - 80.205) < 0.05, "mean_final mismatch")
  },
  f2a = function(env) {
    assert_true(abs(get("p_binom_6", envir = env) - 0.2508227) < 1e-4, "p_binom_6 mismatch")
    assert_true(abs(get("p_hyper_6", envir = env) - 0.3058471) < 1e-4, "p_hyper_6 mismatch")
    sd3 <- get("sim_dice_3", envir = env)
    assert_true(length(sd3) == 3000 && min(sd3) >= 3 && max(sd3) <= 18,
                "sim_dice_3 must simulate 3000 sums of 3 dice")
    assert_true(abs(mean(sd3) - 10.5) < 0.25 && abs(var(sd3) - 8.75) < 0.9,
                "sim_dice_3 mean (~10.5) or variance (~8.75) wrong: use sum(sample(1:6, 3, replace = TRUE))")
  },
  f2b = function(env) {
    bm <- get("boot_means", envir = env)
    ci <- unname(get("boot_ci_95", envir = env))
    assert_true(length(bm) == 1000 && sd(bm) > 0.35,
                "boot_means needs 1000 replicates with replace = TRUE")
    assert_true(length(ci) == 2 && abs(ci[1] - (18.51375 - 1.96 * 0.8013)) < 0.50 &&
                abs(ci[2] - (18.51375 + 1.96 * 0.8013)) < 0.50,
                "boot_ci_95 must use 2.5th and 97.5th quantiles")
    assert_true(abs(get("obs_diff", envir = env) - 3.9425) < 0.02, "obs_diff mismatch")
    pv <- get("perm_p_val", envir = env)
    assert_true(is.numeric(pv) && pv > 0 && pv < 0.05, "perm_p_val should be two-sided (~0.012)")
  },
  f3a = function(env) {
    tr <- get("train_df", envir = env); te <- get("test_df", envir = env)
    assert_true(nrow(tr) == 48 && nrow(te) == 32 &&
                length(unique(tr$house_id)) == 48 &&
                length(intersect(tr$house_id, te$house_id)) == 0,
                "Use slice_sample(n = 48, replace = FALSE) and keep disjoint 32-row test_df")
    assert_true(get("train_mse_poly", envir = env) < get("train_mse_lin", envir = env),
                "Overfitted m_poly must achieve lower training MSE than m_lin")
    assert_true(get("test_mse_poly", envir = env) > get("test_mse_lin", envir = env),
                "Overfitted m_poly must achieve higher test MSE than m_lin")
    expected_r1 <- te$price_k[1] - unname(predict(get("m_lin", envir = env), newdata = te)[1])
    assert_true(abs(get("first_test_resid", envir = env) - expected_r1) < 1e-4,
                "first_test_resid must equal obs - pred (not pred - obs)")
  },
  f3b = function(env) {
    te <- get("test_df", envir = env)
    mhv <- get("m_hv", envir = env)
    assert_true(mhv$family$family == "binomial", "m_hv must use family = 'binomial'")
    p_te <- predict(mhv, newdata = te, type = "response")
    yh <- as.integer(p_te >= 0.5); yt <- te$high_value
    tp <- sum(yt == 1 & yh == 1); fp <- sum(yt == 0 & yh == 1); fn <- sum(yt == 1 & yh == 0)
    cm <- get("cls_metrics", envir = env)
    assert_true(abs(cm["misclass"] - mean(yt != yh)) < 1e-4, "misclass = (FP+FN)/n mismatch")
    assert_true(abs(cm["precision"] - tp / (tp + fp)) < 1e-4, "precision = TP/(TP+FP) mismatch")
    assert_true(abs(cm["recall"] - tp / (tp + fn)) < 1e-4, "recall = TP/(TP+FN) mismatch")
  },
  f4a = function(env) {
    assert_true(abs(get("tut_naive", envir = env) - (-2.453167)) < 0.05, "tut_naive mismatch")
    assert_true(abs(get("smd_pre_score_pre", envir = env) - (-0.5567)) < 0.03, "smd_pre_score_pre mismatch")
    assert_true(abs(get("smd_work_pre", envir = env) - 0.7756) < 0.03, "smd_work_pre mismatch")
    mc <- get("matched_c", envir = env)
    assert_true(nrow(mc) == 20 && length(unique(mc$student_id)) == 20,
                "matched_c must have 20 unique control rows without replacement")
    assert_true(abs(get("smd_pre_score_post", envir = env)) < 0.1 &&
                abs(get("smd_work_post", envir = env)) < 0.1,
                "Post-matching SMDs must both satisfy |SMD| < 0.1")
    assert_true(abs(get("matched_att", envir = env) - 4.55) < 0.05, "matched_att mismatch")
  },
  f4b = function(env) {
    cs_est <- get("tut_cs_est", envir = env)
    med_tr <- get("tut_med_trap", envir = env)
    assert_true(is.numeric(cs_est) && cs_est > 3.5 && cs_est < 5.2,
                "tut_cs_est must recover positive common-support estimate (~ +4.29)")
    assert_true(is.numeric(med_tr) && med_tr < 1.2,
                "tut_med_trap must show mediator shrinkage (~ +0.51) when post_study_hours is added")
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
