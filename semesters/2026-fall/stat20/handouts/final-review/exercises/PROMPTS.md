# STAT 20 final review: questions

The same questions as `exercises.html`, without the answers. The R exercises are in `practice.R`.

## Vectors and data frames

**build-frame** (Easy, R). Build a small commuter table.

Create a data frame commuters_small with these five rows, in this order, and the columns badge_id (numbers), mode and late (text):

badge_id | mode | late |

5001 | Bus | Yes |
5002 | Bike | No |
5003 | Bus | No |
5004 | Bus | Yes |
5005 | Bike | No |

**late-rate** (Easy, R). Proportion of late commuters.

Set late_rate to the proportion of all 120 commuters in commuters who were late, and n_bus to the number of bus riders. Compute both from the data (a hidden second dataset checks this).

**claims** (Easy, question). Types of claims.

Classify each claim as a summary, a generalization, a causal claim or a prediction.

- "Of the 120 commuters we surveyed, 30% were late at least once."

- "About 30% of all commuters in the city are late at least once a week."

- "Switching from the bus to a bike makes a commuter less likely to be late."

- "Priya, who joined last month, has an estimated 72% chance of renewing her subscription."

**what-type** (Easy, question). Which type does R give?.

What does c(5001, "Bus", TRUE) contain, and of what type? Why is badge_id a categorical variable even though class(commuters$badge_id) is "integer"?

## Data pipelines with dplyr

**top-gold** (Easy, R). The three longest Gold waits.

Fill the four blanks so that top_gold holds the three Gold orders with the longest waits, longest first, with only the columns order_id, dist_km and wait_min.

**wait-by-tier** (Easy, R). Mean wait in each tier.

Make wait_by_tier: one row per tier with the columns tier, mean_wait (the mean of wait_min) and n (the number of orders).

**late-by-mode** (Normal, R). Conditional proportions.

A conditional proportion is a proportion inside a group. Make late_by_mode, one row per mode with the column prop_late, the proportion late among that mode's riders. Then set bus_given_late to a one-row table with the column prop_bus, the proportion of bus riders among the late commuters.

These are P(late|mode) and P(Bus|late): the condition decides which rows we keep or group by, and the event goes inside mean().

**long-orders** (Normal, R). Mean wait of long deliveries per tier.

An order is long when dist_km is at least 5. Make long_waits: for each tier, the mean wait of its long orders only, in a column avg_wait.

**fix-pipeline** (Normal, R). Fix a broken pipeline.

This pipeline is meant to give the mean commute of bus riders, but it has four mistakes:

commuters |>
  select(mode == Bus) |>
  summarize(avg = mean("commute_min")) |>
  group_by(mode) |>
  pull(avg)
Rewrite the three middle steps so that bus_avg is that mean, as a single number.

**in-and-na** (Normal, R). Two tiers at once, and missing ratings.

Set gs_rating to a one-row table with the column avg: the mean rating of the Gold and Silver orders, skipping the missing ratings.

**nested** (Normal, R). The same pipeline without the pipe.

Without using |>, make med_tbl: the median wait of each tier in a column med_wait, sorted from the largest median to the smallest. Then make sorted_orders: all of orders_df sorted by tier alphabetically and, within a tier, by dist_km from largest to smallest.

**order-matters** (Normal, question). Which pipelines work?.

Which of these give the mean wait of Gold orders, and why do the others fail?

orders_df |> select(wait_min) |> filter(tier == "Gold") |> summarize(m = mean(wait_min))   # (a)
orders_df |> filter(tier == "Gold") |> select(wait_min) |> summarize(m = mean(wait_min))   # (b)
orders_df |> group_by(tier) |> filter(tier == "Gold") |> summarize(m = mean(wait_min))   # (c)
orders_df |> filter(tier == "Gold") |> mean(wait_min)                                    # (d)

**ontime-share** (Hard, R). On-time share by tier, best first.

Make ontime_tbl with one row per tier and the columns tier, prop_on_time (the proportion of orders with on_time == "Yes"), and prop_fast (the proportion of orders with a wait under 15 minutes, using a column fast that you add first), sorted by prop_on_time from largest to smallest.

## Plots with ggplot2

**histogram** (Easy, R). The distribution of commute times.

Make p, a histogram of commute_min for all commuters with bins 5 minutes wide, with the two modes in different fill colors.

**box-by-tier** (Easy, R). Wait times by tier.

Make p, a plot of the distribution of wait_min in each tier, with the tiers on the x-axis.

**fill-bars** (Normal, R). On-time share within each tier.

Make p, a bar chart with one bar per tier, where each bar is split into the proportions of on-time and late orders of that tier (every bar has height 1).

**fix-labels** (Normal, R). Fix the labels and the color.

This scatter plot of wait against distance has its axis titles swapped and was meant to draw every point in dark blue:

ggplot(orders_df, aes(x = dist_km, y = wait_min, color = "darkblue")) +
  geom_point() +
  labs(x = "Wait (min)", y = "Distance (km)")
Fix both mistakes in p.

**bar-mean** (Normal, question). Bars cannot show a mean here.

Why does ggplot(orders_df, aes(x = tier, y = wait_min)) + geom_bar(position = "fill") fail to show the mean wait of each tier?

## Probability with R

**binom-four** (Easy, R). Exactly, at most, at least, between.

Each of 10 bus riders is late with probability 0.4, independently. Let X be the number who are late. Set p_exact =P(X=3), p_at_most =P(X<= 3), p_at_least =P(X>= 4), and p_between =P(2<= X<= 5).

**sensor-crate** (Normal, R). Draws without replacement.

A crate holds 25 sensors: 15 pass calibration and 10 fail. We draw 8 without replacement. Set p_five to the probability that exactly 5 of the 8 pass, and p_six_up to the probability that at least 6 pass.

**first-defect** (Normal, R). The first defect on the fourth test.

Sensors are tested one at a time; each is defective with probability 0.2, independently. Set p_fourth to the probability that the first defective sensor is the fourth one tested, and mean_tests to the expected number of tests up to and including the first defect.

**dice-product** (Normal, R). The product of two four-sided dice.

Simulate 10000 rolls of two fair four-sided dice (faces 1 to 4) and keep the product of each pair in products. Then set p_four to the proportion of products equal to 4. The exact value is 3/16: the rolls (1,4), (2,2) and (4,1).

**three-dice** (Normal, R). The sum of three dice.

Someone simulates the sum of three fair six-sided dice with sample(3:18, size = 1). Write a correct simulation of 10000 sums in sums, and set p_ten to the proportion equal to 10 (exactly 27/216 = 0.125).

**coffee-box** (Normal, R). A box model for the coffee claim.

A roaster claims that 80% of tasters prefer Blend A. Under that claim, simulate 2000 samples of 50 tasters: build box so that drawing from it gives "A" with probability 0.8 and "B" otherwise, draw 50 with replacement, and count the A's. Set p_low to the proportion of samples with 34 or fewer A's (exactly, pbinom(34, 50, 0.8) \approx 0.031).

**pmf-ev** (Normal, R). Expected value and variance from a CDF.

A discrete random variable X has CDF F(x)=0 for x<-2, 0.10 on [-2,1), 0.50 on [1,4), 0.80 on [4,5), and 1 for x>= 5. Its possible values are the jump points. Set p to the probabilities of the values in x, then compute ev =E[X] and var_x =Var(X).

**me-vs-indep** (Normal, question). Mutually exclusive or independent?.

Two fair dice are rolled. A: the first die shows 1 or 2. B: the sum is even. Are A and B mutually exclusive, independent, both, or neither? Can two events with positive probability be both?

**attendance** (Hard, R). Shift and scale, checked by simulation.

Each of 72 students attends a review session with probability 5/6, independently, and 4 teaching assistants always attend. Let T be the total attendance. Set ev_T and sd_T to the exact E[T] and SD(T), then simulate 10000 values of T in totals with rbinom() and check that mean(totals) and sd(totals) come out close.

## Bootstrap intervals and hypothesis tests

**obs-prop** (Easy, R). The observed proportion.

In tasters, each of 50 rows is one taster and pref is "A" or "B". Make obs_prop, the sample proportion preferring A, with specify() and calculate().

**normal-approx** (Normal, R). The Normal approximation for a sample mean.

Clinic waiting times have population mean 24 minutes and SD 12 minutes, skewed right. For a random sample of n=144 patients, set se to the standard error of the sample mean, p_over_26 to the Normal approximation of P(\bar X>26), and n_third to the sample size that makes a 95% interval one third as wide.

**coffee-test** (Normal, R). Testing the 80% claim.

Test H_0: p = 0.8 against H_A: p!= 0.8 for the tasters. Build null_dist from 1000 samples drawn under the null, then set p_two to a one-row table whose column p_value is the two-sided p-value. The observed \hat p is 0.68, below 0.8, so the smaller tail is the lower one.

**perm-test** (Normal, R). A permutation test for the bootcamp.

In bootcamp, 40 students were randomly assigned to a group ("bootcamp" or "control") and took a test (score). Compute obs_diff, the bootcamp mean minus the control mean, then the null distribution of that difference from 1000 shuffles, and p_val, the p-value for H_A: the bootcamp raises the mean score.

**boot-ci** (Normal, R). A percentile interval for a mean.

waits holds 40 clinic waiting times (wait, in minutes), skewed right. Make ci, a 95% percentile bootstrap interval for the mean wait, from 1000 resamples.

**p-meaning** (Normal, question). What a p-value is not.

A supplier claims 98% of pods are defect-free (H_0: p=0.98, H_A: p<0.98). A sample gives a p-value of 0.0784. Someone writes: "Since 0.0784 > 0.05, we accept H_0, and there is a 7.84% chance that the claim is true." What is wrong, and what are the Type I and Type II errors here?

**paired-gain** (Hard, R). Paired gains.

In rehab, each of 12 patients has a score before and after a program. Make gain_ci, a 95% percentile bootstrap interval for the mean gain (after minus before) from 1000 resamples, and set excludes_zero to TRUE or FALSE by comparing the interval with 0 (compute it from gain_ci).

**infer-bugs** (Hard, question). Four bugs in two infer pipelines.

An analyst wants a 95% bootstrap interval for the proportion of patients who improved, and a test of independence between arm ("treated" or "control") and improved ("yes" or "no") with an observed difference treated minus control of obs_diff = 0.14. Find the four mistakes.

ci <- trial |>
  specify(response = improved, success = "yes") |>
  hypothesize(null = "point", p = 0.5) |>
  generate(reps = 2000, type = "bootstrap") |>
  calculate(stat = "prop") |>
  get_ci(level = 0.95)

null_dist <- trial |>
  specify(response = improved, explanatory = arm, success = "yes") |>
  hypothesize(null = "independence") |>
  generate(reps = 1000, type = "draw") |>
  calculate(stat = "diff in props")

null_dist |>
  visualize() |>
  shade_p_value(obs_stat = obs_diff, direction = "both")

## Linear regression and test error

**fit-coef** (Easy, R). Fit the model and read the baseline.

Fit m_wait, a linear model of wait_min on dist_km and tier using orders_df, and set n_coef to its number of coefficients. Which tier is the baseline?

**split** (Easy, R). Split into training and test rows.

Shuffle apartments (100 rows) and split it into train, the first 80 shuffled rows, and test, the other 20, so no apartment is in both.

**gold-silver** (Normal, R). Gold minus Silver at the same distance.

With m_wait, the model of wait_min on dist_km and tier (refitted in the first line), predict the wait of a Gold order and of a Silver order, both 4 km away, with predict(). Set gap to Gold minus Silver.

**cor-slope** (Normal, R). Correlation and the least-squares slope.

Set r to the correlation of dist_km and wait_min, and slope to the least-squares slope of wait_min on dist_km computed from r and the two standard deviations, b_1 = r s_y/s_x. It should equal coef(lm(wait_min ~ dist_km, data = orders_df))[2].

**test-score** (Normal, R). Test MSE, RMSE and R².

Fit m_rent on apt_train, predicting rent from sqft, transit_min and district. Then make scores, a one-row table with the test MSE, RMSE and R2 computed on apt_test.

**interaction** (Normal, R). An interaction adds slopes.

Fit m_int, where the slope of dist_km may differ by tier, and set n_int to its number of coefficients. Also build X, the predictor matrix of dist_km and tier without the intercept column, as the matching tutorial does.

**overfit** (Hard, R). Overfitting with a high-degree polynomial.

Use only the first 15 training rows, small_train. Fit m1, rent on sqft, and m6, rent on a degree-6 polynomial in sqft. Make mse_tbl, a one-row table with the columns train_1, train_6 (MSE on small_train) and test_1, test_6 (MSE on apt_test). Which model overfits?

**reg-edges** (Hard, question). Edge cases of lm() and predict().

- What does lm() report for the slope if every training row has the same dist_km?

- What happens if the test data has a tier, "Platinum", that never appears in the training data?

- Rents are converted from dollars to euros (multiply by 0.92) and floor areas from square feet to square metres (divide by 10.76). What happens to the slope, the MSE and R^2?

- Why is lm(sqft ~ rent) not the inverse of lm(rent ~ sqft)?

## Logistic regression and classification

**churn-prob** (Easy, R). One customer's churn probability.

Fit m_churn on churn_train, predicting churned from months_active and support_tickets. Set p_new to the predicted churn probability of a customer with 10 active months and 5 tickets using predict(), and p_formula to the same number from the coefficients and the formula above.

**confusion** (Normal, R). Confusion counts and rates.

With the model of the previous exercise (refitted in the first line), classify the test customers at threshold 0.5 and make rates: one row with TP, FP, TN, FN, MCR, Precision and Recall, where a positive is a churn.

**odds** (Normal, question). Reading a logistic coefficient.

A default model glm(default ~ util + income_k, family = "binomial") has slope 0.40 for util. What does e^{0.40}\approx 1.49 mean? What scale does predict() return without type = "response"?

**threshold** (Hard, R). Raising the threshold.

Repeat the previous exercise at threshold 0.7 and store the row in rates_70. Then set precision_up and recall_up to TRUE or FALSE: did each rise compared with threshold 0.5? Compute them; the 0.5 table is given as rates_50.

## Experiments, confounding and matching

**experiment** (Easy, R). Difference in means in an experiment.

In bootcamp, students were randomly assigned to group "bootcamp" or "control". Make group_means, the mean score per group in a column mean_score, and ate_hat, the bootcamp mean minus the control mean, with calculate().

**simpson** (Normal, R). Simpson's paradox in a clinic.

In clinic, each row is a patient with severity ("Mild" or "Severe"), treated ("Yes" or "No") and success (1 or 0). Make pooled, the success rate by treated (column rate), and by_severity, the success rate by severity and treated (columns rate and n). Compare them.

**smd** (Normal, R). Balance before matching.

Make bal with bal.tab() from cobalt: the balance of age and fitness between employees who joined and who did not, with the pooled standard deviation in the denominator. Which covariates are out of balance?

**dag-roles** (Normal, question). Confounder, mediator or collider?.

Baseline fitness affects both joining the program and later health. Joining raises weekly steps, which improve later health. Joining and later health both affect winning a year-end health award. For the total effect of joining on later health, classify baseline fitness, weekly steps and the award, and say which ones belong in a regression or matching.

**before-after** (Normal, question). Before and after a bike lane.

Daily riders on a street were 1200 and 1600 in the two months before a protected bike lane opened, and 2400 and 2200 in the two months after. What is the before-and-after difference, and why can it not be read as the lane's effect on its own? What would a difference in differences add?

**match** (Hard, R). Nearest-neighbor matching.

Match each employee who joined with the most similar non-joiner on age and fitness (one neighbor, with replacement, scaled Euclidean distance) using Match(), and set att_hat to the estimated average effect of joining on health for those who joined.
