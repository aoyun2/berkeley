# STAT 20 final review: R exercises.
# Run each setup block before the exercises under it. Fill every ___ and
# check your answers with:  Rscript tests.R ../solutions/solutions.R
# The datasets are simulated by the setup code.


##############################################################################
# Vectors and data frames
##############################################################################

# ==== build-frame ====
# Build a small commuter table (Easy). Create a data frame commuters_small
# with these five rows, in this order, and the columns badge_id (numbers),
# mode and late (text):
#
# badge_id | mode | late |
#
# 5001 | Bus | Yes |
# 5002 | Bike | No |
# 5003 | Bus | No |
# 5004 | Bus | Yes |
# 5005 | Bike | No |
commuters_small <- data.frame(
  badge_id = c(5001, 5002, 5003, 5004, 5005),
  mode = c("Bus", "Bike", "Bus", "Bus", "Bike"),
  late = c("Yes", "No", "No", "Yes", "No")
)
commuters_small

# ---- setup commuters ----
library(dplyr)
library(ggplot2)
set.seed(2026)
commuters <- data.frame(
  badge_id = 5001:5120,
  mode = rep(c("Bus", "Bike"), times = c(70, 50)),
  commute_min = round(c(rnorm(70, mean = 31, sd = 6), rnorm(50, mean = 22, sd = 5))),
  late = c(rep(c("Yes", "No"), times = c(28, 42)), rep(c("Yes", "No"), times = c(8, 42)))
)

# ==== late-rate ====
# Proportion of late commuters (Easy). Set late_rate to the proportion of all
# commuters in commuters who were late, and n_bus to the number of bus riders.
# Compute both from the data using dplyr (a hidden second dataset checks
# this).
late_rate <- commuters |>
  summarize(rate = mean(late == "Yes")) |>
  pull(rate)
n_bus <- commuters |>
  summarize(n_bus = sum(mode == "Bus")) |>
  pull(n_bus)
late_rate
n_bus

##############################################################################
# Data pipelines with dplyr
##############################################################################

# ---- setup orders ----
library(dplyr)
library(ggplot2)
set.seed(7)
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
rm(tier, dist_km, wait_min)

# ==== top-gold ====
# The three longest Gold waits (Easy). Fill the four blanks so that top_gold
# holds the three Gold orders with the longest waits, longest first, with only
# the columns order_id, dist_km and wait_min.
top_gold <- orders_df |>
  filter(tier == "Gold") |>
  arrange(desc(wait_min)) |>
  slice(1:3) |>
  select(order_id, dist_km, wait_min)
top_gold

# ==== wait-by-tier ====
# Mean wait in each tier (Easy). Make wait_by_tier: one row per tier with the
# columns tier, mean_wait (the mean of wait_min) and n (the number of orders).
wait_by_tier <- orders_df |>
  group_by(tier) |>
  summarize(mean_wait = mean(wait_min), n = n())
wait_by_tier

# ==== late-by-mode ====
# Conditional proportions (Normal). Make late_by_mode: one row per mode with
# the column prop_late giving P(late|mode). Then make bus_given_late: a one-
# row table with the column prop_bus giving P(Bus|late).
late_by_mode <- commuters |>
  group_by(mode) |>
  summarize(prop_late = mean(late == "Yes"))
bus_given_late <- commuters |>
  filter(late == "Yes") |>
  summarize(prop_bus = mean(mode == "Bus"))
late_by_mode
bus_given_late

# ==== long-orders ====
# Mean wait of long deliveries per tier (Normal). An order is long when
# dist_km is at least 5. Make long_waits: for each tier, the mean wait of its
# long orders only, in a column avg_wait.
long_waits <- orders_df |>
  filter(dist_km >= 5) |>
  group_by(tier) |>
  summarize(avg_wait = mean(wait_min))
long_waits

# ==== fix-pipeline ====
# Fix a broken pipeline (Normal). This pipeline is meant to return the mean
# commute of bus riders as a single number, but it has four mistakes
# (including a misplaced, redundant group_by()):
#
# commuters |>
#   select(mode == Bus) |>
#   summarize(avg = mean("commute_min")) |>
#   group_by(mode) |>
#   pull(avg)
# Replace the middle steps cleanly in two blanks so that bus_avg is that mean.
bus_avg <- commuters |>
  filter(mode == "Bus") |>
  summarize(avg = mean(commute_min)) |>
  pull(avg)
bus_avg

# ==== in-and-na ====
# Two tiers at once, and missing ratings (Normal). Set gs_rating to a one-row
# table with the column avg: the mean rating of the Gold and Silver orders,
# skipping the missing ratings.
gs_rating <- orders_df |>
  filter(tier %in% c("Gold", "Silver")) |>
  summarize(avg = mean(rating, na.rm = TRUE))
gs_rating

# ==== nested ====
# The same pipeline without the pipe (Normal). Without using |>, make med_tbl:
# the median wait of each tier in a column med_wait, sorted from the largest
# median to the smallest. Then make sorted_orders: all of orders_df sorted by
# tier alphabetically and, within a tier, by dist_km from largest to smallest.
med_tbl <- arrange(
  summarize(group_by(orders_df, tier), med_wait = median(wait_min)),
  desc(med_wait)
)
sorted_orders <- arrange(orders_df, tier, desc(dist_km))
med_tbl
head(sorted_orders, 3)

# ==== ontime-share ====
# On-time share by tier, best first (Hard). Make ontime_tbl with one row per
# tier and the columns tier, prop_on_time (proportion with on_time == "Yes"),
# and prop_fast (proportion with a wait under 15 minutes), sorted by
# prop_on_time from largest to smallest.
ontime_tbl <- orders_df |>
  group_by(tier) |>
  summarize(prop_on_time = mean(on_time == "Yes"),
            prop_fast = mean(wait_min < 15)) |>
  arrange(desc(prop_on_time))
ontime_tbl

##############################################################################
# Plots with ggplot2
##############################################################################

# ==== histogram ====
# The distribution of commute times (Easy). Make p, a histogram of commute_min
# for all commuters with bins 5 minutes wide, with the two modes in different
# fill colors.
p <- ggplot(commuters, aes(x = commute_min, fill = mode)) +
  geom_histogram(binwidth = 5)
p

# ==== box-by-tier ====
# Wait times by tier (Easy). Make p, a plot of the distribution of wait_min in
# each tier, with the tiers on the x-axis.
p <- ggplot(orders_df, aes(x = tier, y = wait_min)) +
  geom_boxplot()
p

# ==== fill-bars ====
# On-time share within each tier (Normal). Make p, a bar chart with one bar
# per tier, where each bar is split into the proportions of on-time and late
# orders of that tier (every bar has height 1).
p <- ggplot(orders_df, aes(x = tier, fill = on_time)) +
  geom_bar(position = "fill")
p

# ==== fix-labels ====
# Fix the labels and the color (Normal). This scatter plot of wait against
# distance has its axis titles swapped and was meant to draw every point in
# dark blue:
#
# ggplot(orders_df, aes(x = dist_km, y = wait_min, color = "darkblue")) +
#   geom_point() +
#   labs(x = "Wait (min)", y = "Distance (km)")
# Fix both mistakes in p.
p <- ggplot(orders_df, aes(x = dist_km, y = wait_min)) +
  geom_point(color = "darkblue") +
  labs(x = "Distance (km)", y = "Wait (min)")
p

##############################################################################
# Probability with R
##############################################################################

# ==== binom-four ====
# Exactly, at most, at least, between (Easy). Each of 10 bus riders is late
# with probability 0.4, independently. Let X be the number who are late. Set
# p_exact =P(X=3), p_at_most =P(X<= 3), p_at_least =P(X>= 4), and p_between
# =P(2<= X<= 5).
p_exact <- dbinom(3, size = 10, prob = 0.4)
p_at_most <- pbinom(3, size = 10, prob = 0.4)
p_at_least <- 1 - pbinom(3, size = 10, prob = 0.4)
p_between <- sum(dbinom(2:5, size = 10, prob = 0.4))
c(p_exact, p_at_most, p_at_least, p_between)

# ==== sensor-crate ====
# Draws without replacement (Normal). A crate holds 25 sensors: 15 pass
# calibration and 10 fail. We draw 8 without replacement. Set p_five to the
# probability that exactly 5 of the 8 pass, and p_six_up to the probability
# that at least 6 pass.
p_five <- dhyper(5, m = 15, n = 10, k = 8)
p_six_up <- sum(dhyper(6:8, m = 15, n = 10, k = 8))
c(p_five, p_six_up)

# ==== first-defect ====
# The first defect on the fourth test (Normal). Sensors are tested one at a
# time; each is defective with probability 0.2, independently. Set p_fourth to
# the probability that the first defective sensor is the fourth one tested,
# and mean_tests to the expected number of tests up to and including the first
# defect.
p_fourth <- (1 - 0.2)^3 * 0.2
mean_tests <- 1 / 0.2
c(p_fourth, mean_tests)

# ==== dice-product ====
# The product of two four-sided dice (Normal). Simulate 10000 rolls of two
# fair four-sided dice (faces 1 to 4) and store the product of each pair in
# products. Then set p_four to the proportion of products equal to 4.
set.seed(20)
products <- replicate(10000, sample(1:4, size = 1) * sample(1:4, size = 1))
p_four <- mean(products == 4)
p_four

# ==== three-dice ====
# The sum of three dice (Normal). Someone simulates the sum of three fair six-
# sided dice with sample(3:18, size = 1). Write a correct simulation of 10000
# sums in sums, and set p_ten to the proportion equal to 10.
set.seed(3)
sums <- replicate(10000, sum(sample(1:6, size = 3, replace = TRUE)))
p_ten <- mean(sums == 10)
p_ten

# ==== coffee-box ====
# A box model for the coffee claim (Normal). A roaster claims that 80% of
# tasters prefer Blend A. Under that claim, simulate 2000 samples of 50
# tasters: build box so that drawing from it gives "A" with probability 0.8
# and "B" otherwise, draw 50 with replacement, and count the A's. Set p_low to
# the proportion of samples with 34 or fewer A's.
set.seed(8)
box <- c("A", "A", "A", "A", "B")
counts <- replicate(2000, sum(sample(box, size = 50, replace = TRUE) == "A"))
p_low <- mean(counts <= 34)
p_low

# ==== pmf-ev ====
# Expected value and variance from a CDF (Normal). A discrete random variable
# X has CDF F(x)=0 for x<-2, 0.10 on [-2,1), 0.50 on [1,4), 0.80 on [4,5), and
# 1 for x>= 5. Its possible values are the jump points. Set p to the
# probabilities of the values in x, then compute ev =E[X] and var_x =Var(X).
x <- c(-2, 1, 4, 5)
p <- c(0.10, 0.40, 0.30, 0.20)
ev <- sum(x * p)
var_x <- sum((x - ev)^2 * p)
c(ev, var_x)

# ==== attendance ====
# Shift and scale, checked by simulation (Hard). Each of 72 students attends a
# review session with probability 5/6, independently, and 4 teaching
# assistants always attend. Let T be the total attendance. Set ev_T and sd_T
# to the exact E[T] and SD(T), then simulate 10000 values of T in totals with
# rbinom() and check that mean(totals) and sd(totals) come out close.
ev_T <- 72 * 5/6 + 4
sd_T <- sqrt(72 * 5/6 * 1/6)
set.seed(72)
totals <- rbinom(10000, size = 72, prob = 5/6) + 4
c(ev_T, sd_T, mean(totals), sd(totals))

##############################################################################
# Bootstrap intervals and hypothesis tests
##############################################################################

# ---- setup inference ----
library(dplyr)
library(infer)
tasters <- data.frame(pref = rep(c("A", "B"), times = c(34, 16)))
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
)

# ==== obs-prop ====
# The observed proportion (Easy). In tasters, each of 50 rows is one taster
# and pref is "A" or "B". Make obs_prop, the sample proportion preferring A,
# with specify() and calculate().
obs_prop <- tasters |>
  specify(response = pref, success = "A") |>
  calculate(stat = "prop")
obs_prop

# ==== normal-approx ====
# The Normal approximation for a sample mean (Normal). Clinic waiting times
# have population mean 24 minutes and SD 12 minutes, skewed right. For a
# random sample of n=144 patients, set se to the standard error of the sample
# mean, p_over_26 to the Normal approximation of P(\bar X>26), and n_third to
# the sample size that makes a 95% interval one third as wide.
se <- 12 / sqrt(144)
p_over_26 <- 1 - pnorm(26, mean = 24, sd = se)
n_third <- 144 * 3^2
c(se, p_over_26, n_third)

# ==== coffee-test ====
# Testing the 80% claim (Normal). Test H_0: p = 0.8 against H_A: p!= 0.8 for
# tasters (pref == "A"). Compute the observed proportion obs_p, build
# null_dist from 1000 samples drawn under the null, and set p_two to a one-row
# table whose column p_value is the two-sided p-value.
obs_p <- tasters |>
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
p_two

# ==== perm-test ====
# A permutation test for the bootcamp (Normal). In bootcamp, 40 students were
# randomly assigned to a group ("bootcamp" or "control") and took a test
# (score). Compute obs_diff, the bootcamp mean minus the control mean, then
# the null distribution of that difference from 1000 shuffles, and p_val, the
# p-value for H_A: the bootcamp raises the mean score.
obs_diff <- bootcamp |>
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
p_val

# ==== boot-ci ====
# A percentile interval for a mean (Normal). waits holds 40 clinic waiting
# times (wait, in minutes), skewed right. Make ci, a 95% percentile bootstrap
# interval for the mean wait, from 1000 resamples.
set.seed(6)
ci <- waits |>
  specify(response = wait) |>
  generate(reps = 1000, type = "bootstrap") |>
  calculate(stat = "mean") |>
  get_ci(level = 0.95, type = "percentile")
ci

# ==== paired-gain ====
# Paired gains (Hard). In rehab, each of 12 patients has a score before and
# after a program. Make gain_ci, a 95% percentile bootstrap interval for the
# mean gain (after minus before) from 1000 resamples, and set excludes_zero to
# TRUE or FALSE by comparing gain_ci with 0.
set.seed(5)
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
excludes_zero

##############################################################################
# Linear regression and test error
##############################################################################

# ==== fit-coef ====
# Fit the model and read the baseline (Easy). Fit m_wait, a linear model of
# wait_min on dist_km and tier using orders_df, and set n_coef to its number
# of coefficients. Which tier is the baseline?
m_wait <- lm(wait_min ~ dist_km + tier, data = orders_df)
n_coef <- length(coef(m_wait))
coef(m_wait)
n_coef

# ---- setup apartments ----
library(dplyr)
set.seed(110)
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
rm(shuffled)

# ==== split ====
# Split into training and test rows (Easy). Shuffle apartments (100 rows) and
# split it into train, the first 80 shuffled rows, and test, the other 20, so
# no apartment is in both.
set.seed(10)
shuffled <- slice_sample(apartments, replace = FALSE, n = nrow(apartments))
train_rows <- seq(from = 1, to = 80)
train <- slice(shuffled, train_rows)
test <- slice(shuffled, -train_rows)
c(nrow(train), nrow(test))

# ==== gold-silver ====
# Gold minus Silver at the same distance (Normal). With m_wait, the model of
# wait_min on dist_km and tier (refitted in the first line), predict the wait
# of a Gold order and of a Silver order, both 4 km away, with predict(). Set
# gap to Gold minus Silver.
m_wait <- lm(wait_min ~ dist_km + tier, data = orders_df)
new_orders <- data.frame(dist_km = c(4, 4), tier = c("Gold", "Silver"))
preds <- predict(m_wait, newdata = new_orders)
gap <- preds[1] - preds[2]
preds
gap

# ==== cor-slope ====
# Correlation and the least-squares slope (Normal). Using dplyr on orders_df,
# set r to the correlation of dist_km and wait_min, and slope to the least-
# squares slope of wait_min on dist_km computed from r and the two standard
# deviations, b_1 = r s_y/s_x. It should equal the dist_km coefficient in
# lm(wait_min ~ dist_km, data = orders_df).
stats_tbl <- orders_df |>
  summarize(r = cor(dist_km, wait_min),
            slope = r * sd(wait_min) / sd(dist_km))
r <- stats_tbl |> pull(r)
slope <- stats_tbl |> pull(slope)
c(r, slope)

# ==== test-score ====
# Test MSE, RMSE and R² (Normal). Fit m_rent on apt_train, predicting rent
# from sqft, transit_min and district. Then make scores, a one-row table with
# the test MSE, RMSE and R2 computed on apt_test.
m_rent <- lm(rent ~ sqft + transit_min + district, data = apt_train)
Y_bar <- apt_train |> summarize(m = mean(rent)) |> pull(m)
scores <- apt_test |>
  mutate(Y_hat = predict(m_rent, newdata = apt_test)) |>
  summarize(MSE = mean((rent - Y_hat)^2),
            RMSE = sqrt(MSE),
            R2 = 1 - MSE / mean((rent - Y_bar)^2))
scores

# ==== interaction ====
# An interaction adds slopes (Normal). Fit m_int so the slope of dist_km may
# differ by tier, set n_int to its number of coefficients, and compute
# slope_basic and slope_gold, the fitted distance slopes for Basic and Gold
# orders.
m_int <- lm(wait_min ~ dist_km * tier, data = orders_df)
b <- coef(m_int)
n_int <- length(b)
slope_basic <- b["dist_km"]
slope_gold <- b["dist_km"] + b["dist_km:tierGold"]
c(n_int, slope_basic, slope_gold)

# ==== overfit ====
# Overfitting with a high-degree polynomial (Hard). Use only the first 15
# training rows, small_train. Fit m1, rent on sqft, and m6, rent on a degree-6
# polynomial in sqft. Make mse_tbl, a one-row table with the columns train_1,
# train_6 (MSE on small_train) and test_1, test_6 (MSE on apt_test). Which
# model overfits?
small_train <- slice(apt_train, 1:15)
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
mse_tbl

##############################################################################
# Logistic regression and classification
##############################################################################

# ---- setup churn ----
library(dplyr)
set.seed(12)
months_active <- round(2 + 22 * (rnorm(300)^2 / 3))
support_tickets <- rbinom(300, size = 8, prob = 0.3)
p_churn <- 1 / (1 + exp(-(-1.0 - 0.15 * months_active + 0.6 * support_tickets)))
churned <- rbinom(300, size = 1, prob = p_churn)
churn <- data.frame(customer = 1:300, months_active = months_active,
                    support_tickets = support_tickets, churned = churned)
rm(months_active, support_tickets, p_churn, churned)
churn_train <- slice(churn, 1:200)
churn_test <- slice(churn, 201:300)

# ==== churn-prob ====
# One customer's churn probability (Easy). Fit m_churn on churn_train,
# predicting churned from months_active and support_tickets. Set p_new to the
# predicted churn probability of a customer with 10 active months and 5
# tickets using predict(), and p_formula to the same number from the
# coefficients and the formula above.
m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")
new_customer <- data.frame(months_active = 10, support_tickets = 5)
p_new <- predict(m_churn, newdata = new_customer, type = "response")
b <- coef(m_churn)
p_formula <- 1 / (1 + exp(-(b["(Intercept)"] + b["months_active"] * 10 + b["support_tickets"] * 5)))
c(p_new, p_formula)

# ==== confusion ====
# Confusion counts and rates (Normal). With the model of the previous exercise
# (refitted in the first line), classify the test customers at threshold 0.5
# and make rates: one row with TP, FP, TN, FN, MCR, Precision and Recall,
# where a positive is a churn.
m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")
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
rates

# ==== threshold ====
# Raising the threshold (Hard). Repeat the previous exercise at threshold 0.7
# and store the row in rates_70 (keeping all seven columns TP, FP, TN, FN,
# MCR, Precision, Recall). Then set precision_up and recall_up to TRUE or
# FALSE comparing threshold 0.7 with rates_50.
m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")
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
c(precision_up, recall_up)

##############################################################################
# Experiments, confounding and matching
##############################################################################

# ---- setup causation ----
library(dplyr)
library(infer)
library(Matching)
library(cobalt)
set.seed(31)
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
rm(joined, age, fitness, health)

# ==== experiment ====
# Difference in means in an experiment (Easy). In bootcamp, students were
# randomly assigned to group "bootcamp" or "control". Make group_means, the
# mean score per group in a column mean_score, and ate_hat, the bootcamp mean
# minus the control mean, with calculate().
group_means <- bootcamp |>
  group_by(group) |>
  summarize(mean_score = mean(score))
ate_hat <- bootcamp |>
  specify(response = score, explanatory = group) |>
  calculate(stat = "diff in means", order = c("bootcamp", "control"))
group_means
ate_hat

# ==== simpson ====
# Simpson's paradox in a clinic (Normal). In clinic, each row is a patient
# with severity ("Mild" or "Severe"), treated ("Yes" or "No") and success (1
# or 0). Make pooled, the success rate by treated (column rate), and
# by_severity, the success rate by severity and treated (columns rate and n).
# Compare them.
pooled <- clinic |>
  group_by(treated) |>
  summarize(rate = mean(success))
by_severity <- clinic |>
  group_by(severity, treated) |>
  summarize(rate = mean(success), n = n())
pooled
by_severity

# ==== smd ====
# Balance before matching (Normal). Make bal with bal.tab() from cobalt: the
# balance of age and fitness between employees who joined and who did not,
# with the pooled standard deviation in the denominator. Which covariates are
# out of balance?
bal <- bal.tab(joined ~ age + fitness, data = wellness,
               s.d.denom = "pooled", binary = "std")
bal

# ==== match ====
# Nearest-neighbor matching (Hard). Match each employee who joined with the
# most similar non-joiner on age and fitness (one neighbor, with replacement,
# scaled Euclidean distance) using Match(), and set att_hat to the estimated
# average effect of joining on health for those who joined.
X <- model.matrix(~ age + fitness, data = wellness)[, -1]
out <- with(wellness,
  Match(Y = health,
        Tr = joined,
        X = X,
        estimand = "ATT",
        M = 1,
        replace = TRUE,
        Weight = 1))
att_hat <- out[["est"]]
att_hat
