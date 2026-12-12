# Weeks 9-12 exercise prompts

Each block in `exercises.R` matches the exercise with the same ID in `exercises.html`.

1. **Ice cream** (`icecream.csv`, 12 days; `new_icecream.csv`, 4 new days)
   - `c1a`: Complete the summary of `icecream` and the least-squares fit of `cones` on `temp_f`.
   - `c1b`: Compute the RMSE of `m_ice` on the four days in `new_icecream`.
2. **Stopping distance** (`driving.csv`, 18 stops; `new_driving.csv`, 6 new stops)
   - `c2a`: Fit `m_quad` so that predicted stopping distance can curve with speed, keeping `wet_road`.
   - `c2b`: Compute the test RMSE of `m_lin` and of `m_quad` on `new_driving`.
3. **Used cars** (`cars_train.csv`, 24 cars; `cars_test.csv`, 12 cars)
   - `c3a`: Fit `m_car_add` with one age slope for all cars and `m_car_int` with a separate age slope for hybrids.
   - `c3b`: Compute the test RMSE of `m_car_over` on `cars_test`.
4. **Penguins** (`penguins_sample.csv`, 36 penguins)
   - `c4a`: Compute the count, mean, and SD of `bill_length_mm` for each species.
   - `c4b`: Compute a 95% bootstrap percentile interval for the mean Adelie bill length from 1,000 resamples.
5. **Resume callbacks** (`resumes.csv`, 40 applicants)
   - `c5a`: Fit `m_log` and predict the callback probability of the two applicants in `new_applicants`.
   - `c5b`: Compute the misclassification rate, precision, and recall of `m_log` at cutoff 0.5.
6. **Screening cutoff** (same model)
   - `c6`: Set `th_c6` to the cutoff in {0.3, 0.5, 0.7} with the highest precision among those with recall at least 0.85.

All eight datasets are simulated for these exercises.
