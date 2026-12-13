# Gaps B: Stat 20 final-review handout vs. course notes (Units 3–5)

Handout audited: `/home/claude/sync/semesters/2026-fall/stat20/handouts/final-review/handout.tex`
Notes fetched 2026-12-12 (WebFetch plus raw HTML at the same URLs). Definitions are paraphrased.
Code note: of the twelve pages, only 4-prediction/02 and 4-prediction/05 have R code chunks, plus one `lm()` printout on 3-generalization/09. The bootstrapping page names the `infer` package and points to an "Ideas in Code" section that is not on the page. No page shows `specify/hypothesize/generate/calculate/get_ci/get_p_value/visualize/shade_p_value` calls (that code is in the tutorials, which were not in scope). On 3-generalization/11, the only `infer` trace is printed output.

Each item is marked **MISSING** (absent) or **PARTIAL** (mentioned but incomplete), and each ends with what the handout lacks.

---

## 1. From Samples to Populations (3-generalization/07)

1. **MISSING. Notation $n$ and $N$.** $n$ = sample size (the units observed and measured; "the data set"), $N$ = population size (the set the sample is drawn from). *The handout uses $n$, $N$ only as box-model parameters and never defines them as sample and population size.*
2. **PARTIAL. Statistic and parameter examples, and analogs.** A statistic can be a sample mean, median, proportion, correlation, or estimated linear-model coefficient. Every statistic has a population analog (population mean, population proportion, …). *The handout gives only $\bar x$ as an example and does not state the analog rule.*
3. **MISSING. "Statistical inference".** This is the term for using a sample (statistic) to infer a population quantity (parameter). *The term never appears in the handout.*
4. **MISSING. Two sources of estimation error: bias vs. variation (dart-board picture).** Bias means darts land systematically off-center in one direction. Variation (variability) means throws scatter erratically from one throw to the next. A representative sample has no bias. *The handout never defines bias and variance as the two error components.*
5. **PARTIAL. Selection bias (named and defined).** The selection mechanism picks some units with higher probability than others, so not all units are equally likely to be chosen. *The handout only says that "a sampling frame that leaves out some groups can bias an estimate". It does not name selection bias or give the unequal-probability definition.*
6. **MISSING. Convenience sample.** Units chosen because they are easiest to reach. This is biased when easy-to-reach units differ from hard-to-reach ones (example: the Pimentel front row). *Absent from the handout.*
7. **MISSING. Self-selection (volunteers) as selection bias.** Studies that rely on volunteers are biased if the volunteers differ from the target population. *Absent from the handout in the sampling context.*
8. **PARTIAL. Measurement bias definition and direction-of-bias examples.** The measuring process systematically misses the target in one direction. Examples: a blood-pressure reading in an anxious clinic setting reads too high; humidity misread as air pollution overstates pollution; sensitive survey questions ("ever cheated?") are under-reported, so the estimate is too low. *The handout has one sentence ("a scale that always reads too high"). It has no definition and no practice in deciding the direction of a bias.*
9. **PARTIAL. Non-response bias, full statement.** Selected units fail to respond, and the non-responders differ from the responders. The final sample size with full data is then smaller than the initial $n$. *The handout lacks the final-$n$ < initial-$n$ point.*
10. **MISSING. Remedies for each bias.** A simple random sample fixes selection bias. A pilot survey that improves question wording reduces measurement bias, and so do instrument calibration and random-order measurement in labs. Incentives reduce non-response. *Absent from the handout.*
11. **MISSING. Bias is not always worst.** A low-variance instrument with small bias can be preferable to an unbiased, high-variance one. Biased studies are still useful for piloting. *Absent from the handout.*
12. **PARTIAL. Sampling variability (definition).** This is the variability of a statistic from one random sample to the next. *The handout uses the phrase but never defines it.*
13. **MISSING. Measurement variability.** Repeated measurements of the same object differ, for example an absent-minded recorder who writes a random year. *Absent from the handout.*
14. **MISSING. Weighted (unequal-probability) sampling computation.** $P(\text{select unit } i)=w_i/\sum_j w_j$, e.g. $3/4900\approx0.0006$ for a junior and $10/4900\approx0.002$ for a first-year, which is a ratio of $10/3\approx3.33$. The weight is called a sampling weight. *Absent from the handout.*
15. **MISSING. Worked type: diagnosing each bias and its direction in a scenario (Pimentel).** The front-row convenience sample over-represents first-years, so selection bias pushes $\bar x$ too low. First-years claiming to be sophomores is measurement bias that pushes it too high. Non-response is unlikely when the question is asked in person. *The handout has P7(a) but no worked model of this reasoning.*
16. **MISSING. Simulating a sampling distribution under biased sampling shows both errors.** Over 500 repeated samples, the center of the $\bar x$ values sits off $\mu$ (bias) and their spread is the variability. *The handout's sampling distribution discussion assumes unbiased random sampling only.*

## 2. Confidence Intervals (3-generalization/08)

1. **PARTIAL. Standard error definition.** The SE is the standard deviation of the sampling distribution of a statistic. A separate name keeps it distinct from the SD of the data. *The handout uses SE formulas but never defines SE.*
2. **MISSING. Bias and variation read off a sampling distribution.** Bias is the horizontal offset between the parameter and the mean of the sampling distribution; variation is the spread. *Absent from the handout.*
3. **MISSING. Census.** A census has data on every unit of the population. *Absent from the handout.*
4. **PARTIAL. Simple random sample (SRS).** Draw $n$ times without replacement, each unit equally likely. The result is representative, with no selection bias. *The handout defines "random sample" as a "known, nonzero chance" and never defines an SRS.*
5. **PARTIAL. Greek/Latin convention.** Parameters are $\mu,\sigma,p$; statistics are $\bar x, s, \hat p$. For a large SRS, $\mu\approx\bar x$ and $\sigma\approx s$. *The handout uses $s$ and $\sigma$ without stating the convention or defining $s$ as the sample SD.*
6. **MISSING. Point estimate vs. interval estimate.** $\bar x$ is a point estimate of $\mu$; a CI is an interval estimate. *Absent from the handout.*
7. **MISSING. Population size does not matter when $n\ll N$.** The table gives $SE=\sigma/5,\ \sigma/10,\ \sigma/20$ for $n=25,100,400$, identical for $N=500, 5{,}000, 50{,}000$. *Absent from the handout.*
8. **PARTIAL. Normal-theory 95% CI for a mean.** \[ [\bar{x} - 1.96\, SE,\ \bar{x} + 1.96\, SE],\qquad SE(\bar x)\approx \frac{s}{\sqrt n}. \] *The handout gives $qnorm(0.975)\approx1.96$ and says "SE is $s/\sqrt n$" but never writes the interval.*
9. **PARTIAL. CLT statement as the notes give it.** Sums of random variables become approximately Normal as $n$ grows. $\bar x$ is a sum divided by $n$, and $\hat p$ is a sum of 0/1 values divided by $n$. *The handout invokes the CLT for $\bar X$ but not the "sum" form or why $\hat p$ qualifies.*
10. **MISSING. SD of a 0/1 box.** The population mean is $p$ and \[ \sigma=\sqrt{p(1-p)} \] (a Bernoulli draw). *Absent from the handout.*
11. **MISSING. Plug-in SE of $\hat p$.** \[ SE(\hat{p}) \approx \frac{\sqrt{\hat{p}(1-\hat{p})}}{\sqrt{n}} \] *The handout gives only $\sqrt{p(1-p)/n}$ with the unknown $p$.*
12. **MISSING. 95% CI for a proportion.** \[ \left[\hat{p} - 1.96 \frac{\sqrt{\hat{p}(1-\hat{p})}}{\sqrt{n}},\ \hat{p} + 1.96 \frac{\sqrt{\hat{p}(1-\hat{p})}}{\sqrt{n}}\right] \] *Absent from the handout.*
13. **MISSING. Derivation of $Var(\hat p)$.** \[ Var(\hat{p}) = Var\!\left(\tfrac{1}{n}Y\right)=\tfrac{1}{n^2}Var(Y)=\tfrac{1}{n^2}np(1-p)=\tfrac{p(1-p)}{n},\quad Y\sim\text{Binomial}(n,p) \] *The handout states the SE but does not derive it, although it has the pieces.*
14. **MISSING. Finite population correction for the SE of $\bar x$.** \[ SE(\bar{x}) = \sqrt{\frac{N-n}{N-1}}\ \frac{\sigma}{\sqrt{n}} \quad\text{(exact for an SRS)}. \] $\sigma/\sqrt n$ is exact with replacement. If $n=N$ then $SE=0$. If $n=1$ it equals the with-replacement SE. When $N\gg n$ it behaves like sampling with replacement. *The handout has the $(N-n)/(N-1)$ factor only for the hypergeometric variance.*
15. **MISSING. The two approximations in a Normal CI.** (i) The sampling distribution's shape is approximated by the Normal curve. (ii) $s$ is substituted for $\sigma$. *Absent from the handout.*
16. **MISSING. Worked type: probability statements about $\bar X$ via the Normal approximation.** For example $P(\bar x>88)\approx0.33$ and $P(85<\bar x<95)\approx1$ when $\mu=87.6$ and $SE\approx0.9$: standardize $z=(c-\mu)/SE$ and use `1 - pnorm(z)`. *P6(b) asks for this, but the handout never teaches standardizing $\bar X$.*
17. **PARTIAL. "Confident" phrasing.** "I am 95% confident that the population mean is between 84.3 and 88.2." Probability applies before sampling; afterwards the interval is fixed. *The handout gives the coverage interpretation but not the sanctioned sentence template.*

## 3. Bootstrapping (3-generalization/09)

1. **PARTIAL. Bootstrap vocabulary and the 4-step algorithm.** (1) Treat the sample as the *bootstrap population*. (2) Draw a *resample* of size $n$ with replacement. (3) Compute the *bootstrap statistic*. (4) Repeat to build the *bootstrap sampling distribution*. Some units appear several times and others not at all. *The handout describes the procedure but never uses these four terms.*
2. **PARTIAL. Percentile CI at any level.** A level-$L$ interval uses the $(1-L)/2$ and $1-(1-L)/2$ quantiles, so 99% uses the 0.5th and 99.5th percentiles. *The handout gives only 95% and 90%.*
3. **MISSING. Bootstrap SE.** The SD of the bootstrap distribution approximates the true SE, and $\mathrm{SD}(\text{bootstrap pop})/\sqrt{n}$ matches it (0.99 vs. a true 0.89). *Absent from the handout.*
4. **MISSING. Bootstrap CI ≈ Normal CI when $n$ is large.** The sample stands in for the population and the CLT holds, so both methods agree (84.4–88.0). *Absent from the handout.*
5. **MISSING. Bootstrapping a regression coefficient.** Resample rows of the data frame with replacement, refit `lm` on each resample, and keep the coefficient. The box model is one ticket per unit carrying all of its variables. Code from the notes: `lm(formula = body_mass_g ~ sex + flipper_length_mm, data = penguins_adelie)`, with output `(Intercept) 305.09`, `sexmale 599.34`, `flipper_length_mm 16.31`. *The handout mentions keeping rows paired but has no regression-coefficient bootstrap.*
6. **MISSING. CI containing 0 for a coefficient.** If 0 is inside the CI, the relationship (controlling for the other variables) is in doubt. If 0 is excluded, the feature is a reasonable addition (99% CI $[8.04, 26.8]$). *Not taught in the handout. P16(c) touches the CI/test link only for a mean.*
7. **MISSING. Numeric + categorical predictor gives parallel lines.** `y ~ sex + x` fits two parallel lines, one per level. *The handout explains indicator columns but not this geometric picture.*
8. **MISSING. Bootstrap cautions.**
   - It cannot fix an unrepresentative ("oddball") sample.
   - It works for means and mean-like statistics (regression coefficients, SDs).
   - It struggles when the statistic is influenced by outliers, when the parameter depends on extreme values (max/min), or when the sampling distribution is far from bell-shaped.
   - Resampling must mimic how the original sample was selected, and it cannot overcome non-random selection.
   - $n=5$ is too small to bootstrap.

   *Absent from the handout.*
9. **MISSING. Number of resamples.** The rule of thumb is 10,000; this class uses 500. Too few resamples gives a poor bootstrap distribution. *Absent from the handout. It says only that more $B$ makes the endpoints less noisy.*
10. **PARTIAL. Statistics the CLT covers.** Means, proportions, differences of two means, and differences of two proportions are all sums. The bootstrap is for statistics that are not sums or for small $n$. *The handout motivates the bootstrap with the median only.*

## 4. Hypothesis Testing (3-generalization/10)

1. **MISSING. CI vs. hypothesis test as the two classical tools.** A CI quantifies the uncertainty in an estimate. A test posits a model for how the data were generated and measures how consistent the data are with it. *Absent from the handout.*
2. **PARTIAL. Null hypothesis as a "chance process", with equivalent phrasings.** "Nothing interesting / business as usual". In the Gilbert case the null can be phrased as "death independent of Gilbert", "same probability of death on her shifts", or "difference in probabilities = 0". The null is stated in parameters, not statistics. *The handout has the parameter rule but not the chance-process framing or the equivalent forms.*
3. **MISSING. Difference-in-proportions test statistic (worked).** \[ \hat{p}_{gilbert} - \hat{p}_{no\_gilbert} = \frac{40}{257} - \frac{34}{1384} = .155 - .024 = .131 \] *The handout never computes a two-proportion statistic.*
4. **PARTIAL. Permutation mechanics and rationale.** Shuffle the response column (`death`) to break its link to the group column (`staff`), recompute the statistic, and repeat. Under independence, which response lands in which row is arbitrary, so any pairing was equally possible. The underlying idea is called exchangeability. *The handout says "shuffle labels" but gives no rationale and does not name exchangeability.*
5. **PARTIAL. Simulated p-value as a proportion.** The p-value is the share of simulated statistics at least as extreme as the observed one. If none of 500 is as extreme, the estimated p-value is 0. *The handout gives the code but not the "estimated p = 0" case.*
6. **MISSING. Third misinterpretation: "the p-value is the probability of the data".** It is a probability of a test statistic (not the full data), computed assuming $H_0$. *The handout covers the other two misreadings only.*
7. **MISSING. Court analogy.** A high p-value means "not guilty", not "innocent". No evidence is not proof of innocence. *Absent from the handout.*
8. **PARTIAL. Sanity check that $p\in[0,1]$.** A p-value is a conditional probability, so values like $-6$ or $3.2$ signal an error. *The handout mentions only capping at 1.*
9. **MISSING. Four questions to characterize any test.** What is the null? What is the observed statistic? How was the null distribution approximated? What does the p-value say and not say? *Absent from the handout.*
10. **PARTIAL. Catalogue of test situations.** A difference in two proportions (permutation); a poll's difference vs. an even split; a mean of 7 barrels (610 ppm) vs. the standard 500; a difference in mean tips under random assignment. *The handout works the one-proportion and one-mean cases only.*
11. **MISSING. Two ways to get a null distribution.** Computationally (permutation or simulation) or from probability theory (the CLT). *Absent from the handout.*
12. **MISSING. A test rules out chance, not confounders.** Gilbert postscript: her shifts might coincide with times when cardiac arrests are more common. *The handout separates association from causation in general but not as a limit of tests.*

## 5. Hypothesis Tests II (3-generalization/11)

1. **PARTIAL. Four-step structure of every test.** (1) Assert a model ($H_0$). (2) Choose a test statistic (mean, proportion, difference of means or proportions…). (3) Approximate the null distribution. (4) Assess consistency, visually or by p-value. *The handout presents the pieces but not as this ordered procedure.*
2. **PARTIAL. Point null vs. permutation null.** A point null fixes a parameter or category proportions, and data are simulated by drawing from a box built to match $H_0$. A permutation null asserts that two variables are unrelated and is simulated by shuffling, which fits when one variable defines two groups. *The handout has `null = "point"`/`"independence"` in a table row but does not explain "point null" or when to use each.*
3. **MISSING. Choosing the test statistic.** Use the empirical version of the quantity in $H_0$ (for $H_0: p=0.5$, use $\hat p$). *Absent from the handout.*
4. **MISSING. Chi-squared statistic.** For a categorical variable with more than two levels, a simple proportion will not do. The chi-squared statistic measures the "distance" between two categorical distributions (simulated vs. hypothesized). *Absent from the handout.*
5. **PARTIAL. `infer` point-null simulation output.** The printout has header `Response: side (factor)` and `Null Hypothesis: point`, then a tibble with columns `replicate` (int) and `stat` (dbl), e.g. `0.515, 0.499, 0.487`. *The handout names the verbs but never shows or explains the `replicate`/`stat` output.*
6. **PARTIAL. Visual assessment.** If the observed-statistic line touches no part of the null histogram, the p-value is about 0 and the data are inconsistent with $H_0$. With $\hat p_{obs}=450/1000=0.45$ under $H_0: p=0.5$, $H_A: p\ne0.5$, the extreme region is $\le0.45$ or $\ge0.55$. *The handout has the numeric version only.*

## 6. Wrong by Design (3-generalization/12)

1. **MISSING. Aliases.** A Type I error is a *false positive*; a Type II error is a *false negative*. *The handout never uses these names, though the classification section relies on FP/FN.*
2. **MISSING. The 2×2 decision table.** Rows: $H_0$ true / $H_A$ true. Columns: reject / fail to reject. Cells: Type I | good decision; good decision | Type II. *Absent from the handout.*
3. **MISSING. Court analogy for the errors.** A Type I error convicts an innocent person (Gilbert, if innocent). Raising the conviction standard lowers Type I errors and raises Type II errors, and lowering it does the reverse. *Absent from the handout.*
4. **PARTIAL. Significance level: definition and the strict inequality.** $\alpha\in(0,1)$ is the p-value threshold. The notes reject when $p<\alpha$ and call the result "statistically significant". *The handout uses $p\le\alpha$, which does not match the notes. "Statistically significant" is only implied.*
5. **MISSING. Choosing $\alpha$.** The convention is 0.05, adjusted to the field and to consequences. If a Type I error is costly, use a small $\alpha$ (0.01, 0.001). If a Type II error is costlier, use a larger $\alpha$ (0.10). *Absent from the handout.*
6. **MISSING. Two-proportion hypotheses in parameter notation (CPR study).** $H_0: p_T-p_C=0$; two-sided $H_A: p_T-p_C\neq0$; one-sided $H_A: p_T-p_C>0$. Estimates: $\hat p_C=11/50=0.22$, $\hat p_T=14/40=0.35$, $\hat p_T-\hat p_C=0.13$. The null comes from 1,000 random reassignments. One tail is 0.131, so the two-sided $p=0.262$ and we fail to reject. *Absent from the handout.*
7. **PARTIAL. Doubling-rule fine print.** Double the one tail even when the null distribution is asymmetric. If the result exceeds 1, report 1. Very large doubled p-values (e.g. 0.85) may be slightly inflated, but the conclusion is unchanged. *The handout covers only the cap at 1.*
8. **PARTIAL. Default to a two-sided test.** Use one-sided only when only one direction is truly of interest. *The handout says only that $H_A$ is fixed before looking at the data.*
9. **MISSING. Switching to one-sided after seeing the data doubles the Type I rate.** Rejecting in whichever tail the data fall gives $5\%+5\%=10\%$ instead of $\alpha=0.05$. *Absent from the handout.*
10. **PARTIAL. Power: definition and what it depends on.** Power is $P(\text{reject }H_0\mid H_0\text{ false})=1-\beta$, and it increases with effect size and with sample size. *The handout gives $1-\beta$ but not the dependence on effect size and $n$.*
11. **MISSING. Study planning and the ethics of power.** More data costs money and suffering, so pick the smallest $n$ that reaches the target power (commonly 80% or 90%). Mouse example: about 10% power with little data, 99.99% with 100,000 mice, about 90% with 400. Low power and excessive $n$ are both unethical. *Absent from the handout.*
12. **MISSING. Reading a non-significant study.** A high p-value prompts the question "was this just a low-powered study?" *Absent from the handout.*

## 7. Method of Least Squares (4-prediction/01)

1. **PARTIAL. Aliases.** Target variable $Y$: response, outcome, dependent variable, label. Features $X_1,\dots,X_q\equiv\mathbf X$: explanatory, independent, predictor variables. $X_j$ is now the $j$-th feature, not the $j$-th draw. *The handout defines features and target without the aliases or the notation change.*
2. **PARTIAL. Ordinal targets are a gray area.** Classification predicts a categorical target and regression a numerical one; an ordinal target is sometimes treated as numerical. *The handout lacks the ordinal caveat.*
3. **MISSING. Predictive algorithm notation.** \[ \hat{Y}(\mathbf{X}) \text{ or } \hat{Y}(X_1,\ldots,X_q) \text{ or just } \hat{Y} \] The hat means the predictor was learned from the old sample. "Model" here is not a parametric (distributional) model. *Absent from the handout.*
4. **MISSING. Generalization vs. prediction.** Generalization guesses unobservable parameters ($\mu,p,\sigma$) that can never be checked. Prediction guesses future, in-principle-observable random variables. *Absent from the handout.*
5. **PARTIAL. Baseline (trivial) regression model.** \[ \hat{Y}_{\text{baseline}}(\mathbf{X}) \equiv \bar{Y} \] It ignores the features. *The handout gives the formula for MSE$_{\text{baseline}}$ and uses $\hat y=\bar y$ inside a proof, but never presents the baseline model itself.*
6. **MISSING. Why squared error.** $E(Y-\bar Y)=0$, so signed errors cancel. The baseline's population MSE is \[ E\big((Y-\bar{Y})^2\big) = \left(1+\frac{1}{n}\right)\mathrm{Var}(Y), \] derived via $E(Y^2)=\mathrm{Var}(Y)+E(Y)^2$ and $\mathrm{Var}(\bar Y)=\mathrm{Var}(Y)/n$. *Absent from the handout.*
7. **MISSING. Irreducible error.** Prediction error does not go to 0 even with infinite $n$, for example a 43.3% misclassification rate when predicting the majority class. *Absent from the handout.*
8. **MISSING. Worked type: predicting a class from a grouping variable.** Predict the majority class within the feature's group. The error is the minority share: 43.3% overall, 20% once city = Rome is known. Strong association between feature and target means better predictions. *Absent from the handout.*
9. **PARTIAL. MSE written as a function of the coefficients and the OLS notation.** \[ \mathrm{MSE}(b_0,\ldots,b_q)=\frac1n\sum_{i=1}^n\big[Y_i-(b_0+b_1X_{1,i}+\cdots+b_qX_{q,i})\big]^2,\qquad \hat Y_{OLS}(\mathbf X)\equiv\hat b_{0,OLS}+\hat b_{1,OLS}X_1+\cdots \] *The handout states least squares in words with SSR but not as this optimization with $\hat b_{j,OLS}$.*
10. **MISSING. How OLS is solved.** Closed form: set the partial derivatives of the MSE to 0 and solve. Alternatively, iterative numerical methods start from a guess and repeatedly lower the MSE: Nelder–Mead (older, general, less reliable) and gradient descent (standard, used for deep learning). *Absent from the handout.*

## 8. Improving Predictions and Overfitting (4-prediction/02)

1. **MISSING. RMSE.** \[ \mathrm{RMSE}\equiv\sqrt{\mathrm{MSE}} \] It is in the units of $Y$, like SD vs. variance. *Absent from the handout.*
2. **PARTIAL. Worked type: plug-in prediction from a fitted line.** \[ \hat{Y}_{OLS}(X=15) = 96.2 + (-0.89)\cdot 15 = 82.85 \] (also by reading the graph). *The handout has no worked plug-in prediction for `lm`.*
3. **PARTIAL. $R^2$ as the fractional decrease in MSE.** \[ R^2=\frac{\mathrm{MSE}_{\text{baseline}}-\mathrm{MSE}_{\text{model}}}{\mathrm{MSE}_{\text{baseline}}}=1-\frac{\mathrm{MSE}_{\text{model}}}{\mathrm{MSE}_{\text{baseline}}}=1-\frac{\sum (Y_i-\hat Y_{i,OLS})^2}{\sum (Y_i-\bar Y)^2} \] Read it as the "proportion of the variability in $Y$ explained", e.g. $R^2=.56$ means poverty explains about 56% of the variability in graduation rate. *The handout lacks the "decrease / old" form and the interpretation sentence.*
4. **PARTIAL. $R^2$ properties.** $R^2\le1$ (1 only when MSE $=0$). It is almost always $\ge0$, but **negative** when the model is worse than the baseline. Near 1 means much better than the baseline; near 0 means barely better. *The handout gives $0\le R^2\le1$ on training only and never says that $R^2$ can be negative (e.g. on test data).*
5. **PARTIAL. Adding predictors never lowers OLS $R^2$; higher polynomial degree never lowers training $R^2$.** The ZAGAT models show this:
   ```r
   m1 <- lm(price ~ food, data = zagat)
   m2 <- lm(price ~ food + geo, data = zagat)
   m3 <- lm(price ~ food + geo + decor, data = zagat)
   m4 <- lm(price ~ food + geo + decor + service, data = zagat)
   ```
   Their $R^2$ values are 0.393, 0.399, 0.628, 0.628. The shapes: m2 = two parallel lines, m3 = two parallel planes, m4 = parallel hyperplanes. *The handout says that training MSE falls with flexibility, but not that $R^2$ is monotone in nested predictors. It has no nested-model example.*
6. **MISSING. Non-linear transformation of a predictor.**
   ```r
   flights <- flights |>
       mutate(log_dist = log(distance))
   lm_speed_from_log_dist <-
     lm(formula = avg_speed ~ log_dist, data=flights)
   ```
   \[ \hat{Y}(X) = \hat{b}_0 + \hat{b}_1 \log(X) \] The model is linear in the transformed variable and non-linear (curved) in the original $X$. Its $R^2$ is 0.843 vs. 0.72 for the linear fit. The trend it captures is concave (diminishing marginal returns). *Absent from the handout.*
7. **PARTIAL. Polynomial definition.** \[ f(x) = c_0 + c_1 x + c_2 x^2 + \dots + c_d x^d \] There are $d+1$ coefficients, and the degree $d$ is the largest exponent. A polynomial is fitted by adding transformed columns and running a linear model; example fit $\hat Y=-20.086+34.669X-16.352X^2+2.042X^3$. *The handout uses `poly()` but never defines a polynomial or degree.*
8. **MISSING. Interpolation.** A function that passes through every data point has sample MSE $=0$ and is the extreme of overfitting (e.g. the degree-20 fit). *Absent from the handout.*
9. **PARTIAL. Training and test sets come from the same population.** They must not overlap. *The handout covers non-overlap through the split but not the same-population requirement.*
10. **PARTIAL. Tuning workflow (train / validation / test).** Fit many models on train, pick the best on validation, then report performance on a separate test set. Reporting the test score of the model chosen on that same test set is too optimistic. *The handout names the validation set, but its worked example and pitfalls choose the degree by **test** MSE, which contradicts the notes.*
11. **MISSING. Test-set size and split rules.** 80/20 is common but not fixed. $n_{test}$ must be large enough for a narrow CI on performance ($\propto 1/\sqrt{n_{test}}$), and the rest goes to training. Assign rows uniformly at random. *The handout lacks the $1/\sqrt{n_{test}}$ reasoning.*
12. **PARTIAL. Overfitting criterion.** \[ \mathrm{MSE}(\hat Y,\text{old sample}) \ll \mathrm{MSE}(\hat Y,\text{new sample}) \] Test $R^2$ rises and then falls with degree (best near $d=4$ in the notes); training $R^2$ rises steadily. *The handout shows MSE curves but not the $R^2$ version.*

## 9. Logistic Regression (4-prediction/05)

1. **MISSING. Four-step modeling framework.** (1) Choose the model form. (2) Choose a metric. (3) Estimate coefficients on training data. (4) Evaluate on test data. Linear regression uses MSE for both fitting and evaluation. Logistic regression fits by cross-entropy and evaluates by MCR/precision/recall. *Absent from the handout.*
2. **MISSING. Data and EDA for a classifier.**
   ```r
   library(openintro)
   email
   ```
   `spam` is coded 0/1. A normalized stacked bar chart of `spam` by `winner` shows about 30% vs. 10% spam. Overlaid density plots of `num_char` are unreadable because of right skew, so plot $\log$(`num_char`). *Absent from the handout.*
3. **MISSING. Single-feature threshold classifiers and why they fail.** "Contains winner → spam" and "$\log$ chars $<1.2$ → spam" both misclassify heavily because spam is the rarer class. Equal-area density plots hide the class sizes. *Absent from the handout.*
4. **MISSING. Linear Probability Model.** Step 1: $h(\mathbf X)\equiv b_0+b_1X_1+\cdots+b_qX_q$. Step 2: fit by OLS. Step 3: clip \[ \hat p(\mathbf X)=\begin{cases}0&\hat h<0\\ \hat h&0\le\hat h\le1\\ 1&\hat h>1\end{cases} \] Step 4: $\hat Y=1$ iff $\hat p\ge0.5$. Its problems: raw predictions fall outside $[0,1]$, the clipping is abrupt, and it is sensitive to outliers. *Absent from the handout.*
5. **PARTIAL. Logistic (sigmoid) function and its values.** \[ f_\sigma(t)\equiv\frac{1}{1+e^{-t}} \] It approaches 1 as $t\to\infty$ and 0 as $t\to-\infty$. $f(0)=1/2$, $f(-1)\approx0.27$, $f(1)\approx0.73$. *The handout uses the formula but never names "sigmoid" or gives these reference values.*
6. **MISSING. Cross-entropy loss.** \[ H \equiv -\frac{1}{n}\sum_{i=1}^n\big[Y_i\log p(\mathbf X_i)+(1-Y_i)\log(1-p(\mathbf X_i))\big] \] It is minimized numerically (gradient descent, Nelder–Mead) because there is no closed form. $H$ near 0 means good probability estimates. Logistic regression does **not** minimize MSE. *Absent from the handout.*
7. **PARTIAL. Confusion-matrix layout.** Rows $\hat Y=0,1$; columns $Y=0,1$; cells $\begin{smallmatrix}TN&FN\\FP&TP\end{smallmatrix}$. A prediction of 1 is a "positive" and of 0 a "negative". *The handout names TP/FP/FN/TN but shows no matrix and no orientation.*
8. **PARTIAL. Metrics as estimated probabilities.** \[ \mathrm{MCR}\equiv\hat P(\hat Y\neq Y)=\frac{FP+FN}{n},\ n=FP+TP+TN+FN;\quad \text{Precision}\equiv\hat P(Y=1\mid\hat Y=1);\quad \text{Recall}\equiv\hat P(\hat Y=1\mid Y=1) \] The notes call it the misclassification rate, MCR. *The handout gives the count formulas without the conditional-probability reading or the name MCR.*
9. **PARTIAL. The precision/recall "cheats".** Never predicting positive makes FP $=0$ (precision undefined, effectively 1). Predicting everything positive makes FN $=0$, so recall $=1$. Always report both, just as $\alpha$ is paired with power and confidence level with interval width. *The handout has only the all-negative/recall-0 case.*
10. **MISSING. Worked type: reconstructing a confusion matrix from partial counts.** With $n=200$, 25 truly positive, 20 of them flagged, and 166 healthy flagged negative: FN $=5$, FP $=175-166=9$, MCR $=14/200=0.07$, precision $=20/29\approx0.690$, recall $=0.8$. *Absent from the handout.*

## 10. Defining Causation (5-causation/01)

1. **PARTIAL. Counterfactual.** A hypothetical universe in which an event that happened did not happen, or vice versa. *The handout mentions "the counterfactual" in parentheses only.*
2. **MISSING. Conditional-counterfactual definition of causation between events.** $A$ causes $B$ if, in a world where $A$ did not happen, $B$ would not happen either (Thucydides' earthquake and tsunami; Hume). Worked checks: aspirin and headache; Berkeley degree and job. *Absent from the handout.*
3. **PARTIAL. Causation between variables, with the course's notation.** Treatment variable $D$ causes outcome variable $Y$ if, in a counterfactual world where $D$ differs, $Y$ differs. $D$ can be binary or continuous (study minutes 23/33/54 give B+/A/A−). *The handout's causal-claim definition uses $X$ for the treatment, and its causation section uses $X$ for the treatment in the observational-study conditions and the DAG; the notes use $D$ throughout.*
4. **PARTIAL. General potential outcomes $Y(d)$.** $Y(d)$ is the value of $Y$ in the world where $D=d$; for binary $D$, $Y(0)\equiv Y_c$ and $Y(1)\equiv Y_t$. *The handout gives only the binary notation.*
5. **MISSING. Individual treatment effect.** \[ \mathrm{ITE}\equiv Y(1)-Y(0)\ \text{ or }\ Y_t-Y_c \] *The handout averages individual differences but never names or defines the ITE.*
6. **PARTIAL. ATE as a population expectation.** \[ \mathrm{ATE}\equiv E(Y_t-Y_c) \] Estimating it is again a generalization problem: build a CI for the ATE or test $H_0:\mathrm{ATE}=0$. *The handout uses the finite-population average $\frac1n\sum$ and never links the ATE to a CI or test.*
7. **MISSING. Individual-level vs. population-level causal claims.** "Cal would raise Evelyn's salary" is an individual predictive causal claim. "Cal raises expected salary" is a population causal generalization. The population effect may not apply to a given person (allergy example). *Absent from the handout.*
8. **PARTIAL. Difference in sample means, with its formula and R pattern.** \[ \bar{Y}_{D=1}-\bar{Y}_{D=0} \equiv \frac{1}{n_t}\sum_{D_i=1}Y_i-\frac{1}{n_c}\sum_{D_i=0}Y_i \] It is computed with `group_by(D)` + `summarize(mean(Y))` (e.g. $122500.0-115333.3=7166.667$). Computing the ATE from a potential-outcomes table uses mutate, select, then summarize. *The handout uses $\bar y_t-\bar y_c$ without the $n_t,n_c$ formula or the dplyr computation.*

## 11. Randomized Experiments (5-causation/02)

1. **PARTIAL. Formal confounding problem.** If the potential outcomes are imbalanced between the treated and control populations, then \[ \mathrm{ATE}\neq E(Y\mid D=1)-E(Y\mid D=0), \] so $\bar Y_{D=1}-\bar Y_{D=0}$ is a bad estimator ("correlation isn't causation"). *The handout describes the idea but never states this inequality.*
2. **PARTIAL. "Self-selection bias" as a form of confounding.** *The handout describes students choosing to attend but does not use the term.*
3. **MISSING. Worked type: true ATE vs. naive difference from a potential-outcomes table.** \[ \mathrm{ATE}=\tfrac14\big((73-77)+(60-64)+(80-95)+(69-70)\big)\%=-6\%,\qquad E(Y\mid D=1)-E(Y\mid D=0)=76.5\%-67\%=+9.5\% \] *Absent from the handout.*
4. **MISSING. Three distinct quantities.** $E(Y_t)$ is unknowable twice (population and counterfactual). $E(Y\mid D=1)$ is unknowable once (population). $\bar Y_{D=1}=\frac1{n_t}\sum_{D_i=1}Y_i$ is observable. $\bar Y_{D=1}$ estimates $E(Y\mid D=1)$ but estimates $E(Y_t)$ only if $E(Y\mid D=1)=E(Y_t)$. *Absent from the handout.*
5. **PARTIAL. Random assignment as Bernoulli($p$).** Each unit gets a random 0/1 with a fixed probability $p$ of 1, and $p$ need not be $1/2$ (MythBusters yawning, $p\approx2/3$). The result is $\mathrm{ATE}=E(Y\mid D=1)-E(Y\mid D=0)$ and $\widehat{\mathrm{ATE}}=\bar Y_{D=1}-\bar Y_{D=0}$ is unbiased. *The handout proves unbiasedness only for complete randomization ($m$ of $n$).*
6. **MISSING. Non-random assignment schemes that confound.** Morning sections get the PDF and afternoon sections the website; or instructors choose the format. *Absent from the handout.*
7. **PARTIAL. Balance only on average; chance imbalance shrinks with $n$.** With 4 students, both early risers can easily land in one group; with 800 (400 early risers) that is very unlikely. *The handout says only "differ by chance".*
8. **MISSING. Control and treatment protocols.** The choice of control defines the question (no reading? reading aloud? webpage?). Protocols must represent real-world use, or the conclusions are useless. *Absent from the handout.*
9. **MISSING. Blinding, placebo, placebo effect.**
   - Single-blind: subjects do not know their group.
   - Placebo: a fake treatment such as a sugar pill. It may be unethical, in which case controls get the standard of care.
   - Placebo effect: a slight but real improvement from receiving a placebo.
   - Double-blind: subjects and the researchers who interact with them are both unaware, because doctors can treat known-treated patients differently.
   - Blinding keeps conditions representative of real life.

   *The handout mentions "blinding" once, without definitions.*
10. **MISSING. Randomized-experiment flow.** (1) Pose the causal question and identify $Y$, $D$. (2) Make the protocols realistic. (3) Draw a representative sample. (4) Randomize (not necessarily 50/50). (5) Run the experiment. (6) Do a generalization analysis: $\widehat{\mathrm{ATE}}$ with a CI, or test $H_0:\mathrm{ATE}=0$ using $T=\bar Y_{D=1}-\bar Y_{D=0}$. *Absent from the handout.*
11. **PARTIAL. Covariate balance definition.** \[ X\ \text{independent of}\ D,\quad\text{or more simply}\quad E(X\mid D=1)=E(X\mid D=0) \] Otherwise $X$ is imbalanced. Fact: in a randomized experiment, all valid covariates are balanced on average. *The handout checks balance with the SMD but never defines balance.*
12. **PARTIAL. SMD properties.** The SMD is unit-free (a ratio of two quantities in the units of $X$), with pooled SD $\sqrt{\frac12 s^2_{X,D=1}+\frac12 s^2_{X,D=0}}$ and $s$ the sample SDs. Worked example: GPA $3.55-3.28=0.27$, pooled SD $0.41$, $\mathrm{SMD}=0.66$. *The handout has the formula but not the unitless point or the worked example. The notes give no 0.1 cutoff.*
13. **MISSING. Love plot.** A plot of the SMDs of all covariates on a common x-axis, showing which differ most and in which direction. *The handout's figure panel (b) is one but never names it.*
14. **MISSING (and the handout contradicts the notes). Covariate balance test.** Test $H_0: X$ independent of $D$ using $T=\bar X_{D=1}-\bar X_{D=0}$, and *hope not to reject* (GPA $p=0.396$, so balanced). The test catches assignment mistakes, such as accidentally sorting on GPA instead of randomly, so check balance before running the experiment. *The handout says "Two-sample p-values are not a balance check" and repeats this in P14(b) and the bootstrap-camp example. That is a matching-literature point and conflicts with what this course teaches for experiments.*

## 12. Matching (5-causation/03)

1. **MISSING. Why randomization may be unavailable.** Infeasibility (e.g. randomizing citizens' tax levels) or unethicality (withholding a medicine). *Absent from the handout.*
2. **PARTIAL. Confounder defined through potential outcomes.** A covariate $X$ associated both with the potential outcomes $(Y_c,Y_t)$ and with the treatment assignment $D$. Example: wealth confounds wine drinking → heart health. *The handout defines it as "affects both the treatment and the outcome", without potential outcomes.*
3. **PARTIAL. Within an $X$-group, treatment is unrelated to the potential outcomes.** Each $X$-group is a small randomized experiment. *The handout states $(Y(0),Y(1))\perp X\mid Z$ in different notation, with $X$ as the treatment, and without this intuition.*
4. **MISSING. "Observing all confounders solves confounding" (stratification estimator).** Group by $X$. Within each group, set \[ D=1\Rightarrow Y^\ast_t=Y,\ Y^\ast_c=E(Y\mid D=0,X);\qquad D=0\Rightarrow Y^\ast_t=E(Y\mid D=1,X),\ Y^\ast_c=Y, \] then $\mathrm{ATE}=E(Y^\ast_t-Y^\ast_c)$. The worked example recovers $-8.75\%$ while the naive difference is $+0.5\%$. *Absent from the handout. Its Simpson's-paradox section compares within strata but never builds this estimator.*
5. **PARTIAL. "Non-empirical claim".** Data cannot prove that all confounders were observed: the claim must be argued for and agreed on. Missed confounders may be hard to measure (disability status) or hard to define (enthusiasm). *The handout says only that the groups "can still differ in unmeasured ways".*
6. **PARTIAL. Matching definition and notation.** For each observation, predict its missing potential outcome from the actual outcomes of the most similar observation(s) in the opposite group: $\hat Y_{i,t},\hat Y_{i,c}$. *The handout describes 1-to-1 pairing only.*
7. **MISSING. Exact matching.** For a control: $\hat Y_{i,t}=\bar Y_{D=1,X=X_i}$, $\hat Y_{i,c}=Y_i$. For a treated unit: $\hat Y_{i,t}=Y_i$, $\hat Y_{i,c}=\bar Y_{D=0,X=X_i}$. Then \[ \widehat{\mathrm{ATE}}=\frac1n\sum_{i=1}^n(\hat Y_{i,t}-\hat Y_{i,c}). \] Worked example: $\approx-6.67\%$ vs. naive $-2.08\%$ (true $-8.75\%$). Exact matching fails when some unit has no exact match. *Absent from the handout.*
8. **MISSING. Scaled Euclidean distance.** \[ Z_{ik}=\frac{X_{ik}}{s_{X_k}},\qquad d_{ij}=\sqrt{\sum_{k=1}^{q}(Z_{ik}-Z_{jk})^2} \] Worked example: (34 y, 179 cm, \$110k) vs. (28 y, 186 cm, \$85k) with $s=(3.76, 16.77, 37822)$ gives $d\approx1.77$. Scaling removes units, so years and centimeters become comparable. *Absent from the handout.*
9. **MISSING. Variables never used in the distance.** The distance must not use $Y$, $D$, or any post-treatment variable. *Absent from the handout.*
10. **PARTIAL (and it conflicts with the notes). Nearest-neighbor matching as the notes define it.** Every unit, treated **and** control, gets its single nearest opposite-group neighbor: $\hat Y_{i,c}=Y_{j_{\text{nearest}}}$ (treated) or $\hat Y_{i,t}=Y_{j_{\text{nearest}}}$ (control), and $\widehat{\mathrm{ATE}}=\frac1n\sum(\hat Y_{i,t}-\hat Y_{i,c})$. Worked example: $\approx+4.17\%$. Matches may be reused. *The handout teaches only 1-to-1 matching of treated units without replacement, estimating the ATT. It never presents the notes' ATE-over-all-units version with reuse.*
11. **MISSING. Consequences of reuse, plus ties and data quality.** One unit can be the match for many and gets extra weight, so a few key observations drive the estimate and make it unstable (a measurement error there skews everything). With a categorical $X$, ties are broken at random. Garbage in, garbage out. *Absent from the handout.*

---

## Counts (missing or partial items)

| Page | Items |
|---|---|
| 07 From samples to populations | 16 |
| 08 Confidence intervals | 17 |
| 09 Bootstrapping | 10 |
| 10 Hypothesis tests | 12 |
| 11 Hypothesis tests II | 6 |
| 12 Wrong by design | 12 |
| 4-01 Method of least squares | 10 |
| 4-02 Improving predictions / overfitting | 12 |
| 4-05 Logistic regression | 10 |
| 5-01 Defining causality | 8 |
| 5-02 Experiments | 14 |
| 5-03 Matching | 11 |
| **Total** | **138** |
