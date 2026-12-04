# Offline behavioral checks for STAT 20 Final Exam Review exercises (12 tasks).
# Run locally with Rscript (with tidyverse installed) after editing practice.R:
#   Rscript tests.R practice.R
#   Rscript tests.R ../solutions/solutions.R
suppressPackageStartupMessages(library(tidyverse))

course_surveys  <- read_csv("datasets/course_surveys.csv", show_col_types = FALSE)
warranty_pmf    <- read_csv("datasets/warranty_pmf.csv", show_col_types = FALSE)
battery_pairs   <- read_csv("datasets/battery_pairs.csv", show_col_types = FALSE)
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
    assert_true(abs(get("obs_paired_diff", envir = env) - 3.627667) < 1e-3, "obs_paired_diff mismatch")
    bd <- get("boot_paired_diffs", envir = env)
    ci <- unname(get("boot_ci_95", envir = env))
    assert_true(length(bd) == 1000 && sd(bd) > 0.12 && sd(bd) < 0.45,
                "boot_paired_diffs must resample n_cells row indices with replace = TRUE (preserving pairs)")
    assert_true(length(ci) == 2 && abs(ci[1] - 3.13) < 0.35 && abs(ci[2] - 4.13) < 0.35,
                "boot_ci_95 must use probs = c(0.025, 0.975)")
  },
  f3b = function(env) {
    assert_true(abs(get("obs_diff", envir = env) - 3.9425) < 0.02, "obs_diff mismatch")
    pd <- get("perm_diffs", envir = env)
    assert_true(length(pd) == 1000 && sd(pd) > 1.0,
                "perm_diffs must shuffle type labels with replace = FALSE")
    p1 <- get("perm_p_one", envir = env)
    p2 <- get("perm_p_two", envir = env)
    assert_true(is.numeric(p1) && p1 > 0 && p1 < 0.03, "perm_p_one should be ~0.006-0.015")
    assert_true(abs(p2 - min(1, 2 * p1)) < 1e-6, "perm_p_two must equal min(1, 2 * perm_p_one)")
  },
  f4a = function(env) {
    tr <- get("train_df", envir = env); te <- get("test_df", envir = env)
    assert_true(nrow(tr) == 56 && nrow(te) == 24 &&
                length(unique(tr$house_id)) == 56 &&
                length(intersect(tr$house_id, te$house_id)) == 0,
                "Use slice_sample(n = 56, replace = FALSE) and keep disjoint 24-row test_df")
    assert_true(get("train_mse_poly", envir = env) < get("train_mse_lin", envir = env),
                "Overfitted m_poly must achieve lower training MSE than m_lin")
    assert_true(get("test_mse_poly", envir = env) > get("test_mse_lin", envir = env),
                "Overfitted m_poly must achieve higher test MSE than m_lin")
    expected_r1 <- te$price_k[1] - unname(predict(get("m_lin", envir = env), newdata = te)[1])
    assert_true(abs(get("first_test_resid", envir = env) - expected_r1) < 1e-4,
                "first_test_resid must equal obs - pred (not pred - obs)")
  },
  f4b = function(env) {
    assert_true(exists("train_df", envir = env) && exists("test_df", envir = env),
                "Run task 4a first to define train_df and test_df")
    te <- get("test_df", envir = env)
    mhv <- get("m_hv", envir = env)
    assert_true(mhv$family$family == "binomial", "m_hv must use family = 'binomial'")
    pt <- get("p_test", envir = env)
    assert_true(all(pt >= 0 & pt <= 1), "Use predict(..., type = 'response') so p_test lies in [0, 1]")
    p_te <- predict(mhv, newdata = te, type = "response")
    yh <- as.integer(p_te >= 0.5); yt <- te$high_value
    tp <- sum(yt == 1 & yh == 1); fp <- sum(yt == 0 & yh == 1)
    fn <- sum(yt == 1 & yh == 0); tn <- sum(yt == 0 & yh == 0)
    cm <- get("cls_metrics", envir = env)
    assert_true(abs(cm["accuracy"] - (tp + tn) / length(yt)) < 1e-4, "accuracy = (TP+TN)/n mismatch")
    assert_true(abs(cm["misclass"] - (fp + fn) / length(yt)) < 1e-4, "misclass = (FP+FN)/n mismatch")
    assert_true(abs(cm["precision"] - tp / (tp + fp)) < 1e-4, "precision = TP/(TP+FP) mismatch")
    assert_true(abs(cm["recall"] - tp / (tp + fn)) < 1e-4, "recall = TP/(TP+FN) mismatch")
  },
  f4c = function(env) {
    assert_true(exists("test_mse_lin", envir = env) && exists("p_test", envir = env),
                "Run tasks 4a and 4b first")
    te <- get("test_df", envir = env)
    tml <- get("test_mse_lin", envir = env)
    tmb <- mean((te$price_k - mean(te$price_k))^2)
    r2u <- get("test_r2_lin", envir = env)
    r2e <- get("test_r2_eur", envir = env)
    tme <- get("test_mse_eur", envir = env)
    assert_true(abs(r2u - (1 - tml / tmb)) < 1e-4, "test_r2_lin = 1 - test_mse_lin / test_mse_base mismatch")
    assert_true(abs(tme - (0.92^2 * tml)) < 1e-3, "test_mse_eur must equal 0.92^2 * test_mse_lin")
    assert_true(abs(r2e - r2u) < 1e-6, "Dimensionless R^2 must be unchanged under currency scaling")
    pt <- get("p_test", envir = env)
    yh07 <- as.integer(pt >= 0.7); yt <- te$high_value
    tp07 <- sum(yt == 1 & yh07 == 1); fp07 <- sum(yt == 0 & yh07 == 1); fn07 <- sum(yt == 1 & yh07 == 0)
    assert_true(abs(get("precision_07", envir = env) - tp07 / (tp07 + fp07)) < 1e-4, "precision_07 mismatch")
    assert_true(abs(get("recall_07", envir = env) - tp07 / (tp07 + fn07)) < 1e-4, "recall_07 mismatch")
  },
  f5a = function(env) {
    assert_true(abs(get("tut_naive", envir = env) - (-2.453167)) < 0.05, "tut_naive mismatch")
    assert_true(abs(get("smd_pre_score_pre", envir = env) - (-0.5567)) < 0.03, "smd_pre_score_pre mismatch")
    assert_true(abs(get("smd_work_pre", envir = env) - 0.7756) < 0.03, "smd_work_pre mismatch")
    tcs <- get("tut_cs", envir = env)
    assert_true(nrow(tcs) == 51 && max(tcs$pre_score) <= 75.8,
                "tut_cs must filter to treated pre_score common support (51 rows)")
    mc <- get("matched_c", envir = env)
    assert_true(nrow(mc) == 20 && length(unique(mc$student_id)) == 20,
                "matched_c must have 20 unique control rows without replacement")
    assert_true(abs(get("smd_pre_score_post", envir = env)) < 0.1 &&
                abs(get("smd_work_post", envir = env)) < 0.1,
                "Post-matching SMDs must both satisfy |SMD| < 0.1")
    assert_true(abs(get("matched_att", envir = env) - 4.245) < 0.05, "matched_att mismatch")
  },
  f5b = function(env) {
    assert_true(exists("tut_cs", envir = env) && exists("matched_att", envir = env),
                "Run task 5a first to define tut_cs and matched_att")
    cs_est <- get("tut_cs_est", envir = env)
    med_tr <- get("tut_med_trap", envir = env)
    assert_true(is.numeric(cs_est) && cs_est > 3.5 && cs_est < 5.2,
                "tut_cs_est must recover positive common-support estimate (~ +4.29)")
    assert_true(is.numeric(med_tr) && med_tr < 1.2,
                "tut_med_trap must show mediator shrinkage (~ +0.51) when post_study_hours is added")
    ma <- get("matched_att", envir = env)
    asens <- get("att_sens", envir = env)
    gstar <- get("gamma_star", envir = env)
    assert_true(length(asens) == 5 && max(abs(asens - (ma - c(0, 2, 4, 6, 8) * 0.30))) < 1e-4,
                "att_sens must equal matched_att - gammas * 0.30")
    assert_true(is.numeric(gstar) && length(gstar) == 1 && abs(gstar - (ma / 0.30)) < 1e-4,
                "gamma_star must equal matched_att / 0.30 (~ 14.15)")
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
