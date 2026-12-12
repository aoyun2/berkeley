# STAT 20 Week 15 exercises: observational studies and matching: prompts

The questions and code tasks of `exercises.html`, in the same order. Answers are on the page.

## Clinic follow-up visits
- Code `w1a` (1a. Mean recovery with and without a visit): Compute the mean recovery score and the number of patients for each value of clinic_visit. Name the columns mean_rec and n.
- Question 1.1: How much higher is the mean recovery score of the patients who declined the visit?
- Code `w1b` (1b. Mean recovery within each severity): Compute the mean recovery score and the number of patients for each combination of severity and clinic_visit.
- Question 1.2: Within each severity level, which group has the higher mean recovery?
- Question 1.3: Compare the share of Severe patients among those with a visit and among those without.
- Question 1.4: Weighting each within-severity difference by the number of treated patients at that level, what is the stratified estimate of the ATT?
- Question 1.5: The six treated patients aged \(73\) to \(81\) have no control patient of similar age. Which assumption fails for them?
- Code `w1c` (1c. The same table inside the overlap): Repeat 1b using only the patients aged \(65\) or younger.
- Question 1.6: Inside the overlap, what is the treated-weighted estimate of the ATT?

## Peer mentorship
- Code `w2a` (2a. Prior GPA in each group): Compute the mean and the variance of prior_gpa for the mentored and the other students. Name the columns mean_prior and var_prior.
- Question 2.1: From the output of 2a, what is \(\mathrm{SMD}(\text{prior\_gpa})\), mentored minus not mentored?
- Code `w2b` (2b. Mean term GPA in the matched sample): Keep only the students with a pair, and compute the mean term_gpa of the mentored students and of their matched controls.
- Question 2.2: What is the matched estimate of the effect of mentorship?
- Question 2.3: Does the matched estimate target the ATE or the ATT?
- Code `w2c` (2c. Regression with and without office hours): Fit the model of term_gpa on mentorship and the three pre-term covariates, then the same model with office_hours added, and print both coefficients of mentorship.
- Question 2.4: Why does the coefficient of mentorship shrink from \(+0.326\) to \(+0.197\) when office_hours is added?
- Question 2.5: An unmeasured binary trait is \(25\) percentage points more common among mentored students. How much would it have to raise term GPA to explain away the matched estimate \(+0.3275\)?

## Nearest-neighbor matching with Match()
- Code `w3a` (3a. Matched estimate of the ATE): Estimate the ATE of cal_grad on getting a good job by one-nearest-neighbor matching on the scaled covariates, with matches reused.
- Question 3.1: From summary(out) (estimate \(0.4\), standard error \(0.1897\)), what is a \(95\%\) confidence interval for the ATE?
- Question 3.2: Why does the code turn rec into columns with model.matrix before matching?
- Question 3.3: Can the matched estimate be trusted as the causal effect of going to Cal?

## Drop-in lab
- Code `w4` (4. Effect of the drop-in lab): Estimate the effect of attending the lab on final_score for students who have comparable students in the other group, and store the estimate in lab_est.
- Question 4.1: Which students does your estimate describe?
- Question 4.2: Name one unmeasured factor that could still bias the estimate.

## Reading a headline
- Question 5.1: What kind of claim does the report state explicitly?
- Question 5.2: What kind of claim does the proposal imply?
- Question 5.3: What is the main threat to the implied claim?
- Question 5.4: What study would test the implied claim directly?
