# Final review

## Course surveys (`datasets/course_surveys.csv`, 60 rows)

- **1.1.** `student_id` runs from 1001 to 1060, and `mean(student_id)` is 1030.5. Is `student_id` nominal or quantitative? Is 1030.5 the id of a student in the table, or only the average of the labels?
  - Nominal. The digits label students. The gap from 1001 to 1002 is not a measured quantity, so 1030.5 is not a feature of the students.
- **1.2.** Thirteen students are in the morning section and attended office hours. There are 60 students, 30 morning students, and 38 students who attended office hours. State what 13/60, 13/30, and 13/38 each count.
  - 13/60 counts morning office-hour students among all 60 students. 13/30 counts them among the 30 morning students. 13/38 counts them among the 38 office-hour students.
- **1a.** Among students with `study_hours >= 6`, `major_summary` has one row per major, with `n` and `mean_final`, highest mean first. `section_oh` has one row per section, with `n` and `oh_rate`, highest rate first.
- **1b.** Compute `p_joint_morn_oh`, `p_oh_given_morn`, `p_morn_given_oh`, and `p_marg_oh`. `major_oh_rates` has `major`, `n`, and `oh_rate`, highest rate first.
- **1c.** `fixed_mid_summary` has one row per major among students with `study_hours >= 5`, with `n` and `avg_mid`, highest mean first.

## Warranty payouts (`datasets/warranty_pmf.csv`)

A crate has 30 sensors, 18 passing and 12 failing.

- **2.1.** `sample(3:18, size = 1)` draws one integer from 3 through 18. The sum of three dice is also an integer from 3 to 18. State how the two distributions differ. `sample(1:6, size = 10)` draws 10 values from six faces with `replace = FALSE`. State what that call returns.
  - `sample(3:18, size = 1)` gives every integer probability 1/16. The sum of three dice is near 10 much more often than it is 3 or 18. `sample(1:6, size = 10)` has no result: 10 draws without replacement need 10 distinct faces. The sum of three dice is `sum(sample(1:6, size = 3, replace = TRUE))`.
- **2.2.** The cdf is flat from 0 to 15. State `P(X = 10)`. For `Y = -3X + 25`, state why `SD(Y)` is positive.
  - A flat cdf has no jump, so `P(X = 10) = 0`. `SD(aX+b) = |a| SD(X)`, so `SD(Y) = 3 SD(X)`.
- **2a.** `p_binom_6` is exactly 6 passing sensors in 10 draws with replacement. `p_hyper_6` is the same count without replacement. `p_binom_ge8` is the with-replacement probability of at least 8. `sim_dice_3` holds 3,000 sums of three fair dice.
- **2b.** From `warranty_pmf`, compute `P(X = 10)`, `P(X <= 15)`, `E(X)`, `Var(X)`, and `SD(X)`. For `Y = -3X + 25`, compute `E(Y)` and `SD(Y)`.

## Batteries

`battery_pairs` has 30 cells, each measured cool and warm (`r = 0.951`). `battery_lot` has 40 cells, Type A or Type B.

- **3.1.** A paired bootstrap resamples rows, so `hrs_cool - hrs_warm` stays on one cell. Drawing the two columns as two separate samples pairs a cool lifetime with a different cell. State what that second sample changes about the differences.
  - The paired differences have standard error about 0.25. Mixing cells makes the standard error about 1.13.
- **3.2.** `get_ci(level = 0.95, type = "percentile")` uses two quantiles. Name them. The observed difference in means is about +3.94. State what `get_p_value` counts for `direction = "greater"` and for `direction = "both"`.
  - The 2.5% and 97.5% quantiles. `"greater"` is the share of permuted differences at least as large as the observed difference. `"both"` doubles the smaller one-sided tail and caps the result at 1.
- **3a.** `diff` is `hrs_cool - hrs_warm`. `obs_stat` is the mean of `diff`. `boot` holds 1,000 bootstrap means of `diff`. `ci` is the 95% percentile interval.
- **3b.** `obs_stat` is the difference in mean `hours`, type `"B"` minus type `"A"`. `null_dist` holds 1,000 permutations under independence. `p_greater` uses direction `"greater"`. `p_both` uses direction `"both"`.

## Fuel consumption (`datasets/fuel_train.csv`, 80 vehicles; `datasets/fuel_test.csv`, 60 vehicles)

`Y` is fuel consumption in L/100 km. `X_1` is speed (km/h), `X_2` is mass (kg), `X_3` is outside temperature (°C), and `X_4` is driver age (years). These are the Fall 2026 prediction extra-practice tables.

- **4.1.** A fit of `Y` on `X_2` has intercept 6.11000 and slope 0.00305. One training vehicle has `X_2` = 1780 and `Y` = 13.3. Another has `X_2` = 1120 and `Y` = 8.0. Compute each residual in L/100 km. A positive residual means the vehicle used more fuel than the fit predicted.
  - At 1780 kg the prediction is 11.54 and the residual is 1.76 L/100 km. At 1120 kg the prediction is 9.53 and the residual is −1.53 L/100 km.
- **4.2.** The training-mean baseline has training MSE about 13.7 and training RMSE about 3.70. State the units of the MSE, the RMSE, and `R^2`. State why the mean and median baselines are not overfitting.
  - MSE is in (L/100 km)^2. RMSE is in L/100 km. `R^2` has no units. Each baseline is one number from the training set, so it cannot follow individual vehicles. A small train/test gap is the split, not overfitting.
- **4a.** `Y_bar` and `Y_tilde` come from `fuel_train`. Both sets get those two predictions. `train_err` and `test_err` hold the MSE and RMSE of each baseline.
- **4b.** `X_1_t = (X_1 - 70)^2` is added to both sets. `model_1_t` is `lm(Y ~ X_1_t)` on the training set. `train_metrics` and `test_metrics` hold MSE, RMSE, and `R^2 = 1 - MSE / mean((Y - Y_bar)^2)`, with `Y_bar` the training mean on both sets.
- **4.3.** `poly(X_4, 1)` beside `X_1`, `X_2`, `X_3`, and `X_1_t` has training RMSE about 0.362 and test RMSE about 0.472. `poly(X_4, 20)` has training RMSE about 0.273 and test RMSE about 2.21. State which RMSE moved down, which moved up, and what that gap is.
  - The training RMSE fell and the test RMSE rose. That gap is overfitting.
- **4c.** Record the training and test RMSE of the degree-1 fit and the degree-20 fit.

## Defective parts (`datasets/parts_train.csv`, 150 parts; `datasets/parts_test.csv`, 500 parts)

`Y` is 1 when the part is defective. `X_1` is curing temperature (°C), `X_2` is line speed (parts/min), `X_3` is humidity (%), and `X_4` is operator age (years). These are the Fall 2026 prediction extra-practice tables.

- **5.1.** The training proportion of defective parts is about 0.327. The baseline decision is 1 when that proportion is above 0.5. State the decision on every part, the training recall, and why the training precision is not a number.
  - The decision is 0 on every part. Recall is 0. Precision is 0/0, which is undefined. The baseline never flags a defective part, and it is not overfitting.
- **5a.** `prop_1` is the mean of `Y` on `parts_train`. Both sets get `p_hat` and `Y_hat = ifelse(p_hat > 0.5, 1, 0)`. `train_cls` and `test_cls` hold TP, FP, TN, FN, MCR, Precision, and Recall.
- **5.2.** The logistic fit of `Y` on `X_1 + X_2 + X_3 + X_4`, with a 0.5 cutoff, has training MCR about 0.327 and training recall 0. The test MCR is about 0.286, the test precision is 1, and the test recall is about 0.014. State whether that gap is overfitting.
  - The test MCR is not worse than the training MCR, so this is not overfitting yet. Overfitting shows up when `X_4` is replaced by `poly(X_4, degree)` and the degree is raised until the training MCR falls and the test MCR gets worse.
- **5b.** `model_all` is `glm(Y ~ X_1 + X_2 + X_3 + X_4, family = "binomial")` on `parts_train`. Probabilities use `type = "response"`. The decision is 1 when the probability is above 0.5. `train_logit` and `test_logit` hold MCR, Precision, and Recall.
