# Checks for the exercises. Run from this folder:
#   Rscript tests.R exercises.R
#   Rscript tests.R ../solutions/solutions.R
suppressPackageStartupMessages({
  library(dplyr)
  library(tidyr)
  library(Matching)
})
clinic_observational <- read.csv("data/clinic_observational.csv")
mentorship_match <- read.csv("data/mentorship_match.csv")
study_habits_obs <- read.csv("data/study_habits_obs.csv")
grad_job <- read.csv("data/grad_job.csv")
clinic_obs <- clinic_observational
mentorship <- mentorship_match
study_obs <- study_habits_obs

target_file <- commandArgs(trailingOnly = TRUE)
src <- if (length(target_file) >= 1) target_file[1] else "exercises.R"
blocks <- list()
cur <- NULL
for (ln in readLines(src, warn = FALSE)) {
  m <- regmatches(ln, regexec("^# --- ([a-z0-9_]+) ---$", ln))[[1]]
  if (length(m) == 2) { cur <- m[2]; blocks[[cur]] <- character(0) }
  else if (!is.null(cur)) blocks[[cur]] <- c(blocks[[cur]], ln)
}

checks <- list(
  w1a = function(env) {
    if (!exists('by_visit', envir = env, inherits = FALSE)) return('Assign by_visit first; the fixed lines do this once every blank is filled.')
    x <- get('by_visit', envir = env)
    if (!all(c('mean_rec', 'n') %in% names(x))) return('The result needs the columns mean_rec and n.')
    if (nrow(x) != 2) return('There should be 2 rows, one per value of clinic_visit.')
    v <- x$mean_rec[x$clinic_visit == 1]
    if (abs(v - 69.59) > 0.01) return('The mean recovery of the patients with a visit should be about 69.59.')
    ''
  },
  w1b = function(env) {
    if (!exists('by_sev', envir = env, inherits = FALSE)) return('Assign by_sev first; the fixed lines do this once every blank is filled.')
    x <- get('by_sev', envir = env)
    if (nrow(x) != 6) return('There should be 6 rows: group by severity and clinic_visit.')
    v <- x$mean_rec[x$severity == 'Severe' & x$clinic_visit == 1]
    if (length(v) != 1 || abs(v - 56.32) > 0.01) return('Severe patients with a visit should have mean 56.32.')
    ''
  },
  w1c = function(env) {
    if (!exists('by_sev_65', envir = env, inherits = FALSE)) return('Assign by_sev_65 first; the fixed lines do this once every blank is filled.')
    x <- get('by_sev_65', envir = env)
    if (sum(x$n) != 66) return('There should be 66 patients aged 65 or younger.')
    v <- x$n[x$severity == 'Severe' & x$clinic_visit == 1]
    if (length(v) != 1 || v != 12) return('There should be 12 treated Severe patients aged 65 or younger.')
    ''
  },
  w2a = function(env) {
    if (!exists('prior_bal', envir = env, inherits = FALSE)) return('Assign prior_bal first; the fixed lines do this once every blank is filled.')
    x <- get('prior_bal', envir = env)
    if (!all(c('mean_prior', 'var_prior') %in% names(x))) return('The result needs the columns mean_prior and var_prior.')
    t <- x[x$mentorship == 1, ]
    if (abs(t$mean_prior - 2.8942) > 0.001) return('The mentored mean prior GPA should be about 2.894.')
    if (abs(t$var_prior - 0.08643) > 0.0005) return('The mentored variance should be about 0.0864; use var().')
    ''
  },
  w2b = function(env) {
    if (!exists('matched', envir = env, inherits = FALSE)) return('Assign matched first; the fixed lines do this once every blank is filled.')
    x <- get('matched', envir = env)
    if (any(x$n != 12)) return('The matched sample should have 12 mentored students and 12 controls; drop the rows whose pair is missing.')
    d <- x$mean_term[x$mentorship == 1] - x$mean_term[x$mentorship == 0]
    if (abs(d - 0.3275) > 0.001) return('Mentored minus matched controls should be about 0.3275.')
    ''
  },
  w2c = function(env) {
    if (!exists('m_post', envir = env, inherits = FALSE)) return('Assign m_post first; the fixed lines do this once every blank is filled.')
    x <- get('m_post', envir = env)
    cf <- coef(x)
    if (!('office_hours' %in% names(cf))) return('The second model needs office_hours added.')
    if (abs(cf[['mentorship']] - 0.1974) > 0.001) return('With office_hours added, the mentorship coefficient should be about 0.197; keep the three pre-term covariates.')
    ''
  },
  w3a = function(env) {
    if (!exists('out', envir = env, inherits = FALSE)) return('Assign out first; the fixed lines do this once every blank is filled.')
    x <- get('out', envir = env)
    if (abs(x$est - 0.4) > 0.001) return('The estimate should be 0.4. Tr is the treatment column and Weight = 1 scales each covariate by its standard deviation.')
    ''
  },
  w4 = function(env) {
    if (!exists('lab_est', envir = env, inherits = FALSE)) return('Assign lab_est first; the fixed lines do this once every blank is filled.')
    x <- get('lab_est', envir = env)
    e <- as.vector(x)[1]
    if (abs(e + 2.01) < 0.05) return('This is the raw difference in means; attendees differ from the others before the term.')
    if (abs(e - 2.28) < 0.1) return('This uses every student, including high scorers whom no attendee resembles; restrict to the overlap in prior_score first.')
    if (e < 4.0 || e > 5.3) return('Compare like with like: adjust for or match on prior_score and job_hours, among students inside the range of prior scores where both groups occur.')
    env2 <- new.env(parent = globalenv())
    env2$study_obs <- transform(study_obs, final_score = final_score + dropin_lab)
    eval(parse(text = .code), envir = env2)
    if (abs(as.vector(env2$lab_est)[1] - (e + 1)) > 0.05) return('Compute lab_est from study_obs instead of typing a number: when every attendee scores one point more, the estimate should rise by 1.')
    ''
  }
)

n_pass <- 0
for (k in names(checks)) {
  code <- paste(blocks[[k]], collapse = "\n")
  env <- new.env(parent = globalenv())
  .env <- env
  .code <- code
  res <- tryCatch({
    invisible(capture.output(eval(parse(text = code), envir = env)))
    checks[[k]](env)
  }, error = function(e) paste("R error or blank left:", conditionMessage(e)))
  if (identical(res, "")) { n_pass <- n_pass + 1; cat(k, ": PASS\n") } else cat(k, ": FAIL -", res, "\n")
}
cat(n_pass, "/", length(checks), "passed\n")
