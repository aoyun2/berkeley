# Check the final-review R exercises:  Rscript tests.R practice.R
# Each exercise block of the file runs in a fresh environment built from its
# setup, then its objects are compared with the reference answer's, on the data
# and on a second dataset with the same columns. A block that still has ___ is
# reported as not attempted.
suppressPackageStartupMessages({library(Matching); library(cobalt); library(infer); library(ggplot2); library(dplyr)})
options(width = 80)
pdf(NULL)
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "practice.R"
lines <- readLines(path, warn = FALSE)

# ---- grader (the same code the web page runs) ----
# Grader for the Stat 20 final-review R exercises.
# The browser page (WebR) and the offline tests.R both load this file, so a
# check means the same thing in both places. Students never see or call it.
#
# .grade(stu, sol, setup, fixtures, targets, tol, check) runs the student code
# and the reference solution in fresh environments built from `setup`, then
# compares every object named in `targets`. Each fixture is extra R code run
# after the setup that changes the data; the comparison is repeated on it, so
# typing the numbers in instead of computing them fails. `check` is extra R
# code evaluated with the student's objects in scope and the reference
# environment as `ref`; it returns a character vector of problems. .grade
# returns a character vector: empty means every check passed.

.new_env <- function(setup, fixture = "") {
  env <- new.env(parent = globalenv())
  for (code in setup) if (nzchar(code)) eval(parse(text = code), envir = env)
  if (length(fixture) && nzchar(fixture)) eval(parse(text = fixture), envir = env)
  env
}

.quiet_run <- function(code, env) {
  tryCatch({
    utils::capture.output(suppressWarnings(suppressMessages(
      eval(parse(text = code), envir = env))))
    NULL
  }, error = function(e) conditionMessage(e))
}

.show <- function(x) {
  if (is.data.frame(x)) return(paste0("a table with ", nrow(x), " rows"))
  if (is.factor(x)) x <- as.character(x)
  if (is.numeric(x)) x <- signif(as.vector(x), 4)
  if (length(x) > 6) return(paste0(paste(head(x, 6), collapse = ", "), ", ..."))
  if (is.character(x)) return(paste0('"', x, '"', collapse = ", "))
  paste(x, collapse = ", ")
}

.close <- function(a, b, tol) {
  if (length(a) != length(b)) return(FALSE)
  if (any(is.na(a) != is.na(b))) return(FALSE)
  ok <- !is.na(b)
  all(abs(a[ok] - b[ok]) <= tol + 1e-8 * abs(b[ok]))
}

.compare <- function(s, r, nm, tol) {
  if (inherits(r, c("lm", "glm"))) {
    if (!inherits(s, class(r)[1])) return(sprintf("`%s` should be a model fitted with %s().", nm, class(r)[1]))
    cs <- coef(s); cr <- coef(r)
    if (!setequal(names(cs), names(cr)))
      return(sprintf("`%s` should have the coefficients %s; yours has %s.", nm,
                     paste(names(cr), collapse = ", "), paste(names(cs), collapse = ", ")))
    if (!.close(cs[names(cr)], cr, max(tol, 1e-6)))
      return(sprintf("`%s` has the right terms but different coefficients: check the data and the formula.", nm))
    return(NULL)
  }
  if (is.data.frame(r)) {
    if (!is.data.frame(s)) return(sprintf("`%s` should be a table (a data frame).", nm))
    s <- as.data.frame(s); r <- as.data.frame(r)
    miss <- setdiff(names(r), names(s))
    if (length(miss)) return(sprintf("`%s` should have the column%s %s.", nm,
                                     if (length(miss) > 1) "s" else "", paste(miss, collapse = ", ")))
    if (nrow(s) != nrow(r)) return(sprintf("`%s` should have %d row%s; yours has %d.", nm, nrow(r),
                                           if (nrow(r) == 1) "" else "s", nrow(s)))
    for (col in names(r)) {
      a <- s[[col]]; b <- r[[col]]
      if (is.numeric(b) || is.logical(b)) {
        if (!(is.numeric(a) || is.logical(a)) || !.close(as.double(a), as.double(b), tol))
          return(sprintf("Column `%s` of `%s` should be %s; yours is %s.", col, nm, .show(b), .show(a)))
      } else if (!identical(as.character(a), as.character(b))) {
        return(sprintf("Column `%s` of `%s` should be %s (in this order); yours is %s.", col, nm, .show(b), .show(a)))
      }
    }
    return(NULL)
  }
  if (is.numeric(r) || is.logical(r)) {
    if (!(is.numeric(s) || is.logical(s))) return(sprintf("`%s` should be a number; yours is %s.", nm, class(s)[1]))
    if (!.close(as.double(as.vector(s)), as.double(as.vector(r)), tol))
      return(sprintf("`%s` should be %s; yours is %s.", nm, .show(r), .show(s)))
    return(NULL)
  }
  if (is.character(r) || is.factor(r)) {
    if (!identical(as.character(s), as.character(r)))
      return(sprintf("`%s` should be %s; yours is %s.", nm, .show(r), .show(s)))
    return(NULL)
  }
  NULL
}

# Plot helpers for `check` code.
.geoms <- function(p) unname(vapply(p$layers, function(l) class(l$geom)[1], ""))
.aes_of <- function(p, a) {
  maps <- c(list(p$mapping), lapply(p$layers, function(l) l$mapping))
  for (m in maps) if (!is.null(m[[a]])) return(rlang::as_label(m[[a]]))
  NA_character_
}

.grade <- function(stu, sol, setup, fixtures, targets, tol, check) {
  runs <- c("", fixtures[nzchar(fixtures)])
  for (i in seq_along(runs)) {
    where <- if (i == 1) "" else "On a second dataset with the same columns and different values: "
    se <- .new_env(setup, runs[i])
    re <- .new_env(setup, runs[i])
    err <- .quiet_run(stu, se)
    if (!is.null(err)) return(paste0(where, "your code stopped with an error: ", err))
    rerr <- .quiet_run(sol, re)
    if (!is.null(rerr)) return(paste0("The reference solution failed (please report this): ", rerr))
    msgs <- character(0)
    for (nm in targets[nzchar(targets)]) {
      if (!exists(nm, envir = se, inherits = FALSE)) {
        msgs <- c(msgs, sprintf("Create an object named `%s`.", nm))
        next
      }
      m <- .compare(get(nm, envir = se), get(nm, envir = re), nm, tol)
      if (!is.null(m)) msgs <- c(msgs, paste0(where, m))
    }
    if (!length(msgs) && nzchar(check)) {
      ce <- new.env(parent = se)
      assign("ref", re, envir = ce)
      out <- tryCatch(eval(parse(text = check), envir = ce),
                      error = function(e) paste0("Check could not inspect your objects: ", conditionMessage(e)))
      out <- as.character(out[nzchar(out)])
      if (length(out)) msgs <- c(msgs, paste0(where, out))
    }
    if (length(msgs)) return(msgs)
  }
  character(0)
}

# ---- data setups ----
SETUPS <- list(
  r"-[commuters]-" = c(r"-[library(dplyr)
library(ggplot2)]-", r"-[set.seed(2026)
commuters <- data.frame(
  badge_id = 5001:5120,
  mode = rep(c("Bus", "Bike"), times = c(70, 50)),
  commute_min = round(c(rnorm(70, mean = 31, sd = 6), rnorm(50, mean = 22, sd = 5))),
  late = c(rep(c("Yes", "No"), times = c(28, 42)), rep(c("Yes", "No"), times = c(8, 42)))
)]-"),
  r"-[orders]-" = c(r"-[library(dplyr)
library(ggplot2)]-", r"-[set.seed(7)
tier <- rep(c("Basic", "Silver", "Gold"), times = 20)
dist_km <- round(5 + 1.8 * rnorm(60), 1)
wait_min <- round(8 + 2.5 * dist_km - 1.2 * (tier == "Silver") - 3 * (tier == "Gold") + 3 * rnorm(60))
orders_df <- data.frame(
  order_id = 101:160,
  tier = tier,
  dist_km = dist_km,
  wait_min = wait_min,
  on_time = ifelse(wait_min <= 22, "Yes", "No"),
  rating = c(4, 5, NA, 3, 4, 5, 2, 4, NA, 5, 3, 4, 5, 4, 3, NA, 4, 5, 3, 4,
             rep(c(4, 5, 3, 4, 5), times = 8))
)
rm(tier, dist_km, wait_min)]-"),
  r"-[plain]-" = c(r"-[invisible(NULL)]-"),
  r"-[inference]-" = c(r"-[library(dplyr)
library(infer)]-", r"-[tasters <- data.frame(pref = rep(c("A", "B"), times = c(34, 16)))
set.seed(144)
waits <- data.frame(wait = round(10 + 14 * rnorm(40)^2, 1))
set.seed(31)
bootcamp <- data.frame(
  student = 1:40,
  group = rep(c("bootcamp", "control"), each = 20),
  score = round(c(rnorm(20, mean = 76, sd = 9), rnorm(20, mean = 70, sd = 9)))
)
rehab <- data.frame(
  patient = 1:12,
  before = c(52, 61, 47, 70, 58, 64, 49, 55, 67, 60, 53, 62),
  after  = c(57, 66, 49, 75, 59, 71, 55, 54, 74, 63, 60, 65)
)]-"),
  r"-[apartments]-" = c(r"-[library(dplyr)]-", r"-[set.seed(110)
district <- rep(c("Downtown", "Eastside", "Northside", "Westside"), times = 25)
sqft <- round(850 + 220 * rnorm(100))
transit_min <- round(18 + 7 * rnorm(100))
rent <- round(400 + 2.1 * sqft - 18 * transit_min + 300 * (district == "Downtown") -
              150 * (district == "Eastside") + 180 * rnorm(100))
apartments <- data.frame(apt_id = 1:100, district = district, sqft = sqft,
                         transit_min = transit_min, rent = rent)
rm(district, sqft, transit_min, rent)
set.seed(10)
shuffled <- slice_sample(apartments, replace = FALSE, n = nrow(apartments))
apt_train <- slice(shuffled, seq(from = 1, to = 80))
apt_test <- slice(shuffled, -seq(from = 1, to = 80))
rm(shuffled)]-"),
  r"-[churn]-" = c(r"-[library(dplyr)]-", r"-[set.seed(12)
months_active <- round(2 + 22 * (rnorm(300)^2 / 3))
support_tickets <- rbinom(300, size = 8, prob = 0.3)
p_churn <- 1 / (1 + exp(-(-1.0 - 0.15 * months_active + 0.6 * support_tickets)))
churned <- rbinom(300, size = 1, prob = p_churn)
churn <- data.frame(customer = 1:300, months_active = months_active,
                    support_tickets = support_tickets, churned = churned)
rm(months_active, support_tickets, p_churn, churned)
churn_train <- slice(churn, 1:200)
churn_test <- slice(churn, 201:300)]-"),
  r"-[causation]-" = c(r"-[library(dplyr)
library(infer)
library(Matching)
library(cobalt)]-", r"-[set.seed(31)
bootcamp <- data.frame(
  student = 1:40,
  group = rep(c("bootcamp", "control"), each = 20),
  score = round(c(rnorm(20, mean = 76, sd = 9), rnorm(20, mean = 70, sd = 9)))
)
clinic <- data.frame(
  severity = rep(c("Mild", "Mild", "Severe", "Severe"), times = c(20, 80, 80, 20)),
  treated = rep(c("Yes", "No", "Yes", "No"), times = c(20, 80, 80, 20)),
  success = c(rep(c(1, 0), times = c(18, 2)), rep(c(1, 0), times = c(68, 12)),
              rep(c(1, 0), times = c(48, 32)), rep(c(1, 0), times = c(10, 10)))
)
set.seed(14)
joined <- rep(c(1, 0), times = c(30, 60))
age <- round(c(rnorm(30, mean = 47, sd = 7), rnorm(60, mean = 43, sd = 9)))
fitness <- round(c(rnorm(30, mean = 44, sd = 8), rnorm(60, mean = 51, sd = 9)))
health <- round(20 + 0.8 * fitness - 0.2 * age + 4 * joined + 4 * rnorm(90), 1)
wellness <- data.frame(employee = 1:90, joined = joined, age = age,
                       fitness = fitness, health = health)
rm(joined, age, fitness, health)]-")
)

# ---- reference answers and checks ----
EX <- list(
  r"-[build-frame]-" = list(setup = r"-[plain]-", sol = r"-[commuters_small <- data.frame(
  badge_id = c(5001, 5002, 5003, 5004, 5005),
  mode = c("Bus", "Bike", "Bus", "Bus", "Bike"),
  late = c("Yes", "No", "No", "Yes", "No")
)
commuters_small]-",
    targets = c(r"-[commuters_small]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[late-rate]-" = list(setup = r"-[commuters]-", sol = r"-[late_rate <- commuters |>
  summarize(rate = mean(late == "Yes")) |>
  pull(rate)
n_bus <- commuters |>
  summarize(n_bus = sum(mode == "Bus")) |>
  pull(n_bus)
late_rate
n_bus]-",
    targets = c(r"-[late_rate]-", r"-[n_bus]-"), tol = 1e-06,
    fixtures = c(r"-[commuters$late[71:90] <- "Yes"
commuters$commute_min <- commuters$commute_min + c(5, -3)]-"), check = r"-[]-"),
  r"-[top-gold]-" = list(setup = r"-[orders]-", sol = r"-[top_gold <- orders_df |>
  filter(tier == "Gold") |>
  arrange(desc(wait_min)) |>
  slice(1:3) |>
  select(order_id, dist_km, wait_min)
top_gold]-",
    targets = c(r"-[top_gold]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[wait-by-tier]-" = list(setup = r"-[orders]-", sol = r"-[wait_by_tier <- orders_df |>
  group_by(tier) |>
  summarize(mean_wait = mean(wait_min), n = n())
wait_by_tier]-",
    targets = c(r"-[wait_by_tier]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[late-by-mode]-" = list(setup = r"-[commuters]-", sol = r"-[late_by_mode <- commuters |>
  group_by(mode) |>
  summarize(prop_late = mean(late == "Yes"))
bus_given_late <- commuters |>
  filter(late == "Yes") |>
  summarize(prop_bus = mean(mode == "Bus"))
late_by_mode
bus_given_late]-",
    targets = c(r"-[late_by_mode]-", r"-[bus_given_late]-"), tol = 1e-06,
    fixtures = c(r"-[commuters$late[71:90] <- "Yes"
commuters$commute_min <- commuters$commute_min + c(5, -3)]-"), check = r"-[]-"),
  r"-[long-orders]-" = list(setup = r"-[orders]-", sol = r"-[long_waits <- orders_df |>
  filter(dist_km >= 5) |>
  group_by(tier) |>
  summarize(avg_wait = mean(wait_min))
long_waits]-",
    targets = c(r"-[long_waits]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[fix-pipeline]-" = list(setup = r"-[commuters]-", sol = r"-[bus_avg <- commuters |>
  filter(mode == "Bus") |>
  summarize(avg = mean(commute_min)) |>
  pull(avg)
bus_avg]-",
    targets = c(r"-[bus_avg]-"), tol = 1e-06,
    fixtures = c(r"-[commuters$late[71:90] <- "Yes"
commuters$commute_min <- commuters$commute_min + c(5, -3)]-"), check = r"-[]-"),
  r"-[in-and-na]-" = list(setup = r"-[orders]-", sol = r"-[gs_rating <- orders_df |>
  filter(tier %in% c("Gold", "Silver")) |>
  summarize(avg = mean(rating, na.rm = TRUE))
gs_rating]-",
    targets = c(r"-[gs_rating]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$rating <- c(rep(c(1, 5), times = 29), NA, NA)]-"), check = r"-[]-"),
  r"-[nested]-" = list(setup = r"-[orders]-", sol = r"-[med_tbl <- arrange(
  summarize(group_by(orders_df, tier), med_wait = median(wait_min)),
  desc(med_wait)
)
sorted_orders <- arrange(orders_df, tier, desc(dist_km))
med_tbl
head(sorted_orders, 3)]-",
    targets = c(r"-[med_tbl]-", r"-[sorted_orders]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[ontime-share]-" = list(setup = r"-[orders]-", sol = r"-[ontime_tbl <- orders_df |>
  group_by(tier) |>
  summarize(prop_on_time = mean(on_time == "Yes"),
            prop_fast = mean(wait_min < 15)) |>
  arrange(desc(prop_on_time))
ontime_tbl]-",
    targets = c(r"-[ontime_tbl]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[histogram]-" = list(setup = r"-[commuters]-", sol = r"-[p <- ggplot(commuters, aes(x = commute_min, fill = mode)) +
  geom_histogram(binwidth = 5)
p]-",
    targets = character(0), tol = 1e-06,
    fixtures = character(0), check = r"-[c(if (!identical(.geoms(p), "GeomBar") || !inherits(p$layers[[1]]$stat, "StatBin")) "Use one layer, geom_histogram().",
  if (length(p$layers) && !identical(p$layers[[1]]$stat_params$binwidth, 5)) "Set binwidth = 5 in geom_histogram().",
  if (!identical(.aes_of(p, "x"), "commute_min")) "Map commute_min to x.",
  if (!identical(.aes_of(p, "fill"), "mode")) "Map mode to fill.")]-"),
  r"-[box-by-tier]-" = list(setup = r"-[orders]-", sol = r"-[p <- ggplot(orders_df, aes(x = tier, y = wait_min)) +
  geom_boxplot()
p]-",
    targets = character(0), tol = 1e-06,
    fixtures = character(0), check = r"-[c(if (!identical(.geoms(p), "GeomBoxplot")) "Use one layer, geom_boxplot().",
  if (!identical(.aes_of(p, "x"), "tier")) "Map tier to x.",
  if (!identical(.aes_of(p, "y"), "wait_min")) "Map wait_min to y.")]-"),
  r"-[fill-bars]-" = list(setup = r"-[orders]-", sol = r"-[p <- ggplot(orders_df, aes(x = tier, fill = on_time)) +
  geom_bar(position = "fill")
p]-",
    targets = character(0), tol = 1e-06,
    fixtures = character(0), check = r"-[c(if (!identical(.geoms(p), "GeomBar")) "Use one layer, geom_bar().",
  if (identical(.geoms(p), "GeomBar") && !inherits(p$layers[[1]]$position, "PositionFill")) "Give geom_bar() the argument position = \"fill\" so each bar has height 1.",
  if (!identical(.aes_of(p, "x"), "tier")) "Map tier to x.",
  if (!identical(.aes_of(p, "fill"), "on_time")) "Map on_time to fill.")]-"),
  r"-[fix-labels]-" = list(setup = r"-[orders]-", sol = r"-[p <- ggplot(orders_df, aes(x = dist_km, y = wait_min)) +
  geom_point(color = "darkblue") +
  labs(x = "Distance (km)", y = "Wait (min)")
p]-",
    targets = character(0), tol = 1e-06,
    fixtures = character(0), check = r"-[lab <- function(a) { v <- p$labels[[a]]; if (is.null(v)) "" else as.character(v) }
col <- if (length(p$layers)) p$layers[[1]]$aes_params$colour else NULL
c(if (!identical(.geoms(p), "GeomPoint")) "Use one layer, geom_point().",
  if (!is.na(.aes_of(p, "colour"))) "Take color out of aes(): inside aes() it maps a constant to a legend.",
  if (is.null(col) || !identical(col, "darkblue")) "Give geom_point() the fixed color \"darkblue\".",
  if (!grepl("dist", lab("x"), ignore.case = TRUE)) "The x title should describe distance (km).",
  if (!grepl("wait", lab("y"), ignore.case = TRUE)) "The y title should describe the wait (min).")]-"),
  r"-[binom-four]-" = list(setup = r"-[plain]-", sol = r"-[p_exact <- dbinom(3, size = 10, prob = 0.4)
p_at_most <- pbinom(3, size = 10, prob = 0.4)
p_at_least <- 1 - pbinom(3, size = 10, prob = 0.4)
p_between <- sum(dbinom(2:5, size = 10, prob = 0.4))
c(p_exact, p_at_most, p_at_least, p_between)]-",
    targets = c(r"-[p_exact]-", r"-[p_at_most]-", r"-[p_at_least]-", r"-[p_between]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[sensor-crate]-" = list(setup = r"-[plain]-", sol = r"-[p_five <- dhyper(5, m = 15, n = 10, k = 8)
p_six_up <- sum(dhyper(6:8, m = 15, n = 10, k = 8))
c(p_five, p_six_up)]-",
    targets = c(r"-[p_five]-", r"-[p_six_up]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[first-defect]-" = list(setup = r"-[plain]-", sol = r"-[p_fourth <- (1 - 0.2)^3 * 0.2
mean_tests <- 1 / 0.2
c(p_fourth, mean_tests)]-",
    targets = c(r"-[p_fourth]-", r"-[mean_tests]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[dice-product]-" = list(setup = r"-[plain]-", sol = r"-[set.seed(20)
products <- replicate(10000, sample(1:4, size = 1) * sample(1:4, size = 1))
p_four <- mean(products == 4)
p_four]-",
    targets = c(r"-[p_four]-"), tol = 0.015,
    fixtures = character(0), check = r"-[if (length(products) != 10000 || !all(products %in% c(1, 2, 3, 4, 6, 8, 9, 12, 16))) "Every product should be one of 1, 2, 3, 4, 6, 8, 9, 12, 16: multiply two separate rolls of 1:4." else character(0)]-"),
  r"-[three-dice]-" = list(setup = r"-[plain]-", sol = r"-[set.seed(3)
sums <- replicate(10000, sum(sample(1:6, size = 3, replace = TRUE)))
p_ten <- mean(sums == 10)
p_ten]-",
    targets = c(r"-[p_ten]-"), tol = 0.015,
    fixtures = character(0), check = r"-[if (length(sums) != 10000 || !all(sums %in% 3:18)) "Every sum should be between 3 and 18." else if (mean(sums == 3) > 0.02) "A sum of 3 needs three 1s (probability 1/216); roll three dice and add them." else character(0)]-"),
  r"-[coffee-box]-" = list(setup = r"-[plain]-", sol = r"-[set.seed(8)
box <- c("A", "A", "A", "A", "B")
counts <- replicate(2000, sum(sample(box, size = 50, replace = TRUE) == "A"))
p_low <- mean(counts <= 34)
p_low]-",
    targets = c(r"-[p_low]-"), tol = 0.015,
    fixtures = character(0), check = r"-[c(if (!is.character(box) || abs(mean(box == "A") - 0.8) > 1e-9) "The box should be 80% \"A\" tickets, for example c(\"A\", \"A\", \"A\", \"A\", \"B\").",
  if (length(counts) != 2000 || max(counts) > 50) "Each count should be the number of A's in one sample of 50.")]-"),
  r"-[pmf-ev]-" = list(setup = r"-[plain]-", sol = r"-[x <- c(-2, 1, 4, 5)
p <- c(0.10, 0.40, 0.30, 0.20)
ev <- sum(x * p)
var_x <- sum((x - ev)^2 * p)
c(ev, var_x)]-",
    targets = c(r"-[p]-", r"-[ev]-", r"-[var_x]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[attendance]-" = list(setup = r"-[plain]-", sol = r"-[ev_T <- 72 * 5/6 + 4
sd_T <- sqrt(72 * 5/6 * 1/6)
set.seed(72)
totals <- rbinom(10000, size = 72, prob = 5/6) + 4
c(ev_T, sd_T, mean(totals), sd(totals))]-",
    targets = c(r"-[ev_T]-", r"-[sd_T]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[if (length(totals) != 10000 || abs(mean(totals) - 64) > 0.2 || abs(sd(totals) - sqrt(10)) > 0.2) "totals should hold 10000 simulated values of T: the binomial count plus 4." else character(0)]-"),
  r"-[obs-prop]-" = list(setup = r"-[inference]-", sol = r"-[obs_prop <- tasters |>
  specify(response = pref, success = "A") |>
  calculate(stat = "prop")
obs_prop]-",
    targets = c(r"-[obs_prop]-"), tol = 1e-06,
    fixtures = c(r"-[tasters$pref[1:5] <- "B"]-"), check = r"-[]-"),
  r"-[normal-approx]-" = list(setup = r"-[plain]-", sol = r"-[se <- 12 / sqrt(144)
p_over_26 <- 1 - pnorm(26, mean = 24, sd = se)
n_third <- 144 * 3^2
c(se, p_over_26, n_third)]-",
    targets = c(r"-[se]-", r"-[p_over_26]-", r"-[n_third]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[coffee-test]-" = list(setup = r"-[inference]-", sol = r"-[obs_p <- tasters |>
  summarize(p = mean(pref == "A")) |>
  pull(p)
set.seed(50)
null_dist <- tasters |>
  specify(response = pref, success = "A") |>
  hypothesize(null = "point", p = 0.8) |>
  generate(reps = 1000, type = "draw") |>
  calculate(stat = "prop")
p_two <- null_dist |>
  summarize(p_value = 2 * mean(stat <= obs_p))
p_two]-",
    targets = c(r"-[p_two]-"), tol = 0.03,
    fixtures = c(r"-[tasters$pref <- rep(c("A", "B"), times = c(46, 4))]-"), check = r"-[if (abs(mean(null_dist$stat) - 0.8) > 0.02) "The null distribution should be centered at 0.8: draw from the null with hypothesize(null = \"point\", p = 0.8) and type = \"draw\"." else character(0)]-"),
  r"-[perm-test]-" = list(setup = r"-[inference]-", sol = r"-[obs_diff <- bootcamp |>
  specify(response = score, explanatory = group) |>
  calculate(stat = "diff in means", order = c("bootcamp", "control"))
set.seed(1996)
null_diffs <- bootcamp |>
  specify(response = score, explanatory = group) |>
  hypothesize(null = "independence") |>
  generate(reps = 1000, type = "permute") |>
  calculate(stat = "diff in means", order = c("bootcamp", "control"))
p_val <- get_p_value(null_diffs, obs_stat = obs_diff, direction = "greater")
obs_diff
p_val]-",
    targets = c(r"-[obs_diff]-", r"-[p_val]-"), tol = 0.01,
    fixtures = character(0), check = r"-[]-"),
  r"-[boot-ci]-" = list(setup = r"-[inference]-", sol = r"-[set.seed(6)
ci <- waits |>
  specify(response = wait) |>
  generate(reps = 1000, type = "bootstrap") |>
  calculate(stat = "mean") |>
  get_ci(level = 0.95, type = "percentile")
ci]-",
    targets = c(r"-[ci]-"), tol = 0.6,
    fixtures = character(0), check = r"-[]-"),
  r"-[paired-gain]-" = list(setup = r"-[inference]-", sol = r"-[set.seed(5)
gain_ci <- rehab |>
  mutate(gain = after - before) |>
  specify(response = gain) |>
  generate(reps = 1000, type = "bootstrap") |>
  calculate(stat = "mean") |>
  get_ci(level = 0.95, type = "percentile")
excludes_zero <- gain_ci |>
  summarize(out = lower_ci > 0 | upper_ci < 0) |>
  pull(out)
gain_ci
excludes_zero]-",
    targets = c(r"-[gain_ci]-", r"-[excludes_zero]-"), tol = 0.4,
    fixtures = c(r"-[rehab$after <- rehab$before + rep(c(-4, 4), times = 6)]-"), check = r"-[]-"),
  r"-[fit-coef]-" = list(setup = r"-[orders]-", sol = r"-[m_wait <- lm(wait_min ~ dist_km + tier, data = orders_df)
n_coef <- length(coef(m_wait))
coef(m_wait)
n_coef]-",
    targets = c(r"-[m_wait]-", r"-[n_coef]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[split]-" = list(setup = r"-[apartments]-", sol = r"-[set.seed(10)
shuffled <- slice_sample(apartments, replace = FALSE, n = nrow(apartments))
train_rows <- seq(from = 1, to = 80)
train <- slice(shuffled, train_rows)
test <- slice(shuffled, -train_rows)
c(nrow(train), nrow(test))]-",
    targets = c(r"-[train]-", r"-[test]-"), tol = 1e-06,
    fixtures = character(0), check = r"-[]-"),
  r"-[gold-silver]-" = list(setup = r"-[orders]-", sol = r"-[m_wait <- lm(wait_min ~ dist_km + tier, data = orders_df)
new_orders <- data.frame(dist_km = c(4, 4), tier = c("Gold", "Silver"))
preds <- predict(m_wait, newdata = new_orders)
gap <- preds[1] - preds[2]
preds
gap]-",
    targets = c(r"-[gap]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[cor-slope]-" = list(setup = r"-[orders]-", sol = r"-[stats_tbl <- orders_df |>
  summarize(r = cor(dist_km, wait_min),
            slope = r * sd(wait_min) / sd(dist_km))
r <- stats_tbl |> pull(r)
slope <- stats_tbl |> pull(slope)
c(r, slope)]-",
    targets = c(r"-[r]-", r"-[slope]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[test-score]-" = list(setup = r"-[apartments]-", sol = r"-[m_rent <- lm(rent ~ sqft + transit_min + district, data = apt_train)
Y_bar <- apt_train |> summarize(m = mean(rent)) |> pull(m)
scores <- apt_test |>
  mutate(Y_hat = predict(m_rent, newdata = apt_test)) |>
  summarize(MSE = mean((rent - Y_hat)^2),
            RMSE = sqrt(MSE),
            R2 = 1 - MSE / mean((rent - Y_bar)^2))
scores]-",
    targets = c(r"-[scores]-"), tol = 1e-06,
    fixtures = c(r"-[apt_train$rent <- apt_train$rent + rep(c(120, -80, 40, -60), times = 20)
apt_test$rent <- apt_test$rent + rep(c(-50, 90), times = 10)]-"), check = r"-[]-"),
  r"-[interaction]-" = list(setup = r"-[orders]-", sol = r"-[m_int <- lm(wait_min ~ dist_km * tier, data = orders_df)
b <- coef(m_int)
n_int <- length(b)
slope_basic <- b["dist_km"]
slope_gold <- b["dist_km"] + b["dist_km:tierGold"]
c(n_int, slope_basic, slope_gold)]-",
    targets = c(r"-[m_int]-", r"-[n_int]-", r"-[slope_basic]-", r"-[slope_gold]-"), tol = 1e-06,
    fixtures = c(r"-[orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)
orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")
orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)]-"), check = r"-[]-"),
  r"-[overfit]-" = list(setup = r"-[apartments]-", sol = r"-[small_train <- slice(apt_train, 1:15)
m1 <- lm(rent ~ sqft, data = small_train)
m6 <- lm(rent ~ poly(sqft, 6), data = small_train)
train_mse <- small_train |>
  mutate(Y_hat_1 = predict(m1), Y_hat_6 = predict(m6)) |>
  summarize(train_1 = mean((rent - Y_hat_1)^2), train_6 = mean((rent - Y_hat_6)^2))
test_mse <- apt_test |>
  mutate(Y_hat_1 = predict(m1, newdata = apt_test),
         Y_hat_6 = predict(m6, newdata = apt_test)) |>
  summarize(test_1 = mean((rent - Y_hat_1)^2), test_6 = mean((rent - Y_hat_6)^2))
mse_tbl <- data.frame(train_mse, test_mse)
mse_tbl]-",
    targets = c(r"-[mse_tbl]-"), tol = 1,
    fixtures = character(0), check = r"-[]-"),
  r"-[churn-prob]-" = list(setup = r"-[churn]-", sol = r"-[m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")
new_customer <- data.frame(months_active = 10, support_tickets = 5)
p_new <- predict(m_churn, newdata = new_customer, type = "response")
b <- coef(m_churn)
p_formula <- 1 / (1 + exp(-(b["(Intercept)"] + b["months_active"] * 10 + b["support_tickets"] * 5)))
c(p_new, p_formula)]-",
    targets = c(r"-[m_churn]-", r"-[p_new]-", r"-[p_formula]-"), tol = 1e-06,
    fixtures = c(r"-[churn_train$churned[c(3, 8, 15, 22, 40, 51)] <- 1 - churn_train$churned[c(3, 8, 15, 22, 40, 51)]
churn_test$churned[1:12] <- 1 - churn_test$churned[1:12]]-"), check = r"-[]-"),
  r"-[confusion]-" = list(setup = r"-[churn]-", sol = r"-[m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")
rates <- churn_test |>
  mutate(p_hat = predict(m_churn, newdata = churn_test, type = "response"),
         decision = ifelse(p_hat > 0.5, 1, 0)) |>
  summarize(TP = sum(churned == 1 & decision == 1),
            FP = sum(churned == 0 & decision == 1),
            TN = sum(churned == 0 & decision == 0),
            FN = sum(churned == 1 & decision == 0)) |>
  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),
         Precision = TP / (TP + FP),
         Recall = TP / (TP + FN))
rates]-",
    targets = c(r"-[rates]-"), tol = 1e-06,
    fixtures = c(r"-[churn_train$churned[c(3, 8, 15, 22, 40, 51)] <- 1 - churn_train$churned[c(3, 8, 15, 22, 40, 51)]
churn_test$churned[1:12] <- 1 - churn_test$churned[1:12]]-"), check = r"-[]-"),
  r"-[threshold]-" = list(setup = r"-[churn]-", sol = r"-[m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")
rates_50 <- churn_test |>
  mutate(p_hat = predict(m_churn, newdata = churn_test, type = "response"),
         decision = ifelse(p_hat > 0.5, 1, 0)) |>
  summarize(TP = sum(churned == 1 & decision == 1),
            FP = sum(churned == 0 & decision == 1),
            TN = sum(churned == 0 & decision == 0),
            FN = sum(churned == 1 & decision == 0)) |>
  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),
         Precision = TP / (TP + FP),
         Recall = TP / (TP + FN))
rates_70 <- churn_test |>
  mutate(p_hat = predict(m_churn, newdata = churn_test, type = "response"),
         decision = ifelse(p_hat > 0.7, 1, 0)) |>
  summarize(TP = sum(churned == 1 & decision == 1),
            FP = sum(churned == 0 & decision == 1),
            TN = sum(churned == 0 & decision == 0),
            FN = sum(churned == 1 & decision == 0)) |>
  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),
         Precision = TP / (TP + FP),
         Recall = TP / (TP + FN))
precision_up <- (rates_70 |> pull(Precision)) > (rates_50 |> pull(Precision))
recall_up <- (rates_70 |> pull(Recall)) > (rates_50 |> pull(Recall))
rates_70
c(precision_up, recall_up)]-",
    targets = c(r"-[rates_70]-", r"-[precision_up]-", r"-[recall_up]-"), tol = 1e-06,
    fixtures = c(r"-[churn_train$churned[c(3, 8, 15, 22, 40, 51)] <- 1 - churn_train$churned[c(3, 8, 15, 22, 40, 51)]
churn_test$churned[1:12] <- 1 - churn_test$churned[1:12]]-"), check = r"-[]-"),
  r"-[experiment]-" = list(setup = r"-[causation]-", sol = r"-[group_means <- bootcamp |>
  group_by(group) |>
  summarize(mean_score = mean(score))
ate_hat <- bootcamp |>
  specify(response = score, explanatory = group) |>
  calculate(stat = "diff in means", order = c("bootcamp", "control"))
group_means
ate_hat]-",
    targets = c(r"-[group_means]-", r"-[ate_hat]-"), tol = 1e-06,
    fixtures = c(r"-[bootcamp$score[1:20] <- bootcamp$score[1:20] - 5]-"), check = r"-[]-"),
  r"-[simpson]-" = list(setup = r"-[causation]-", sol = r"-[pooled <- clinic |>
  group_by(treated) |>
  summarize(rate = mean(success))
by_severity <- clinic |>
  group_by(severity, treated) |>
  summarize(rate = mean(success), n = n())
pooled
by_severity]-",
    targets = c(r"-[pooled]-", r"-[by_severity]-"), tol = 1e-06,
    fixtures = c(r"-[clinic$success[c(19, 20, 121:124)] <- 1]-"), check = r"-[]-"),
  r"-[smd]-" = list(setup = r"-[causation]-", sol = r"-[bal <- bal.tab(joined ~ age + fitness, data = wellness,
               s.d.denom = "pooled", binary = "std")
bal]-",
    targets = character(0), tol = 1e-06,
    fixtures = character(0), check = r"-[if (!inherits(bal, "bal.tab")) "bal should be the result of bal.tab()." else {
  s <- bal$Balance; r <- ref$bal$Balance
  if (!identical(sort(rownames(s)), sort(rownames(r)))) "Check balance on age and fitness: the formula is joined ~ age + fitness." else
  if (!.close(s[rownames(r), "Diff.Un"], r$Diff.Un, 1e-6)) "The SMDs differ from the pooled-SD values: use s.d.denom = \"pooled\"." else character(0)
}]-"),
  r"-[match]-" = list(setup = r"-[causation]-", sol = r"-[X <- model.matrix(~ age + fitness, data = wellness)[, -1]
out <- with(wellness,
  Match(Y = health,
        Tr = joined,
        X = X,
        estimand = "ATT",
        M = 1,
        replace = TRUE,
        Weight = 1))
att_hat <- out[["est"]]
att_hat]-",
    targets = c(r"-[att_hat]-"), tol = 1e-06,
    fixtures = c(r"-[wellness$health <- wellness$health + 2 * wellness$joined]-"), check = r"-[]-")
)

marks <- grep("^# (====|----) ", lines)
counts <- c(pass = 0, fail = 0, todo = 0)
for (i in seq_along(marks)) {
  hdr <- lines[marks[i]]
  if (!startsWith(hdr, "# ==== ")) next
  key <- sub("^# ==== (.*) ====$", "\\1", hdr)
  stop_ <- if (i < length(marks)) marks[i + 1] - 1 else length(lines)
  body <- lines[seq(marks[i] + 1, stop_)]
  code <- paste(body[!grepl("^#", body)], collapse = "\n")
  ex <- EX[[key]]
  if (is.null(ex)) next
  if (grepl("___", code, fixed = TRUE)) {
    counts["todo"] <- counts["todo"] + 1
    cat(sprintf("TODO  %s\n", key))
    next
  }
  msgs <- .grade(code, ex$sol, SETUPS[[ex$setup]], ex$fixtures, ex$targets, ex$tol, ex$check)
  if (length(msgs)) {
    counts["fail"] <- counts["fail"] + 1
    cat(sprintf("FAIL  %s\n%s\n", key, paste0("      ", msgs, collapse = "\n")))
  } else {
    counts["pass"] <- counts["pass"] + 1
    cat(sprintf("PASS  %s\n", key))
  }
}
cat(sprintf("%d passed, %d not yet, %d not attempted\n", counts["pass"], counts["fail"], counts["todo"]))
