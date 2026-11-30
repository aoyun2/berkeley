# Offline behavioral checks for STAT 20 Week 15 exercises.
# Run locally with Rscript (with tidyverse installed) after sourcing exercises or solutions.
suppressPackageStartupMessages(library(tidyverse))
clinic_obs <- read_csv("data/clinic_observational.csv", show_col_types = FALSE)
mentorship <- read_csv("data/mentorship_match.csv", show_col_types = FALSE)
study_obs <- read_csv("data/study_habits_obs.csv", show_col_types = FALSE)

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
  w1a = function(env) {
    assert_true(exists('clinic_naive', envir = env), 'Assign clinic_naive')
    assert_true(exists('clinic_strata', envir = env), 'Assign clinic_strata')
    assert_true(exists('clinic_cs', envir = env) && exists('clinic_cs_att', envir = env), 'Assign clinic_cs and clinic_cs_att')
    cn <- get('clinic_naive', envir = env)
    assert_true(is.numeric(cn) && abs(cn - (-3.11375)) < 0.05, 'clinic_naive mismatch')
    cs <- get('clinic_strata', envir = env)
    assert_true(nrow(cs) == 6 && all(c('severity', 'clinic_visit', 'mean_rec') %in% names(cs)), 'clinic_strata must have 6 rows')
    ccs <- get('clinic_cs', envir = env)
    assert_true(nrow(ccs) == 66 && max(ccs$age) <= 65, 'clinic_cs must filter to common support age <= 65 (66 rows)')
    att <- get('clinic_cs_att', envir = env)
    assert_true(is.numeric(att) && length(att) == 1 && abs(att - 6.19706) < 0.05, 'clinic_cs_att must equal treated-weighted ATT (~ +6.20)')
  },
  w1b = function(env) {
    assert_true(exists('calc_smd', envir = env, inherits = FALSE), 'Define calc_smd in w1b')
    fn <- get('calc_smd', envir = env)
    assert_true(is.function(fn) && abs(fn(c(2,4,6,8), c(5,7,9,11)) - (-1.161895)) < 0.01, 'calc_smd must use pooled sample variance')
    assert_true(exists('smd_age', envir = env) && exists('smd_severe', envir = env), 'Assign smd_age and smd_severe')
    assert_true(exists('m_clinic_cs', envir = env), 'Fit m_clinic_cs')
    sa <- get('smd_age', envir = env); ss <- get('smd_severe', envir = env)
    assert_true(abs(sa - 0.8770) < 0.02, 'smd_age must use pooled sample variance (~ +0.877)')
    assert_true(abs(ss - 0.5790) < 0.02, 'smd_severe mismatch (~ +0.579)')
    mc <- get('m_clinic_cs', envir = env)
    assert_true('clinic_visit' %in% names(coef(mc)) && abs(unname(coef(mc)['clinic_visit']) - 6.5762) < 0.05, 'm_clinic_cs clinic_visit slope mismatch')
  },
  w2a = function(env) {
    assert_true(exists('calc_smd', envir = env), 'Run or fix w1b to define calc_smd first')
    assert_true(exists('ment_naive', envir = env), 'Assign ment_naive')
    assert_true(exists('smd_gpa_pre', envir = env) && exists('smd_fg_pre', envir = env) && exists('smd_units_pre', envir = env), 'Assign pre-matching SMDs')
    mn <- get('ment_naive', envir = env)
    assert_true(abs(mn - (-0.04683)) < 0.02, 'ment_naive mismatch')
    assert_true(abs(get('smd_gpa_pre', envir = env) - (-0.8544)) < 0.02, 'smd_gpa_pre mismatch')
    assert_true(abs(get('smd_fg_pre', envir = env) - 0.3315) < 0.02, 'smd_fg_pre mismatch')
    assert_true(abs(get('smd_units_pre', envir = env) - (-0.6960)) < 0.02, 'smd_units_pre mismatch')
  },
  w2b = function(env) {
    assert_true(exists('calc_smd', envir = env), 'Run or fix w1b to define calc_smd first')
    assert_true(exists('matched_c', envir = env) && exists('matched_att', envir = env), 'Assign matched_c and matched_att')
    mc <- get('matched_c', envir = env)
    td <- get('treated_df', envir = env)
    assert_true(nrow(mc) == 12 && length(unique(mc$student_id)) == 12, 'matched_c must contain 12 unique control students (without replacement)')
    assert_true(all(mc$first_gen == td$first_gen) && max(abs(mc$prior_gpa - td$prior_gpa)) < 0.1, 'matched_c must match treated_df within first_gen on prior_gpa')
    assert_true(abs(get('smd_gpa_post', envir = env)) < 0.05 && abs(get('smd_fg_post', envir = env)) < 1e-6 && abs(get('smd_units_post', envir = env)) < 0.1, 'All post-matching SMDs must satisfy |SMD| < 0.1')
    ma <- get('matched_att', envir = env)
    assert_true(is.numeric(ma) && length(ma) == 1 && abs(ma - 0.3275) < 0.02, 'matched_att mismatch (~ +0.3275)')
  },
  w3a = function(env) {
    assert_true(exists('m_ment_pre', envir = env) && exists('m_ment_post', envir = env), 'Fit m_ment_pre and m_ment_post')
    b_pre <- unname(coef(get('m_ment_pre', envir = env))['mentorship'])
    b_post <- unname(coef(get('m_ment_post', envir = env))['mentorship'])
    assert_true(abs(b_pre - 0.3259) < 0.02, 'm_ment_pre mentorship slope mismatch (~ +0.326)')
    assert_true(abs(b_post - 0.1974) < 0.02, 'm_ment_post must include post-treatment office_hours (~ +0.197)')
  },
  w3b = function(env) {
    assert_true(exists('matched_att', envir = env) && abs(get('matched_att', envir = env) - 0.3275) < 0.02, 'Run or fix w2b so matched_att ~ 0.3275 first')
    assert_true(exists('att_adj', envir = env) && exists('gamma_star', envir = env), 'Assign att_adj and gamma_star')
    aa <- get('att_adj', envir = env); gs <- get('gamma_star', envir = env)
    assert_true(length(aa) == 5 && abs(aa[1] - 0.3275) < 0.01 && abs(aa[5] - (-0.0725)) < 0.01, 'att_adj values mismatch across gammas')
    assert_true(is.numeric(gs) && length(gs) == 1 && abs(gs - 1.31) < 0.03, 'gamma_star tipping point mismatch (~ 1.31)')
  },
  w4 = function(env) {
    assert_true(exists('lab_est', envir = env), 'Assign numeric scalar lab_est')
    le <- unname(get('lab_est', envir = env))
    assert_true(is.numeric(le) && length(le) == 1, 'lab_est must be a single number')
    assert_true(le > 0, 'lab_est is negative: check confounding and common-support filtering rather than taking the naive difference (-2.01)')
    assert_true(abs(le - 5.0045) < 0.90, 'lab_est does not match a valid common-support adjusted estimate (~ +4.2 to +5.0)')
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
