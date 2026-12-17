# STAT 20 Weeks 9-12 review solutions: regression, bootstrap, classification
library(tidyverse)
library(infer)
library(broom)
icecream <- read_csv("data/icecream.csv", show_col_types = FALSE)
new_icecream <- read_csv("data/new_icecream.csv", show_col_types = FALSE)
driving <- read_csv("data/driving.csv", show_col_types = FALSE)
new_driving <- read_csv("data/new_driving.csv", show_col_types = FALSE)
cars_train <- read_csv("data/cars_train.csv", show_col_types = FALSE)
cars_test <- read_csv("data/cars_test.csv", show_col_types = FALSE)
penguins_sample <- read_csv("data/penguins_sample.csv", show_col_types = FALSE)
resumes <- read_csv("data/resumes.csv", show_col_types = FALSE)
resumes_train <- slice(resumes, 1:20)
resumes_test <- slice(resumes, 21:40)

# --- c1a ---
ice_summary <- icecream |>
  summarize(
    mean_temp = mean(temp_f),
    mean_cones = mean(cones),
    r = cor(temp_f, cones)
  )
ice_summary

m_ice <- lm(cones ~ temp_f, data = icecream)
coef(m_ice)

# --- c1b ---
new_eval <- new_icecream |>
  mutate(
    pred = predict(m_ice, newdata = new_icecream),
    resid = cones - pred
  )
new_eval
ice_test_rmse <- new_eval |>
  summarize(RMSE = sqrt(mean(resid^2))) |>
  pull(RMSE)
ice_test_rmse

# --- c2a ---
m_lin <- lm(dist_ft ~ speed_mph + wet_road, data = driving)
m_quad <- lm(dist_ft ~ poly(speed_mph, 2) + wet_road, data = driving)
glance(m_lin) |> select(r.squared)
glance(m_quad) |> select(r.squared)
coef(m_quad)

# --- c2b ---
stop_rmse <- new_driving |>
  mutate(
    pred_lin = predict(m_lin, newdata = new_driving),
    pred_quad = predict(m_quad, newdata = new_driving)
  ) |>
  summarize(
    lin_test_rmse = sqrt(mean((dist_ft - pred_lin)^2)),
    quad_test_rmse = sqrt(mean((dist_ft - pred_quad)^2))
  )
stop_rmse

# --- c3a ---
m_car_add <- lm(price_k ~ age_yr + mileage_k + hybrid, data = cars_train)
m_car_int <- lm(price_k ~ age_yr * hybrid + mileage_k, data = cars_train)
coef(m_car_int)
glance(m_car_add) |> select(r.squared)
glance(m_car_int) |> select(r.squared)

# --- c3b ---
m_car_over <- lm(price_k ~ poly(age_yr, 6, raw = TRUE) * hybrid + poly(mileage_k, 3, raw = TRUE),
                 data = cars_train)
train_over <- cars_train |>
  mutate(pred = predict(m_car_over)) |>
  summarize(RMSE = sqrt(mean((price_k - pred)^2)))
test_rmse <- cars_test |>
  mutate(pred_add = predict(m_car_add, newdata = cars_test),
         pred_int = predict(m_car_int, newdata = cars_test),
         pred_over = predict(m_car_over, newdata = cars_test)) |>
  summarize(add_test = sqrt(mean((price_k - pred_add)^2)),
            int_test = sqrt(mean((price_k - pred_int)^2)),
            over_test = sqrt(mean((price_k - pred_over)^2)))
train_over
test_rmse

# --- c4a ---
peng_summary <- penguins_sample |>
  group_by(species) |>
  summarize(
    count = n(),
    mean_bill = mean(bill_length_mm),
    sd_bill = sd(bill_length_mm)
  )
peng_summary

# --- c4b ---
adelie <- penguins_sample |> filter(species == "Adelie")
set.seed(20)
boot_means <- adelie |>
  specify(response = bill_length_mm) |>
  generate(reps = 1000, type = "bootstrap") |>
  calculate(stat = "mean")
ci_adelie <- boot_means |> get_ci(level = 0.95, type = "percentile")
ci_adelie

# --- c5a ---
m_log <- glm(callback ~ exp_years + honors, data = resumes_train, family = "binomial")
coef(m_log)
new_applicants <- data.frame(exp_years = c(5, 2), honors = c(1, 0))
p_new <- predict(m_log, newdata = new_applicants, type = "response")
p_new

# --- c5b ---
cls_metrics <- resumes_test |>
  mutate(p_hat = predict(m_log, newdata = resumes_test, type = "response"),
         y_hat = ifelse(test = p_hat >= 0.5, yes = 1, no = 0)) |>
  summarize(TP = sum(callback == 1 & y_hat == 1),
            FP = sum(callback == 0 & y_hat == 1),
            TN = sum(callback == 0 & y_hat == 0),
            FN = sum(callback == 1 & y_hat == 0)) |>
  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),
         Precision = TP / (TP + FP),
         Recall = TP / (TP + FN))
cls_metrics

# --- c6 ---
th_c6 <- 0.3
c6_metrics <- resumes_test |>
  mutate(p_hat = predict(m_log, newdata = resumes_test, type = "response"),
         y_hat = ifelse(test = p_hat >= th_c6, yes = 1, no = 0)) |>
  summarize(TP = sum(callback == 1 & y_hat == 1),
            FP = sum(callback == 0 & y_hat == 1),
            TN = sum(callback == 0 & y_hat == 0),
            FN = sum(callback == 1 & y_hat == 0)) |>
  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),
         Precision = TP / (TP + FP),
         Recall = TP / (TP + FN))
c6_metrics
