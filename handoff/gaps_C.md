# Stat 20 final review: coverage gaps (audit C)

Handout audited: `semesters/2026-fall/stat20/handouts/final-review/handout.tex` (read in full).
Sources: the Fall 2025 and Spring 2026 finals and keys (stat20.berkeley.edu/fall-2026/extras/standalone/), and the 15 extra-practice pages listed in Part 2. All source content is paraphrased.

Verdicts: **yes** = the handout states the skill and its formulas/code; **partial** = some of it is there; **no** = absent.
Terms that do not appear in the handout at all (grep): `geom_smooth`, `geom_line`, `facet_wrap`, `geom_histogram`, `geom_density`, `geom_col`, `geom_violin`, `geom_jitter`, `labs(title=)`, "selection bias", "complement", "RMSE", "Bernoulli", "Poisson", "Uniform", `%in%`, `!=`, `na.rm`, `ifelse`, `rep(`, `factor(`, `class(`, "law of large numbers", "unit of observation", "Love plot", "Euclidean", "individual treatment effect", "multiplication rule", "parallel lines", "confidence level".

---

## 1. Past finals, question by question

### Fall 2025 final (Version A)

| Q | Topic | Skill needed (key's method) | Covered? | What is missing |
|---|---|---|---|---|
| 1 | Plot choice | Numerical `length` + one other variable: box, violin (vs. categorical), scatter (vs. numerical); not a normalized stacked bar | yes | — |
| 2 | dplyr verb order | Pick pipelines giving cargo ships, columns `affiliation, length`, sorted descending. `filter` and `arrange` commute; `select` before `filter(type == ...)` drops `type` (error); `select` fixes column order; `arrange(length)` is ascending | partial | Handout states "select drops columns a later filter needs" and `desc()`. Missing: (a) **row verbs `filter`/`arrange` can be swapped without changing the result**; (b) **`select(a, b)` returns columns in that order**, so `select(length, affiliation)` gives the wrong column order. |
| 3 | Grouped summary of a subset | Mean weight of heavy ships per type: `filter(weight >= 70) |> group_by(type) |> summarize(avg = mean(weight))` and also `group_by(type) |> filter(weight >= 70) |> summarize(...)` | partial | Covered: mutate-without-filter trap. Missing: (a) **`group_by()` before `filter()` is also valid** (filter keeps rows, grouping survives); (b) **`mean(weight >= 70)` returns the proportion of TRUEs** (mean of a logical), not a mean weight; (c) **`df |> mean(weight)` fails**: `mean()` is not a dplyr verb and must sit inside `summarize()`. |
| 4 | Claim type | "proportion of all cargo ships" from a sample is a generalization | yes | — |
| 5 | Proportion types | Numerator 44 can be joint (44/285) or conditional (44/59, 44/236), not marginal | yes | — |
| 6 | Joint proportion | 12/285 | yes | — |
| 7 | Reading a ggplot | Plot has a title, axis labels, points and a fitted line, so `labs`, `geom_point`, `geom_smooth` must have been used; `annotate`/`geom_density` not | partial | Missing: **`geom_smooth(method = "lm")`** (adds a fitted line), **`labs(title = "...", x = "...", y = "...")`** for titles, what **`annotate()`** draws (text/shapes at fixed coordinates, no data mapping), **`geom_density()`** (one numerical variable), and the method "infer each layer from a visible feature of the plot". |
| 8 | Aesthetic mappings | Mapped: weight (x), impulse (y). Affiliation only filtered (title text), so not mapped | partial | Handout lists aesthetics `x, y, color, shape`. Missing: **a variable is mapped only if it sets a position, color, fill, shape or size (an axis or a legend); a variable used only in `filter()` or named in a title is not mapped.** |
| 9 | lm with a categorical predictor | `impulse ~ weight + type`: baseline cargo; each type shifts the intercept (parallel lines, common slope); slope read "given same type"; cargo vs cruiser = +20.8; fighter vs cruiser = 3.3 − (−20.8) = 24.1, not 3.3; intercept = predicted impulse of a **cargo** ship at weight 0 | partial | Covered: k−1 indicators, baseline, slope with category held fixed. Missing: (a) **parallel-lines picture**: $\hat y = (b_0 + b_j) + b_1 x$ for level $j$, one line per level ($k$ lines), same slope; (b) **difference between two non-baseline levels $= b_j - b_k$** (only appears in practice P2, never stated); (c) **the intercept is the prediction for the baseline level at $x=0$**, not for "any" unit. |
| FR1 | Residual | $\hat y = 750 - 2(100) - 10(0) = 550$; residual $= 500 - 550 = -50$ | yes | (Minor: never says a logical predictor prints as `transTRUE` with FALSE as baseline.) |
| 10 | Bounds on $P(A\cap B)$ | min $= \max(0, P(A)+P(B)-1) = 0.3$ | yes | — |
| 11 | Bounds | max $= \min(P(A),P(B)) = 0.5$ ($B \subseteq A$) | yes | — |
| 12 | Independence with dice | Sum even vs. at least one 6: $P(A\cap B) = 5/36$ vs $P(A)P(B) = \tfrac12\cdot\tfrac{11}{36}$; options also ask about $A^c,B$ and $A, B^c$ | partial | Missing: **independence passes to complements**: $A \perp B \iff A^c \perp B \iff A \perp B^c$ (proof: $P(A^c\cap B) = P(B) - P(A\cap B)$). Also the counting $P(\text{at least one }6) = 1 - (5/6)^2 = 11/36$ via the complement rule (complement rule never stated). |
| 13 | Conditional probability by counting | $P(D \mid C)$: given all three dice odd (27 equally likely outcomes), max = 5 in $27 - 8 = 19$, so $19/27$ | partial | Practice P4(b) is similar. Missing: **definition $P(A\mid B) = P(A\cap B)/P(B)$ = counting inside the reduced outcome space $B$**, and the **"max equals $k$" trick: $\#\{\max = k\} = \#\{\text{all} \le k\} - \#\{\text{all} \le k-1\}$** ($3^3 - 2^3$). |
| FR2 | Simulating a dice sum | `sum(sample(x = 1:6, size = 3, replace = TRUE))`; `sample(3:18, 1)` wrong (sums not equally likely) | yes | — |
| 14 | Hypergeometric | $N=30, G=18, n=10$ | yes | — |
| 15 | Binomial pmf | $\binom81(1/5)(4/5)^7$ | yes | — |
| 16 | Shift/scale | $E(3X-2)=10$, $\mathrm{Var}=36$ | yes | — |
| 17 | CDF point mass | No jump at 1, so $P(X=1)=0$ | yes | — |
| 18 | $E(X)$ from CDF | $(-2)(0.2)+0(0.3)+2(0.3)+3(0.2)=0.8$ | yes | — |
| 19 | Methods for a CI | Bootstrap and CLT normal approximation; not permutation (that is a test) or logistic regression | yes | — |
| 20 | Normal approximation | $\mathrm{SE} = 160/\sqrt{400} = 8$; 1091 is 2 SE below 1107, so about 2.5% | partial | Handout computes SE = 8 and says "two SE below is 1091" but never gives the percent. Missing: **the 68–95–99.7 rule and its tails**: within 1/2/3 SE ≈ 68%/95%/99.7%; one tail beyond 1 SE ≈ 16%, beyond 2 SE ≈ 2.5%, beyond 3 SE ≈ 0.15%; `pnorm(-2)` ≈ 0.023. |
| 21 | Bias vocabulary | Data cover only polluted years: **selection bias** (vs sampling variability, measurement variability, nonresponse bias, measurement bias) | partial | Handout describes a frame that leaves out groups, nonresponse, and measurement bias, but never names **selection bias** and never defines **measurement variability** or **sampling variability** as named terms. Needs the full taxonomy: selection (who can be sampled), nonresponse (who answers), measurement bias (systematic error in the recorded value), measurement variability (random error in the recorded value), sampling variability (chance differences between random samples). |
| 22 | Precision vs $n$ | SE ∝ $1/\sqrt n$, so ×4 precision needs $16n$ | yes | — |
| 23 | CI width | Higher confidence level makes the interval wider; fewer bootstrap reps do not; larger $n$ narrows | partial | Missing explicit statement: **width $= 2 z^* \cdot \mathrm{SE}$; raising the level (90% → 95% → 99%, $z^* = 1.645, 1.96, 2.576$) widens the interval.** |
| 24 | Null hypothesis | $H_0: p = 0.5$ (parameter, not $\hat p$) | yes | — |
| 25 | Null box models | Valid: 60 cards half "focused" with replacement; 2-card box drawn 60 times; fair coin 60 flips. Invalid: box with 28/60 focused (that is the data, a bootstrap); 60 cards drawn 60 times without replacement (always 30) | partial | Handout gives the null box for $p=0.99$. Missing the two traps: **a box built from the observed proportion simulates the data, not $H_0$**; **drawing all $N$ tickets without replacement from an $N$-ticket box gives the same count every time (no variability).** Also: any box with the right proportion works (2 tickets ≡ 60 tickets). |
| 26 | Two-sided $p$ by hand | `summarize(null_dist, p = 2*mean(stat <= obs_stat))` | yes | — |
| 27 | Raising $\alpha$ | Power ↑, Type I ↑; curves do not move; $p$ unchanged | yes | — |
| 28 | Bootstrap resamples | Same $n$, rows kept intact, only original rows | yes | — |
| 29 | Centers | Bootstrap centered at $\bar x = 16$; null at 10 | yes | — |
| 30 | Percentile CI | 2.5% and 97.5% quantiles | yes | — |
| 31 | CI interpretation | Repeated-sampling coverage | yes | — |
| 32 | Decision | Reject because the statistic is unlikely under $H_0$ ($p = 0.018 < 0.05$) | yes | — |
| 33 | Type I in context | Conclude $\mu > 10$ when $\mu = 10$ | yes | — |
| 34 | Type II in context | Fail to conclude $\mu > 10$ when $\mu > 10$ | yes | — |
| 35 | Before–after estimate | $(3500+2500)/2 - (1500+2500)/2 = 1000$, dropping $t=0$ | yes | — |
| 36 | Study type | Observational | yes | — |
| 37 | Counterfactual claim | "Because you retired I became more successful" ≡ "I would not have become more successful had you not retired" (not the converse "because you didn't…, I haven't…") | partial | Handout mentions the counterfactual once. Missing: **the counterfactual definition of causation as a stated rule** ("$D$ caused $Y$" means: in the world where $D$ did not happen and all else is the same, $Y$ would not have happened) and the trap of confusing it with the converse/inverse statement. |
| 38 | Correlation sign | $r = -0.45$: younger fans more enthusiastic; not causal | partial | Handout defines $r \in [-1,1]$ as strength and direction only. Missing: **negative $r$ means larger $x$ goes with smaller $y$ on average**, a significant $r$ is still only association, and $r$ measures only linear association. |
| 39 | Study type | Observational | yes | — |
| 40 | Confounders | Gender and age (pre-treatment, affect both venue and enthusiasm); venue is the treatment, enthusiasm the outcome | yes | — |
| FR3 | SMD | $(200-20)/\sqrt{(10^2+40^2)/2}$ | yes | — |
| 41–43 | Regression vs classification | Category target → classification; number → regression | yes | — |
| FR4 | lm code | `m1 <- lm(price ~ surface + bedrooms + dist_to_transport, data = bay_housing)` | yes | — |
| 44 | What lowers training RSS | Polynomial terms, more variables; not more data (RSS is a sum over rows), not dropping the intercept | partial | Missing: **adding terms to a model can never raise its training RSS/MSE** (the smaller model is a special case: set the new coefficients to 0); **RSS $=\sum$ over rows, so it grows with $n$**; **dropping the intercept restricts the fit, so training RSS cannot fall.** |
| 45 | Units | RSS needs context/units; $R^2$ unit-free and comparable; Paris coefficient differs because of m² and EUR | yes | — |
| 46 | Training RSS of poly(12) | Nested, so degree 12 has the lowest training RSS | yes | — |
| 47 | Overfitting | Lower train, higher test → m2 | yes | — |
| FR5 | Logistic probability | $1/(1+e^{-(-0.318 + 1.5573\cdot 0 + 0.01324\cdot 8)})$ | yes | — |
| 48 | Decision | $\hat p = 0.63 > 0.5$ → predicts pass | yes | — |

### Spring 2026 final (Version A)

| Q | Topic | Skill needed (key's method) | Covered? | What is missing |
|---|---|---|---|---|
| 1 | Grouped summary of a subset | `filter(height <= 73) |> group_by(position) |> summarize(avg = mean(weight))`, or `group_by` first then `filter`; no-group version, `mean(height <= 73)`, and `|> mean(weight)` are wrong | partial | Same gaps as Fall Q3: group_by-then-filter valid; mean of a logical = proportion; `mean()` cannot be piped a data frame. |
| 2 | Geoms for categorical x, numerical y | `geom_boxplot()` and `geom_point()` work; `geom_bar()` counts one variable; `geom_col()` would sum weights; `geom_density()` is one numerical variable | partial | Missing: **`geom_bar()` vs `geom_col()`** (`geom_bar` counts rows of one variable; `geom_col` draws a given `y` height, summing if several rows share an $x$); **`geom_point()` with a categorical $x$ is a valid strip plot**; **`geom_density()`/`geom_histogram()` are one-numerical-variable plots.** |
| 3 | Claim type | Prediction: new 82-inch player's salary | yes | — |
| 4 | Proportion types | Numerator 4: joint and conditional | yes | — |
| 5 | Conditional proportion | "Of the shooting guards": $6/23$ | yes | — |
| 6 | Normalized bar segments | Conditional proportions | yes | — |
| 7 | Functions behind a plot | Subset of positions → `filter()`; points, fitted line, title → `geom_point()`, `geom_smooth()`, `labs()` | partial | Missing `geom_smooth(method = "lm")`, `labs(title = )`, `annotate()`, and the method "every visible feature (subset, layer, title, legend) needs a function; nothing else is required". |
| 8 | Aesthetic mappings | position (color legend), weight, height | partial | Missing: **a legend means a mapped variable** (`aes(color = position)`); filtered or title-only variables are not mapped. |
| 9 | lm with 5-level category | `height ~ weight + position`: 5 parallel lines (not 4); slope 0.03326 "controlling for position"; intercept is for the **center** baseline at weight 0 (not "any player"); point guard vs center = −6.41 | partial | Same as Fall Q9: **$k$ levels → $k$ parallel lines**, $\hat y = (b_0 + b_j) + b_1 x$; intercept = baseline level at $x=0$; association language ("associated with") vs "expected to result in". |
| SA1 | Fill-in pipeline | `nba |> filter(position == "center") |> arrange(desc(salary)) |> slice(1:3) |> select(player, team, salary)` | yes | — |
| 10 | Monotonicity of probability | $C \subseteq A \subseteq B$, so $P(C) \le P(A) \le P(B)$; bet on $B$ | partial | Handout uses $A\cap B \subseteq A$ for the upper bound only. Missing: **if $A \subseteq B$ then $P(A) \le P(B)$; hence $P(A\cap B) \le P(A) \le P(A\cup B)$** (the "Linda"/conjunction trap). |
| 11 | Independent events | $(1/6)(1/6) = 1/36$ | yes | — |
| 12 | Binomial range | 80 students, $p=5/6$: $P(X \ge 3) \approx 1$ | yes | — |
| 13 | Exact R functions | `dbinom` (sum) or `pbinom`: `1 - pbinom(2, 80, 5/6)`; `rbinom` simulates | yes | — |
| 14 | $E(T)$ with a constant | $3 + 80(5/6) \approx 69.7$ | yes | — |
| 15 | $\mathrm{SD}(T)$ | $\sqrt{80\cdot\tfrac56\cdot\tfrac16} \approx 3.3$ (constant adds no spread) | yes | — |
| 16 | Cumulative proportion simulation | Plausible path stays in $[0,1]$, settles toward $5/6$, wiggles less over time | no | Missing: **cumulative proportion $\hat p_k = (\text{successes in first }k)/k$ lies in $[0,1]$ and settles near $p$ as $k$ grows (law of large numbers); its step size shrinks like $1/k$.** R pattern: `cumsum(x) / seq_along(x)`. |
| SA2 | Recreate a faceted line plot | `ggplot(df, aes(x = day, y = value_1)) + geom_line() + facet_wrap(~ simulation) + labs(x = "Class Day", y = "Cumulative Proportion")` | no | Missing **`geom_line()`**, **`facet_wrap(~ var)`** (one panel per level), reading which column feeds `y` from a data excerpt. |
| 17 | ME vs independent with cards | 10-card deck (5 values × 2 suits), 3 dealt: two 1s forces one of each suit, so A and C are mutually exclusive; ME with positive probabilities ⇒ dependent | yes | — |
| 18 | Hypergeometric recognition | Cam takes 4 of 12 questions without replacement | yes | — |
| 19 | Sequential vs counting | $P(\text{both hard}) = \tfrac{4}{12}\cdot\tfrac{3}{11} = \binom{10}{2}/\binom{12}{4} = 1/11$ | partial | Hypergeometric pmf is there. Missing: **multiplication rule $P(A\cap B) = P(A)\,P(B\mid A)$** and the "seats" view: the 2 hard questions land in Cam's 4 of 12 slots with probability $\tfrac4{12}\cdot\tfrac3{11}$; both routes agree. |
| 20 | Two-stage hypergeometric | $\dfrac{\binom21\binom{10}3}{\binom{12}4}\cdot\dfrac{\binom11\binom73}{\binom84}$ | partial | Missing: **chained conditional probabilities: after Cam's draw, the second student draws from the remaining box** (8 questions, 1 hard), and multiply (multiplication rule). |
| 21 | Geometric (failures) | Videos before first like: geometric, not in the list | yes | — |
| 22 | Sample shape | Skewed left, like the population | yes | — |
| 23 | Sampling distribution | Symmetric (CLT) | yes | — |
| 24 | Bootstrap scatter | Valid resample has $n=10$ points, all from the original | yes | — |
| 25 | CI center | $\bar x = 221$ | yes | — |
| 26 | CI margin | $1.96\cdot 70/\sqrt{500}$ (not the proportion SE) | partial | Handout has SE $s/\sqrt n$ and `qnorm(0.975)` ≈ 1.96 but never writes the interval. Missing: **$\bar x \pm 1.96\, s/\sqrt n$** for a mean and **$\hat p \pm 1.96\sqrt{\hat p(1-\hat p)/n}$** for a proportion, and choosing between them by the parameter asked for. |
| 27 | CI interpretation | None correct: "average mass of chicks **in the sample**" is wrong (CI is for the population mean) | partial | Handout covers "95% of individuals" and "95% chance". Missing trap: **a CI is never about the sample mean** (that is known exactly), and "95% confident that a random chick…" is about individuals. |
| 28 | Null for two groups | All Adelie mean = all Chinstrap mean | yes | — |
| 29 | Null box | None valid (C uses $p$ for "Fake" = 0.99; B without replacement) | yes | — |
| 30 | Which error, how | Wearing fake shoes believed authentic = Type II; increase $\alpha$ | yes | — |
| 31 | $p$-value in context | $P(\le 18 \text{ authentic} \mid p = 0.99) = 0.06$ | yes | — |
| 32 | Small $p$ | Evidence for $H_A$ | yes | — |
| SA3 | Three polling biases | Selection (contact lists miss voters), nonresponse (decline), measurement (hide/misreport); all push Trump's share down | partial | Handout names nonresponse and measurement bias and describes frame problems. Missing the term **selection bias** and a worked "direction of bias" paragraph (which way each bias moves the estimate and why). |
| 33 | Study type | Observational | yes | — |
| 34 | Best match | Row 6: same day (Friday) and season (Summer) | yes | (Handout uses nearest-neighbour on numerical covariates; exact matching on categorical covariates is implied, not shown.) |
| 35 | Rows after matching | 10 pairs → 20 rows | yes | — |
| SA4 | Why not certain | Unmeasured confounders (holidays, weather, travel); no random assignment | yes | — |
| 36–39 | Coefficient counts | 2; 4; 4; 4 (`unisex` + `poly(darkness, 2)`) | yes | — |
| 40 | Prediction with baseline | Adults baseline: $230 - 15(2) = 200$; variables not in the model are ignored | yes | — |
| 41 | RSS | $4 + 16 + 1 = 21$ | yes | — |
| 42 | TSS | $169 + 9 + 100 = 278$ | yes | — |
| 43 | $R^2$ | $1 - 1000/4000 = 0.75$ | yes | — |
| 44 | Overfitting scenarios | Train 25, test 200 (either model) | yes | — |
| SA5 | Logistic expression | $1/(1+e^{-(-10 - 1(3) + 0.2(8))}) = 1/(1+e^{11.4})$ | yes | — |

**Past-final questions not fully covered: 27** (Fall 2025: Q2, Q3, Q7, Q8, Q9, Q12, Q13, Q20, Q21, Q23, Q25, Q37, Q38, Q44 = 14; Spring 2026: Q1, Q2, Q7, Q8, Q9, Q10, Q16, SA2, Q19, Q20, Q26, Q27, SA3 = 13).

---

## 2. Extra-practice pages: items missing (M) or partial (P) in the handout

Numbered E1, E2, … for reference.

### types-of-claims.html
- **E1 (P)** Claim type is read from the wording and from whether the data are the whole population: a statement about data that already cover every unit (all meals last Friday; every California school in 2025) is a **summary**; "Among 2,000 adults surveyed, 61%…" is a summary, while "61% of adults…" from the same survey is a **generalization**. Some claims have a second defensible type (a forecast from a poll: prediction + generalization; an RCT claim meant beyond the subjects: causal + generalization).
- **E2 (P)** A claim's type does not depend on whether the evidence supports it: "lowering the speed limit reduced crashes" (before/after data) and "planting trees would lower temperatures" (observational association) are still causal claims; the cue words are "reduced", "would", "causes", "improves".

### data-types-data-frames.html
- **E3 (M)** **Unit of observation** = what one row represents; rows = units, columns = variables, cells = one value of one variable for one unit. Repeated measures change the unit (CO2 data: one row = one plant at one concentration, 12 plants × 7 rows; bar heights then count rows, not plants — from summarization_code.html).
- **E4 (M)** **A contingency (aggregate) table is not a data frame**: its cells are counts. Converting back gives one row per unit (12 green-morning sightings → 12 rows `color = green, time_of_day = morning`).
- **E5 (P)** Edge cases of the variable taxonomy: ordinal labels ("poor"…"excellent", letter grades, shirt sizes, trail difficulty) cannot be averaged without a coding choice about spacing; birth month (ordinal or nominal), commute minutes recorded as integers (continuous underlying vs discrete recorded) and `year_in_school` (ordinal as labels, discrete as semesters completed) are defensible either way if justified; "numerical" means the magnitude is meaningful, not "written with digits" (ZIP, phone, jersey numbers).

### coding-basics.html
- **E6 (M)** Arithmetic: precedence (`4 + 7 * 2` = 18; `(4 + 7) * 2` = 22; `2 ^ 3 + 1` = 9); `log(100)` is natural log; `log10(100)`, `log(100, 10)`, `log(16, 2)` = 4.
- **E7 (M)** Assignment `x <- 5`: `x + 3` prints 8 but leaves `x` = 5; an object computed from others does not update when they change (`total` stays 26 after `snack <- 10` until recomputed). Valid names: no leading digit (`2026_budget` invalid), no spaces.
- **E8 (M)** Classes: `class(42)` "numeric", `class("42")` "character", `class(c(TRUE, FALSE))` "logical", `class(c("TRUE","FALSE"))` "character"; `"42" + 8` errors ("non-numeric argument to binary operator"); `c(1, "two", 3)` coerces everything to character; `class()` reports the element type, not "vector".
- **E9 (M)** Vectorization: `sqrt(c(16, 25, 36))` → `4 5 6`; `c(1, 2, 3) * 10` → `10 20 30`; `c(1,2,3) + c(10,20,30)` → `11 22 33`; `length(c("red","blue","green","blue"))` = 4. Function/argument/return value vocabulary.
- **E10 (M)** Data frames: `data.frame(name = c("Milo","Luna","Nori"), age = c(4,2,7), species = c("cat","dog","cat"))` or `data.frame(name, age, species)` from existing vectors; columns of different lengths → error; ordered factor `factor(c(...), levels = c("freshman","sophomore","junior","senior"), ordered = TRUE)`; `levels()`.
- **E11 (M)** What prints: assignment lines print nothing; a bare object name or an unassigned call prints.
- **E12 (M, bonus)** Writing functions: `name <- function(a, b) { ...; return(value) }`, e.g. `spread <- function(x, y, z) { return(max(x, y, z) - min(x, y, z)) }`.

### summarization_code.html
- **E13 (M)** One-variable plots and code: categorical `ggplot(df, aes(x = cat)) + geom_bar()` (or `aes(y = cat)`; NA gets its own bar; an ordered factor keeps its level order); numerical `geom_histogram(binwidth = 2)`, `geom_density()`, `geom_dotplot(binwidth = 1)`; describe **shape (modality, skew), center, spread, unusual values**.
- **E14 (P)** Numerical vs categorical with the category on the y-axis: `aes(x = num, y = cat) + geom_violin()` / `geom_boxplot()`; interpret center, spread, overlap.
- **E15 (P)** Two categorical: `geom_bar(position = "fill") + labs(y = "Proportion")` "conditions on" the x variable; `geom_bar(position = "dodge")` shows side-by-side counts; when every x-group has the same total, dodged and normalized bars give the same conclusion; equal conditional proportions across groups = no association (balanced designs: ToothGrowth, CO2).
- **E16 (M)** `factor()` turns numeric codes into categories for plotting (`factor(dose)`, `factor(cyl)`, `factor(am)`); `labs(fill = "Transmission")` names the legend.
- **E17 (P)** Interpretation caveats: few cases or many NAs in some combinations → cautious conclusions; a non-random collection (32 `mtcars` models) does not generalize.

### data-wrangling.html
- **E18 (P)** Pipe rule: `x |> f(y)` is `f(x, y)`; converting nested calls to pipelines and back (`round(sd(numbers), digits = 2)` ≡ `numbers |> sd() |> round(digits = 2)`); a line ending in `|>` continues onto the next line.
- **E19 (P)** Filter conditions not in the handout: `!=`, `<`, `<=`, `%in%` (`vore %in% c("carni","omni")`), negation `!(color %in% c("D","E","F"))`, and grouping with parentheses `(cut == "Fair" | cut == "Good") & price < 1000`.
- **E20 (P)** `summarize()` with several outputs and other summaries: `n()`, `max()`, `sd()`, `sum()`; `mean(x, na.rm = TRUE)` (NA otherwise); `n()` still counts rows whose other columns are NA; NA forms its own group in `group_by()`. Counting pattern `group_by(vore) |> summarize(n = n()) |> arrange(desc(n))`.
- **E21 (P)** `select()` returns columns in the order listed; `arrange(name)` sorts alphabetically; `mutate(x = x * 60)` overwrites an existing column.
- **E22 (M)** Piping into ggplot: `df |> filter(...) |> mutate(...) |> ggplot(aes(x = year, y = val, color = city)) + geom_line() + labs(x =, y =, color =, title =)`; `|>` between dplyr steps, `+` between ggplot layers; arithmetic allowed inside `aes()` (`y = median_price / 1000`).

### intro-prob.html
- **E23 (M)** Outcome space $\Omega$ and events as sets; equally likely outcomes: $P(A) = |A|/|\Omega|$; ordered outcomes ($HT \ne TH$, 36 ordered pairs for two dice); every specific sequence of 6 fair tosses has probability $(1/2)^6$.
- **E24 (M)** Axioms: $0 \le P(A) \le 1$, $P(\Omega) = 1$ (a "1000%" probability is meaningless).
- **E25 (M)** **Complement rule** $P(A^c) = 1 - P(A)$; "at least one" $= 1 - P(\text{none})$, e.g. $1 - (2/3)^4 = 65/81$; $P(\text{neither } A \text{ nor } B) = 1 - P(A\cup B)$; solving the addition rule for $P(A\cap B) = P(A) + P(B) - P(A\cup B)$.
- **E26 (M)** Tickets vs labels: in box $\{1,2,2,3,4\}$ the tickets are equally likely, the labels are not ($P(2) = 2/5$).
- **E27 (M)** Estimating a probability by simulation: `draws <- sample(box, size = 1000, replace = TRUE); mean(draws == 2)`; empirical proportion vs theoretical probability (7 sixes in 20 rolls is possible).

### box-models.html
- **E28 (M)** 0/1 box: the sum of draws counts the 1s; only the proportion of tickets matters (hearts: $\{1,0,0,0\}$ ≡ 13 ones and 39 zeros).
- **E29 (M)** One-draw boxes must weight outcomes: sum of two dice needs 36 tickets with counts 1,2,3,4,5,6,5,4,3,2,1 for sums 2–12; heads in 3 tosses needs $\{0,1,1,1,2,2,2,3\}$.
- **E30 (M)** Two boxes: list all $3\times 4$ equally likely pairs in a grid; $P(A>B) = 3/12$, $P(A=B) = 3/12$, $P(A<B) = 1 - 1/4 - 1/4 = 1/2$ by complement.
- **E31 (P)** When a box model does not apply: street-corner convenience samples and self-selected surveys (Chegg) do not draw tickets at random; respondents may misreport; a huge biased sample estimates "the wrong thing more precisely".

### mutually-exclusive-vs-independent.html
- **E32 (M)** **Conditional probability** $P(A\mid B) = P(A\cap B)/P(B)$ and the independence check $P(A\mid B) = P(A\mid B^c) = P(A)$.
- **E33 (P)** Two events on the same roll can be independent ("even" and "1 or 2": $P = 1/6 = \tfrac12\cdot\tfrac13$; king and heart: $1/52 = \tfrac1{13}\cdot\tfrac14$).
- **E34 (P)** Without replacement ⇒ dependent: gumballs $P(B\mid A) = 2/9 \ne P(B\mid A^c) = 3/9$; two cards dealt: $P(B\mid A) = 3/51 \ne 4/52$. With replacement ⇒ independent.
- **E35 (P)** Independence from counts: $P(\text{corgi}\mid\text{sweater}) = 6/18 = 20/60$ (independent); 8 am class & coffee: $0.2 \ne 0.3\cdot 0.4$ (dependent).
- **E36 (P)** Union in the two cases: mutually exclusive $P(A\cup B) = P(A) + P(B)$; independent $P(A\cup B) = P(A) + P(B) - P(A)P(B)$ (e.g. $0.3 + 0.5 - 0.15 = 0.65$).

### distributions-parameters-probabilities.html
- **E37 (M)** **Bernoulli$(p)$**: $X\in\{0,1\}$, $P(X=1) = p$ (single trial, two outcomes).
- **E38 (M)** **Discrete Uniform$(n)$**: $P(X=k) = 1/n$, $k = 1,\dots,n$ (pick a box 1–5, wheel 1–24, app 1–500).
- **E39 (P)** Notation $X\sim \mathrm{Bin}(n,p)$, $X \sim \mathrm{HG}(N, G, n)$ with $G$ = count of the thing $X$ counts (chocolate eggs: $G = 10$, not 30); distinguishing the four by "single trial / equally likely labels / independent fixed trials / without replacement".
- **E40 (P)** Writing tail probabilities as sums or complements: $P(X\ge1) = 1 - (7/8)^{16}$; $P(X\ge 2) = 1 - P(0) - P(1)$; $P(X\le1) = P(0) + P(1)$; for HG, $P(X\ge 4) = \frac{\binom{13}4\binom{39}1 + \binom{13}5\binom{39}0}{\binom{52}5}$.

### coding-probability.html
- **E41 (M)** **Poisson$(\lambda)$** functions `dpois(x, lambda)`, `ppois(q, lambda)`, `rpois(n, lambda)` (help desk: `dpois(0, 3)` ≈ 0.0498, `ppois(2, 3)` ≈ 0.423); pmf $P(X=k) = e^{-\lambda}\lambda^k/k!$ (formula not shown on the page; the R calls are).
- **E42 (P)** d/p/r naming for every family; ranges: $P(a \le X \le b)$ = `pbinom(b, n, p) - pbinom(a - 1, n, p)` = `sum(dbinom(a:b, n, p))`; whole pmf at once `dbinom(0:4, 4, 0.5)`; off-by-one trap for $P(X\ge 4)$ = `1 - pbinom(3, ...)`.
- **E43 (P)** `dhyper(x, m, n, k)`: `m` = $G$, `n` = $N - G$ (not $N$, and not our $n$), `k` = draws; bug `dhyper(2, m = 5, n = 15, k = 4)` describes 20 marbles; `rhyper(nn, m, n, k)`; in `rbinom(n, size, prob)` the first argument is the number of simulated values.
- **E44 (M)** Building boxes: `rep("X", 20)`, `c(rep(1, 3), rep(0, 7))`, `rep(c("red","blue"), times = c(3, 2))`; `rep(1:3, times = 2)` → `1 2 3 1 2 3` vs `rep(1:3, each = 2)` → `1 1 2 2 3 3`.
- **E45 (P)** Simulation loop: `replicate(10000, sum(sample(die, size = 12, replace = TRUE) == 6))` then `mean(sixes >= 4)`; `sum(logical)` counts TRUEs; `sample()` defaults to `replace = FALSE` (bulb inspection); net-gain box `c(rep(1, 18), rep(-1, 20))` and `mean(gains > 0)`.
- **E46 (M)** Plotting distributions: empirical `data.frame(x = sims) |> group_by(x) |> summarize(prop = n() / 1000) |> ggplot(aes(x = x, y = prop)) + geom_col()`; pmf `data.frame(x = 0:10) |> mutate(pmf = dbinom(x, 10, 0.3)) |> ggplot(aes(x, pmf)) + geom_col()`; CDF with `geom_step()`; side by side with patchwork `p1 + p2`.

### reading-cdfs.html
- **E47 (M)** Properties of a CDF: starts at 0 on the far left, never decreases, reaches 1 on the far right (graphs that dip, top out at 0.8, or start at 0.2 are invalid).
- **E48 (P)** Reading rules: $P(X\le a) = F(a)$; $P(X<a) = F(a^-)$ (value at the previous step); $P(X>a) = 1 - F(a)$; $P(X\ge a) = 1 - F(a^-)$; $P(a\le X\le b) = F(b) - F(a^-)$ (subtract $F(1)$, not $F(2)$, to keep 2); $F$ is defined between values ($F(2.5) = F(2)$; values need not be integers); the most likely value is the largest jump.
- **E49 (M)** pmf ↔ CDF: CDF heights are running totals of the pmf; a missing pmf entry is $1 - \sum$(others).
- **E50 (M)** Continuous **Uniform(0,1)**: $F(x) = x$ on $[0,1]$; $P(X > 0.75) = 0.25$; $P(0.2 < X < 0.6) = 0.4$; for continuous $X$, $<$ and $\le$ agree since $P(X = x) = 0$.

### ev-var-sd.html
- **E51 (P)** Shortcut $\operatorname{Var}(X) = E(X^2) - [E(X)]^2$ stated as a rule (handout only uses it inside an example), with the table method: columns $x$, $p$, $xp$, $x^2$, $x^2 p$; $E(X)$ need not be a possible value (1.4 fries).
- **E52 (M)** **$\operatorname{Var}(X - Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$** for independent $X, Y$ (since $\operatorname{Var}(-Y) = \operatorname{Var}(Y)$); SDs do not add: $\sqrt{3^2 + 4^2} = 5$, not 7.
- **E53 (P)** Sum and average of $n$ independent draws: $E(S_n) = n\mu$, $\mathrm{SE}(S_n) = \sqrt n\,\sigma$; $E(\bar X) = \mu$, $\mathrm{SE}(\bar X) = \sigma/\sqrt n$ (handout has only the last); the table for $n = 1, 4, 16, 100$ (sum SE grows like $\sqrt n$, mean SE shrinks like $1/\sqrt n$).
- **E54 (M)** Bernoulli moments $E(X) = p$, $\operatorname{Var}(X) = p(1-p)$; a count of 100 Bernoullis has SE $\sqrt{100}\cdot 0.4 = 4$ and the proportion SE $0.4/10 = 0.04$ (link $\mathrm{SE}(\hat p) = \sqrt{p(1-p)/n}$ to the box SD).
- **E55 (P)** Games and fair price: net winnings $W = X - c$, $E(W) = 0 \iff c = E(X)$; $\mathrm{SD}(12 - X) = \mathrm{SD}(X)$; $\mathrm{SD}(12 - 3X) = 3\,\mathrm{SD}(X)$.

### prediction-case-studies.html
- **E56 (P)** From a tidy coefficient table (`term`, `estimate`) write the fitted equation $\widehat{\text{sales}} = -121 + 5.65\cdot\text{temperature}$ or $\hat P = 1/(1 + e^{-(b_0 + b_1 x)})$ and evaluate it by hand.
- **E57 (M)** Fitted values on the training data: `mutate(df, y_hat = predict(model))` (no `newdata`); for logistic `predict(model, type = "response")`; new data `predict(model, newdata = new_df)`.
- **E58 (M)** MSE in R: `summarize(df, MSE = mean((y - y_hat)^2))`.
- **E59 (M)** Binary target to 0/1: `mutate(result = result == "pass")` or `mutate(result = ifelse(result == "pass", 1, 0))`.
- **E60 (M)** Classification metrics in R: `mutate(decision = ifelse(p_hat > 0.5, 1, 0))`; MCR `mean(y != decision)`; precision `filter(decision == 1) |> summarize(mean(y == 1))`; recall `filter(y == 1) |> summarize(mean(decision == 1))`; or count cells `TP = sum(y == 1 & decision == 1)` etc. then `MCR = (FP + FN)/(TP + FP + TN + FN)`.

### prediction-extra-practice.html
- **E61 (P)** Baseline models: regression predicts the training mean $\bar y$ (or median $\tilde y$) for everyone; classification predicts $\hat p$ = training proportion of 1s and the decision $\mathbb 1\{\hat p > 0.5\}$; the test set gets the **training** baseline, never its own mean.
- **E62 (M)** **RMSE $= \sqrt{\mathrm{MSE}}$**, in the units of $y$, read as a typical error size and judged against the scale of $y$ and the application (0.011 mm can be huge or trivial); a small RMSE means nothing without the baseline RMSE.
- **E63 (P)** Units: MSE in squared units of $y$, RMSE in units of $y$, $R^2$ unitless; MCR, precision, recall unitless proportions.
- **E64 (M)** **Test $R^2$ can be negative** (worse than the training-mean baseline); $R^2 = 1$ or MCR = 0 is suspicious (training metric of an overfit model, target leakage, or a mistake); a low $R^2$ may be the best possible when features carry little association.
- **E65 (P)** Degenerate classifiers: a model that never predicts 1 has recall 0 and **precision 0/0 (NaN, undefined)**; with rare positives an always-0 model has small MCR; precision alone and recall alone are easy to game; the useless floor is the baseline, since a model wrong on everything can be flipped.
- **E66 (P)** Threshold $\tau$: raising it lowers recall and usually raises precision; $\tau = 0$ gives recall 1 and precision = prevalence; $\tau = 1$ predicts no positives; costly FN → lower $\tau$, costly FP → higher $\tau$; the MCR minimum need not be at 0.5; **never choose $\tau$ on the test set** (use training or validation data).
- **E67 (M)** Logistic residual $y - \hat p$: positive for every $y = 1$, negative for every $y = 0$, unitless.
- **E68 (M)** Choosing and transforming features: scatterplots and `cor()` inside `summarize()`; $r$ captures only linear association (a U shape gives small $r$); transform to straighten, e.g. $X_{1,t} = (X_1 - 70)^2$ raises $r$ to 0.91; for a binary target compare feature histograms by class, `aes(x = X_2, fill = factor(Y)) + geom_histogram(position = "dodge")`.
- **E69 (P)** Overfitting drivers: flexibility relative to $n$; constant baselines and two-coefficient models cannot overfit (test error can even be below training error by chance); a small train–test gap is normal; polynomials in a no-signal feature overfit; `glm()` warning "fitted probabilities numerically 0 or 1" signals too much flexibility; poly terms via `poly(X_4, d)` in `lm`/`glm`.
- **E70 (M)** Test-set size: test MSE is a sample mean of squared errors, so $\mathrm{MSE} \pm 1.96\, s/\sqrt n$; with $n = 10$ the RMSE interval is roughly 0.5–2.8 around 2.0, with $n = 1000$ about 1.9–2.1.
- **E71 (M)** Prediction needs association between features and $y$; a model's test error does not transfer to a different population (Stat 20 model used for a Latin class in Canada).
- **E72 (M)** Verbs: **calculate** a parameter when you have the whole population, **estimate** it from a sample, **predict** an observable value not yet seen; "estimate the next email" and "predict a parameter" are category errors.
- **E73 (P)** Supporting R: `geom_hline(yintercept = ...)`, `geom_jitter(width = 0.1, height = 0)`, `bind_rows()` to stack train/test predictions then `group_by(set)`, `scale_y_log10()`.

### causation-extra-practice.html
- **E74 (P)** Counterfactual definition of causation as a rule ("in the world where $D$ had not happened, all else equal, $Y$ would not have happened"); its weak spot with backup causes (two tutors); the painkiller anecdote ignores $Y_c$.
- **E75 (P)** Identify treatment $D$ and outcome $Y$ and their types in a claim; "students who study more get better grades" is not causal as written.
- **E76 (M)** A continuous treatment gives one potential outcome per treatment value (infinitely many); the course uses binary $D$ with $Y_t, Y_c$.
- **E77 (M)** **Individual treatment effect** $\mathrm{ITE}_i = Y_{t,i} - Y_{c,i}$ (never observed); $\mathrm{ATE} = E(Y_t - Y_c) = E(Y_t) - E(Y_c)$; units of $Y$; ATE > 0 does not mean everyone benefits (Priya), ATE = 0 does not mean no one is affected.
- **E78 (P)** Naive comparison $E(Y\mid D=1) - E(Y\mid D=0)$ under self-selection: worked table gives 1.83 h vs true ATE 0.5 h, and another split gives −0.83 h (wrong sign).
- **E79 (P)** Designing an experiment: the control protocol defines the question (no break vs a neutral 10-minute podcast); self-selection and assigning whole sections both confound; coin flip per unit; blinding students impossible but graders can be blind (single-blind); volunteers give the ATE among volunteers; tiny $n$ is imprecise.
- **E80 (P)** Valid covariates are fixed before treatment; a variable measured after treatment (anxiety after meditating, midterm score after tutoring starts) or the outcome itself is not a covariate; matching on a post-treatment variable hides part of the effect.
- **E81 (P)** SMD by hand with $s^2$ dividing by $n-1$, including a 0/1 covariate (GPA: 0.39; `first_year`: 0.46); SMD is unitless so different covariates compare; **Love plot** = one row per covariate, dot at its SMD, line at 0.
- **E82 (M)** **Covariate balance test**: $H_0$: covariate independent of $D$, statistic $T = \bar X_{D=1} - \bar X_{D=0}$; in an RCT we hope not to reject; with 20 covariates at 0.05 expect about $20\times0.05 = 1$ small $p$-value by chance; an SMD of 0.8 in a 2000-person RCT signals broken randomization; covariates in an RCT are measured as a sanity check.
- **E83 (P)** Classic confounders (temperature for ice cream–drowning; fire size for firefighters–damage; age for shoe size–reading); experiments can be unethical (smoking) or impossible (birth order); "all confounders measured" is non-empirical and cannot be proven from data; grouping by the only confounder makes each group a small randomized experiment.
- **E84 (M)** **Exact matching to estimate the ATE**: impute each unit's missing potential outcome as the mean outcome of units with the same $X$ and opposite $D$, then average $\hat Y_t - \hat Y_c$ over **all** units (tutoring example: 6.83 vs naive 17.25). Handout only covers 1-to-1 matching for the ATT.
- **E85 (P)** Nearest-neighbour matching **with reuse** for all units (Raj matched twice; ATE 5.4 vs naive 6.83).
- **E86 (M)** **Scaled Euclidean distance**: $Z_{ik} = X_{ik}/s(X_k)$, $d_{ij} = \sqrt{\sum_k (Z_{ik} - Z_{jk})^2}$; unscaled distances add incompatible units and let the large-number covariate dominate (obs. 2 looks closer unscaled, obs. 3 is closer scaled); with one covariate scaling does not change the nearest neighbour.
- **E87 (M)** Knowable vs unknowable: $E(Y_t)$ and ATE are "twice unknowable" (unseen even with the whole population), $E(Y\mid D=1)$ "once unknowable" (known with the population), $\bar Y_{D=1}$ and $\bar Y_{D=1} - \bar Y_{D=0}$ are statistics; calculate / estimate / predict applied to causal quantities.
- **E88 (P)** R for the experiment: `students |> group_by(D) |> summarize(mean_Y = mean(Y))`; per-group `var()` for SMDs; `ggplot(students, aes(x = factor(D), y = Y)) + geom_jitter(width = 0.1, height = 0)`.

**Extras items missing or only partial: 88** (E1–E88).
