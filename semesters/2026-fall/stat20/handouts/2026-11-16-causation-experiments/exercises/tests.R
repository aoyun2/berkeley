# Checks for the exercises. Run from this folder:
#   Rscript tests.R exercises.R
#   Rscript tests.R ../solutions/solutions.R
suppressPackageStartupMessages({
  library(dplyr)
  library(infer)
})
salaries <- read.csv("data/salaries.csv")
notes_study <- read.csv("data/notes_study.csv")
gym_warmup <- read.csv("data/gym_warmup.csv")
outreach_sim <- read.csv("data/outreach_sim.csv")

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
    if (!exists('sal_by_group', envir = env, inherits = FALSE)) return('Assign sal_by_group first; the fixed lines do this once every blank is filled.')
    x <- get('sal_by_group', envir = env)
    if (!all(c('group', 'mean_sal', 'n') %in% names(x))) return('The result needs the columns group, mean_sal and n.')
    if (nrow(x) != 2) return('There should be one row per group (2 rows). Group by group only.')
    b <- x$mean_sal[x$group == 'Group_B']
    if (abs(b - 106.6667) > 0.01) return('The mean salary of Group_B should be about 106.67; check the column you average.')
    ''
  },
  w1b = function(env) {
    if (!exists('sal_by_dept', envir = env, inherits = FALSE)) return('Assign sal_by_dept first; the fixed lines do this once every blank is filled.')
    x <- get('sal_by_dept', envir = env)
    if (nrow(x) != 4) return('There should be 4 rows, one per department and group. Group by both dept and group.')
    ob <- x$mean_sal[x$dept == 'Operations' & x$group == 'Group_B']
    if (length(ob) != 1 || abs(ob - 93.7929) > 0.01) return('The mean salary of Group_B in Operations should be about 93.79.')
    ''
  },
  w1c = function(env) {
    if (!exists('m_sal', envir = env, inherits = FALSE)) return('Assign m_sal first; the fixed lines do this once every blank is filled.')
    x <- get('m_sal', envir = env)
    cf <- coef(x)
    if (!('groupGroup_B' %in% names(cf)) || !('deptOperations' %in% names(cf))) return('The model needs both group and dept on the right of ~.')
    if (abs(cf[['groupGroup_B']] - 4.2987) > 0.01) return('The groupGroup_B coefficient should be about 4.30.')
    ''
  },
  w2a = function(env) {
    if (!exists('gpa_bal', envir = env, inherits = FALSE)) return('Assign gpa_bal first; the fixed lines do this once every blank is filled.')
    x <- get('gpa_bal', envir = env)
    if (!all(c('mean_gpa', 'var_gpa') %in% names(x))) return('The result needs the columns mean_gpa and var_gpa.')
    l <- x[x$method == 'Longhand', ]
    if (abs(l$mean_gpa - 3.158) > 0.001) return('The Longhand mean prior GPA should be 3.158.')
    if (abs(l$var_gpa - 0.11842) > 0.0005) return('The Longhand variance should be about 0.1184. Use var(), which divides by n - 1.')
    ''
  },
  w2b = function(env) {
    if (!exists('obs_stat', envir = env, inherits = FALSE)) return('Assign obs_stat first; the fixed lines do this once every blank is filled.')
    x <- get('obs_stat', envir = env)
    s <- x$stat
    if (length(s) != 1) return('obs_stat should hold one number.')
    if (abs(s + 5.4533) < 0.01) return('The sign is reversed: order = c("Longhand", "Laptop") subtracts Laptop from Longhand.')
    if (abs(s - 5.4533) > 0.01) return('The difference should be about 5.45 quiz points.')
    ''
  },
  w2c = function(env) {
    if (!exists('null_dist', envir = env, inherits = FALSE)) return('Assign null_dist first; the fixed lines do this once every blank is filled.')
    x <- get('null_dist', envir = env)
    if (nrow(x) != 1000) return('The null distribution should have 1000 statistics: generate(reps = 1000, type = "permute").')
    if (abs(mean(x$stat)) > 0.6 || sd(x$stat) < 1) return('The shuffled differences should center near 0 with spread above 1; shuffle method with type = "permute" and compute diff in means.')
    pv <- get('p_val', envir = env)$p_value
    if (pv > 0.02) return('The two-sided p-value should be below 0.02; use direction = "both".')
    ''
  },
  w3a = function(env) {
    if (!exists('cells', envir = env, inherits = FALSE)) return('Assign cells first; the fixed lines do this once every blank is filled.')
    x <- get('cells', envir = env)
    if (nrow(x) != 4) return('There should be 4 rows: group by both treated and post.')
    v <- x$mean_visits[x$treated == 1 & x$post == 1]
    if (length(v) != 1 || abs(v - 4.3545) > 0.001) return('North in the later period should have mean 4.3545.')
    ''
  },
  w3b = function(env) {
    if (!exists('m_did', envir = env, inherits = FALSE)) return('Assign m_did first; the fixed lines do this once every blank is filled.')
    x <- get('m_did', envir = env)
    cf <- coef(x)
    if (!('treated:post' %in% names(cf))) return('The model needs the interaction: treated * post.')
    if (abs(cf[['treated:post']] - 0.5775) > 0.001) return('The interaction coefficient should be 0.5775.')
    ''
  },
  w4 = function(env) {
    if (!exists('outreach_est', envir = env, inherits = FALSE)) return('Assign outreach_est first; the fixed lines do this once every blank is filled.')
    x <- get('outreach_est', envir = env)
    e <- as.vector(x)[1]
    if (abs(e - (-7.86)) < 0.02) return('This compares the two clinics in the later period only; Clinic A had fewer checkups to begin with.')
    if (abs(e - (-2.85)) < 0.02) return('This is Clinic A\'s own change; checkups fell at Clinic B over the same weeks too.')
    if (abs(e - 2.99) > 0.02) return('The estimate should account both for the difference between the clinics and for the change over time.')
    env2 <- new.env(parent = globalenv())
    env2$outreach_sim <- transform(outreach_sim, checkups = checkups + treated * post)
    eval(parse(text = .code), envir = env2)
    if (abs(as.vector(env2$outreach_est)[1] - 3.99) > 0.02) return('Compute outreach_est from outreach_sim instead of typing the number: on data where the effect is one checkup larger, the code should give 3.99.')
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
