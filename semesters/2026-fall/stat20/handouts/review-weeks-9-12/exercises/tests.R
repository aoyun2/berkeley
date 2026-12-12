# Offline behavioral checks for STAT 20 exercises.
# Run locally with Rscript (with tidyverse installed) after sourcing exercises or solutions.
suppressPackageStartupMessages({
  library(tidyverse)
  library(infer)
  library(broom)
})
icecream <- read_csv("data/icecream.csv", show_col_types = FALSE)
new_icecream <- read_csv("data/new_icecream.csv", show_col_types = FALSE)
driving <- read_csv("data/driving.csv", show_col_types = FALSE)
new_driving <- read_csv("data/new_driving.csv", show_col_types = FALSE)
cars_train <- read_csv("data/cars_train.csv", show_col_types = FALSE)
cars_test <- read_csv("data/cars_test.csv", show_col_types = FALSE)
penguins_sample <- read_csv("data/penguins_sample.csv", show_col_types = FALSE)
resumes <- read_csv("data/resumes.csv", show_col_types = FALSE)

assert_true <- function(cond, msg) {
  if (!isTRUE(cond)) stop(msg, call. = FALSE)
}

target_file <- commandArgs(trailingOnly = TRUE)
src <- if (length(target_file) >= 1) target_file[1] else 'exercises.R'
blocks <- list()
cur <- NULL
for (ln in readLines(src, warn = FALSE)) {
  m <- regmatches(ln, regexec('^# --- ([a-z0-9_]+) ---$', ln))[[1]]
  if (length(m) == 2) { cur <- m[2]; blocks[[cur]] <- character(0) }
  else if (!is.null(cur)) { blocks[[cur]] <- c(blocks[[cur]], ln) }
}

checks <- list(
  c1a = function(env) {
    assert_true(exists('ice_summary', envir = env) && exists('m_ice', envir = env), 'Assign ice_summary and m_ice')
    isum <- get('ice_summary', envir = env)
    assert_true(all(c('mean_temp','mean_cones','r') %in% names(isum)), 'ice_summary needs mean_temp, mean_cones, r')
    assert_true(abs(isum$mean_temp[1] - 79.41667) < 0.01 && abs(isum$r[1] - 0.99864) < 0.001, 'ice_summary values wrong')
    mi <- get('m_ice', envir = env)
    assert_true(abs(coef(mi)[['temp_f']] - 5.08334) < 0.001, 'm_ice should predict cones from temp_f')
  },
  c1b = function(env) {
    assert_true(exists('new_eval', envir = env) && exists('ice_test_rmse', envir = env), 'Assign new_eval and ice_test_rmse')
    rmse_val <- get('ice_test_rmse', envir = env)
    assert_true(is.numeric(rmse_val) && length(rmse_val) == 1 && abs(rmse_val - 1.87777) < 0.005, 'ice_test_rmse is not the RMSE of the four test residuals')
  },
  c2a = function(env) {
    assert_true(exists('m_lin', envir = env) && exists('m_quad', envir = env), 'Assign m_lin and m_quad')
    mq <- get('m_quad', envir = env)
    cf <- coef(mq)
    assert_true(!any(is.na(cf)), 'm_quad has an NA coefficient: a term repeats another term')
    assert_true(length(cf) == 4 && 'wet_road' %in% names(cf) && summary(mq)$r.squared > 0.999, 'm_quad needs a degree-2 polynomial in speed plus wet_road')
  },
  c2b = function(env) {
    assert_true(exists('stop_rmse', envir = env), 'Assign stop_rmse')
    sr <- get('stop_rmse', envir = env)
    assert_true(abs(sr$lin_test_rmse[1] - 8.031609) < 0.005 && abs(sr$quad_test_rmse[1] - 0.994606) < 0.005, 'stop_rmse values mismatch')
  },
  c3a = function(env) {
    assert_true(exists('m_car_add', envir = env) && exists('m_car_int', envir = env), 'Assign m_car_add and m_car_int')
    ma <- get('m_car_add', envir = env); mi <- get('m_car_int', envir = env)
    assert_true(abs(summary(ma)$r.squared - 0.9750) < 0.002 && length(coef(ma)) == 4, 'm_car_add should use age_yr, mileage_k, and hybrid with no interaction')
    assert_true('age_yr:hybrid' %in% names(coef(mi)) && length(coef(mi)) == 5, 'm_car_int should add only the age_yr:hybrid interaction')
  },
  c3b = function(env) {
    assert_true(exists('test_rmse', envir = env) && exists('train_over', envir = env), 'Assign train_over and test_rmse')
    tr <- get('train_over', envir = env); te <- get('test_rmse', envir = env)
    assert_true(abs(tr$RMSE[1] - 0.41459) < 0.005, 'train_over mismatch')
    assert_true(abs(te$over_test[1] - 0.95313) < 0.005 && abs(te$int_test[1] - 0.91269) < 0.005, 'over_test should be the RMSE of m_car_over on cars_test')
  },
  c4a = function(env) {
    assert_true(exists('peng_summary', envir = env), 'Assign peng_summary')
    ps <- get('peng_summary', envir = env)
    assert_true(nrow(ps) == 3 && all(c('mean_bill','sd_bill') %in% names(ps)), 'peng_summary needs one row per species with mean_bill and sd_bill')
    assert_true(abs(ps$mean_bill[ps$species == 'Adelie'] - 38.51667) < 0.005 && abs(ps$sd_bill[ps$species == 'Adelie'] - 2.48261) < 0.005, 'Adelie mean_bill or sd_bill mismatch')
  },
  c4b = function(env) {
    assert_true(exists('boot_means', envir = env) && exists('ci_adelie', envir = env), 'Assign boot_means and ci_adelie')
    bm <- get('boot_means', envir = env); ci <- get('ci_adelie', envir = env)
    assert_true(nrow(bm) == 1000, 'Need 1000 bootstrap replicates')
    assert_true(sd(bm$stat) > 0.25, 'The bootstrap means barely vary: resamples must be drawn with replacement')
    assert_true(abs(ci$lower_ci[1] - 37.05792) < 0.005 && abs(ci$upper_ci[1] - 39.81708) < 0.005, 'With set.seed(20), the interval does not match the mean of bootstrap resamples')
  },
  c5a = function(env) {
    assert_true(exists('m_log', envir = env) && exists('p_new', envir = env), 'Assign m_log and p_new')
    ml <- get('m_log', envir = env); pn <- get('p_new', envir = env)
    assert_true(ml$family$family == 'binomial' && length(coef(ml)) == 3, 'm_log should be a logistic regression on exp_years and honors')
    assert_true(all(pn > 0 & pn < 1), 'p_new should be probabilities: use type = "response"')
    assert_true(abs(pn[[1]] - 0.75006) < 0.0005 && abs(pn[[2]] - 0.12451) < 0.0005, 'p_new values mismatch')
  },
  c5b = function(env) {
    assert_true(exists('cls_metrics', envir = env), 'Assign cls_metrics')
    cm <- get('cls_metrics', envir = env)
    assert_true(all(c('MCR','Precision','Recall') %in% names(cm)), 'cls_metrics needs MCR, Precision, Recall')
    assert_true(abs(cm$MCR[1] - 0.275) < 1e-4 && abs(cm$Precision[1] - 0.7272727) < 1e-4 && abs(cm$Recall[1] - 0.7619048) < 1e-4, 'cls_metrics values wrong')
  },
  c6 = function(env) {
    assert_true(exists('th_c6', envir = env) && exists('c6_metrics', envir = env), 'Assign th_c6 and c6_metrics')
    th <- get('th_c6', envir = env); cm <- get('c6_metrics', envir = env)
    assert_true(length(th) == 1 && th %in% c(0.3, 0.5, 0.7), 'Choose th_c6 from {0.3, 0.5, 0.7}')
    assert_true(cm$Recall[1] >= 0.85, 'Recall at this cutoff is below 0.85')
    assert_true(abs(th - 0.3) < 1e-9 && abs(cm$Precision[1] - 0.6551724) < 1e-4, 'c6_metrics mismatch')
  }
)

env <- new.env(parent = globalenv())
failed <- 0L
for (k in names(checks)) {
  ok <- tryCatch({
    exprs <- parse(text = paste(blocks[[k]], collapse = '\n'))
    for (ex in exprs) eval(ex, envir = env)
    checks[[k]](env)
    TRUE
  }, error = function(e) {
    cat(sprintf('%s: FAIL (%s)\n', k, conditionMessage(e)))
    FALSE
  })
  if (ok) cat(sprintf('%s: ok\n', k)) else failed <- failed + 1L
}
if (failed > 0L) { cat(sprintf('%d failed\n', failed)); quit(status = 1L) }
cat('all passed\n')
