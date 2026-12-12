# STAT 20 Week 13 exercises: causation and randomized experiments: prompts

The questions and code tasks of `exercises.html`, in the same order. Answers are on the page.

## Salary by department
- Code `w1a` (1a. Mean salary of each group): Compute the mean salary and the number of employees in each group. Name the columns mean_sal and n.
- Question 1.1: Which group has the higher mean salary overall?
- Code `w1b` (1b. Mean salary of each group within each department): Compute the mean salary of each group within each department.
- Question 1.2: Within Engineering, which group has the higher mean salary?
- Question 1.3: Within Operations, which group has the higher mean salary?
- Question 1.4: How do the two groups differ in the share of their employees who work in Engineering, the higher-paying department?
- Code `w1c` (1c. Regression on group and department): Fit the linear model of salary_k on group and dept, and print its coefficients.
- Question 1.5: What does the coefficient of groupGroup_B, about \(+4.30\), estimate?
- Question 1.6: Suppose an employee's group affects which department the employee is placed in. What does holding dept fixed then leave out?

## Laptop or longhand notes
- Question 2.1: With Longhand as the treatment, what are the two potential outcomes of one student?
- Question 2.2: Why is the difference in mean quiz scores, Longhand minus Laptop, an unbiased estimate of the ATE here?
- Code `w2a` (2a. Mean and variance of prior GPA in each group): Compute the mean and the variance of prior_gpa in each group. Name the columns mean_gpa and var_gpa.
- Question 2.3: Using the output of 2a, what is \(\mathrm{SMD}(\text{prior\_gpa})\) with Longhand as the treatment?
- Question 2.4: Is an SMD of \(-0.58\) in this experiment by itself evidence that the randomization went wrong?
- Code `w2b` (2b. Observed difference in mean quiz score): Compute the observed difference in mean quiz score, Longhand minus Laptop.
- Question 2.5: State the sharp null hypothesis for this experiment.
- Code `w2c` (2c. Permutation p-value): Compute the two-sided permutation \(p\)-value of the difference in 2b from \(1000\) shuffles of method.
- Question 2.6: If none of the \(1000\) shuffles had been as extreme as the observed difference, what add-one estimate of the \(p\)-value would be reported?

## Campus gym hours
- Code `w3a` (3a. Mean visits in each campus and period): Compute the mean weekly visits for each combination of treated and post.
- Question 3.1: What is the change in mean weekly visits at North Campus, later period minus earlier?
- Question 3.2: What is the change at South Campus over the same weeks?
- Question 3.3: What is the difference in differences?
- Code `w3b` (3b. Interaction regression): Fit the linear model of visits_wk on treated, post and their interaction, and print the coefficient of treated:post.
- Question 3.4: State the parallel trends assumption for this setting.
- Question 3.5: Give one event that would make that assumption false.

## Clinic weekend hours
- Code `w4` (4. Effect of the weekend hours): Estimate the effect of the extended weekend hours on weekly checkups at Clinic A, and store the estimate in outreach_est.
- Question 4.1: What assumption does the estimate in 4 need in order to be the effect of the weekend hours?
- Question 4.2: Why is Clinic A's own change, \(-2.85\), not the effect of the weekend hours?
