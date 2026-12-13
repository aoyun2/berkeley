# Gaps in the final-review handout: Summarizing data (05, 06) and Generalization (01 to 06)

Handout audited: `/home/claude/sync/semesters/2026-fall/stat20/handouts/final-review/handout.tex` (1087 lines, read in full).
Sources: the eight course note pages, fetched with WebFetch and also downloaded as raw HTML so that every formula and code block could be checked word for word.
Legend: **MISSING** means the handout does not have it at all. **PARTIAL** means the handout touches it, and the note says what it lacks. Definitions are paraphrased.

---

## 1. Summarizing Numerical Associations (`2-summarizing-data/05-summarizing-associations`)

1. **PARTIAL: association defined through conditional distributions.** Two variables are associated if the conditional distribution of one changes as the other changes. A conditional distribution is the distribution of a variable given a constraint, for example the weights of people over 6 ft. To read a scatter plot, scan left to right along $x$ and check whether the distribution of $y$ shifts. The notes compare the low-poverty states (Poverty < 9, blue box) with the high-poverty states (red box) using density curves in the margin. *Handout: has the one-line definition only. It never defines "conditional distribution" and never shows how to read a scatter plot this way.*
2. **MISSING: four things to check in a scatter plot.** Strength (how much the distribution of $y$ changes along $x$), shape (linear, quadratic, cubic), direction (positive or negative, if linear) and outliers.
3. **MISSING: correlation coefficient formula.**
   $r = \frac{1}{n-1}\sum_{i=1}^n \left( \frac{x_i - \bar{x}}{s_x} \right) \left( \frac{y_i - \bar{y}}{s_y} \right)$. *Handout: says only that $r\in[-1,1]$ measures linear strength and direction.*
4. **MISSING: what the pieces of the formula mean.** $\frac{x_i-\bar x}{s_x}$ is the number of SDs that $x_i$ lies from its mean. With mean 10 and SD 5: $\frac{15-10}{5}=1$ and $\frac{0-10}{5}=-2$. For the point $(20,3)$ with $\bar x=10, s_x=5, \bar y=4, s_y=2$: $\frac{20-10}{5}=2$, $\frac{3-4}{2}=-0.5$, product $2\times -0.5=-1$. The product is negative when $x$ and $y$ fall on opposite sides of their means, and $r$ is roughly the average of these products.
5. **PARTIAL: sample SD $s_x$.** The typical distance of a value from the mean. Samples divide by $n-1$, not $n$. *Handout: says R's `var()` divides by $n-1$, but never writes $s_x=\sqrt{\frac{1}{n-1}\sum (x_i-\bar x)^2}$ or explains that $s_x$ is what appears in $r$.*
6. **MISSING: names.** The coefficient is the "Pearson correlation", and a statistic of two variables is a "bivariate summary statistic".
7. **MISSING: R code for correlation.**
   ```r
   poverty |>
     summarize(r = cor(Poverty, Graduates))
   ```
   This gives `-0.747`, a reasonably strong negative linear association. `shuffled_data |> summarize(r = cor(Poverty, Graduates))` gives `-0.0546`: the points fill all four quadrants, so $r\approx 0$.
8. **PARTIAL: the sign of $r$ gives the direction.** $r>0$: the trend slopes up (study hours and exam score). $r<0$: it slopes down (car weight and fuel efficiency). *Handout: says "direction" but gives no rule.*
9. **PARTIAL: the size of $r$ gives the strength.** Values near $\pm1$ are strong and values near 0 are weak. $r=1$: every point lies on an upward line. $r=-1$: every point lies on a downward line. $r=0$: no linear relationship. A value such as $r=1.2$ or $r=-2.5$ means a calculation error. *Handout: mentions $|r|=1$ only in passing.*
10. **MISSING: $r$ measures only linear association.** A perfect U-shaped (parabolic) relationship can have $r\approx 0$.
11. **MISSING: a horizontal line gives $r = 0$.** If every point lies on a horizontal line, $y$ never changes, so there is no association and the notes say $r=0$. (Strictly, $s_y=0$ and the formula is undefined. The notes' convention is $r=0$.)
12. **MISSING: $r$ has no units.** It is a pure number (no "inches per pound").
13. **MISSING: changing units does not change $r$.** For example inches to cm, or lb to kg. *Handout: says only that $R^2$ is unchanged by units.*
14. **MISSING: symmetry.** $\text{corr}(x,y) = \text{corr}(y,x)$. *Handout: says `lm(x ~ y)` differs from `lm(y ~ x)`, but never says $r$ itself is symmetric.*
15. **MISSING: $r$ is very sensitive to outliers.** One point can make a strong relationship look weak, or random data look strongly correlated. Always plot first.
16. **PARTIAL: correlation is not causation.** A lurking (confounding) variable can drive both variables: ice cream sales and sunburns are both driven by hot weather. *Handout: defines confounder only in the causation section and never uses the term "lurking variable" or this example.*
17. **MISSING: a low $r$ does not rule out causation.** Temperature and complaints about temperature form a U shape: the relationship is causal but $r\approx0$.
18. **PARTIAL: the simple linear model.** $\hat{y} = b_0 + b_1x$. "Model" means a simplified representation, "linear" means a straight line, and "simple" means one explanatory variable. Explanatory variable $x$, response variable $y$. With more than one explanatory variable it is multiple linear regression. *Handout: gives only the multi-feature form and none of these terms.*
19. **MISSING: fitting a line by eye.** Slope = rise/run, here $-2/2.5=-0.8$. Extend the line to $x=0$ to read the intercept (about 95), giving $\hat{y} = 95 - 0.8 x$.
20. **MISSING: least-squares slope.** $b_1 = r \frac{s_y}{s_x}$.
21. **MISSING: least-squares intercept.** $b_0 = \bar{y} - b_1 \bar{x}$. The line is computed from five ingredients: $\bar x,\bar y,s_x,s_y,r$.
22. **MISSING: the least-squares line passes through the point of averages $(\bar x,\bar y)$.** So at $x=\bar x$ the prediction is $\bar y$. The intercept is found by stepping back $\bar x$ units from that point, which changes $y$ by $b_1\bar x$.
23. **MISSING: slope = correlation × ratio of SDs.** $\text{Slope } (b_1) = (\text{Correlation}) \times (\text{Ratio of Variabilities})$. An increase of 1 SD in $x$ predicts a change of $r$ SDs in $y$.
24. **PARTIAL: `lm()` formula notation and output.**
   ```r
   lm(Graduates ~ Poverty, data = poverty)
   ```
   `y ~ x` reads "explain y as a function of x", and the second argument names the data frame. The printed `Coefficients:` block gives `(Intercept) 96.2022` and `Poverty -0.8979`. *Handout: uses `lm` but never explains how to read the formula or the printed output.*
25. **PARTIAL: units of the slope compared with $r$.** The slope is in units of $y$ per unit of $x$ (states 1 point apart in poverty differ by about −0.9 points in graduation rate). $r$ is unitless. *Handout: interprets $b_j$ but does not make this contrast.*
26. **MISSING: interpreting the intercept.** It is the predicted $y$ at $x=0$, and it can be meaningless when $x=0$ lies outside the data (a 0% poverty rate never occurs).
27. **MISSING: the term "fitted value" $\hat y_i$** (read "y hat sub i"). *Handout: says only "predicted".*
28. **PARTIAL: computing a fitted value from the coefficients, then the residual.**
   ```r
   poverty |>
     filter(State == "California") |>
     select(State, Graduates, Poverty)
   y_hat <- 96.2022 - 0.8979 * 12.8
   y_hat          # 84.70908
   81.1 - y_hat   # -3.60908
   ```
   The result is read as "California is an underachiever". The residual is the vertical distance from the point to the line, and $n$ points give $n$ residuals. *Handout: computes residuals only from predictions that are given. It never plugs into the fitted line from `lm` output or shows the residual as a vertical distance.*
29. **MISSING: ggplot and base-R code in the notes' optional "Proof in code" box.** This box has the page's ggplot aesthetics and scales:
   ```r
   set.seed(777)
   npoints <- 100
   ideal_temp <- 70
   temperature = seq(ideal_temp - 40, ideal_temp + 40, length.out = npoints)
   complaints = 5 + ((temperature-ideal_temp)/10)^2 + rnorm(npoints, sd = 0.75)
   r = cor(temperature, complaints) |> round(2)
   data.frame(temperature, complaints) |>
     ggplot(aes(x = temperature, y = complaints, color = temperature)) +
       geom_point() +
       labs(x = "Temperature (°F)", y = "Complaints about Temperature") +
       labs(title = "Extreme temperatures cause complaints",
            subtitle = paste("Correlation =", r)) +
       scale_color_gradient2(low = "blue", mid = "gray", high = "red", midpoint = ideal_temp) +
       scale_x_continuous(breaks = seq(ideal_temp - 40, ideal_temp + 40, by = 10))
   ```
   *Handout: has none of the following: mapping `color` to a numeric variable (continuous colour scale), `labs(title, subtitle)`, `scale_color_gradient2`, `scale_x_continuous(breaks=)`, `seq(..., length.out=/by=)`, `rnorm(n, sd=)`, `round()`, `paste()`, `data.frame()`, `set.seed()`.*

---

## 2. Data Visualization (`2-summarizing-data/06-data-visualization`)

Note: this page has no ggplot code. Its only R content is the string "ggplot2". It teaches how to choose and read charts (Stephen Few and Nathan Yau). The ggplot aesthetics that were on the practice final are not on this page. Apart from item 29 above, they must come from another notes page or tutorial that is not on this list.

1. **MISSING: why we plot.** A plot is a tool for exploring data, not decoration. One summary (a mean, an $r$) can hide patterns that a plot shows. (The notes quote Cleveland on this.)
2. **MISSING: the Grammar of Graphics.** It builds a plot piece by piece, but it does not tell you which chart to make.
3. **MISSING: Few's analytical-task framework.** Choose the chart from the statistical question ("What relationship or pattern am I trying to show?"), not from software defaults or novelty. Few's list of 7 tasks is not exhaustive.
4. **MISSING: Task 1, time series.** How a value changes over a continuous variable, almost always time. Look for trends, cycles (seasonality), variability, rate of change and sudden shifts. Best display: line chart.
5. **MISSING: Task 2, ranking.** The relative order of values: high performers, low performers, standing. Best display: bar chart ordered by size.
6. **MISSING: Task 3, part-to-whole.** The share each part contributes to a total. Best display: horizontal or vertical bar chart. Few strongly discourages pie charts (low data density, hard to read).
7. **MISSING: Task 4, deviation from a benchmark.** Values compared with a reference (a budget, a historical average, a target). Best display: bar chart or bullet graph with a variance line.
8. **MISSING: Task 5, distribution.** How values spread across their range: center (mean or median), spread, skewness, gaps. Best display: histogram or strip plot.
9. **PARTIAL: Task 6, correlation and regression.** Whether two quantitative variables move together (positive, negative or none). Best display: scatter plot. *Handout: picks a scatter plot from the variable types but never names the task.*
10. **MISSING: Task 7, multivariate.** Three or more variables at once: co-dependencies and clusters. Best display: trellis display (small multiples) or heatmap.
11. **MISSING: Yau's graphing process.** Four questions: (1) What data do you have? (2) What do you want to know about it? (3) What visualization methods should you use? (4) What do you see, and does it make sense? The process is an iterative loop, summarized as Data, Intent, Method, Inspection. Few supplies the words for patterns and Yau supplies the route.
12. **PARTIAL: Yau Step 1, the variables.** How many variables (one, two, or three or more), and their types: quantitative, qualitative, time, location. *Handout: has nominal/ordinal/discrete/continuous but not time or location.*
13. **MISSING: Yau Step 1, the context.** The question to answer, the audience, and the medium (PDF, phone, slide).
14. **MISSING: Yau Step 2, matching the number of variables to a task.** One variable: distribution or deviation. Two: relationship or time series. Three or more: multivariate, geospatial, or part-to-whole across categories.
15. **PARTIAL: Yau Step 3, task to chart.** Change over time: line, area, slope graph. Comparisons: bar, column, dot plot. Ranking: sorted bar, lollipop. Part-to-whole: stacked bar, treemap, donut. Distributions: histogram, boxplot, density plot, violin plot. Relationships: scatter plot, bubble chart, scatter-plot matrix. Geospatial: choropleth, symbol map. Flow and direction: Sankey diagram, arrow chart. Text: word cloud. *Handout: has only the normalized stacked bar, boxplot, violin plot and scatter plot.*
16. **MISSING: Yau Step 4, inspection.** Look for systematic variation (steady increases or decreases), atypical points and outliers (for example a height entered in inches instead of cm), and noise versus signal. If something looks wrong, go back to Step 1.

---

## 3. Intro to Probability (`3-generalization/01-prob-foundations`)

1. **MISSING: experiment and outcome.** An experiment is an action involving chance that has several possible outcomes, finitely or infinitely many.
2. **MISSING: outcome space $\Omega$ (sample space).** Written in braces: coin $\Omega = \{\text{Heads, Tails}\}$, die $\Omega = \{1, 2, 3, 4, 5, 6\}$.
3. **MISSING: an event is a subset $A \subset \Omega$.** It "happens" if the outcome lies in it. Example: A = roll a 6, B = roll an even number. A roll of 2 makes B happen but not A.
4. **MISSING: equally likely outcomes.** In a finite $\Omega$ of size $n$, each outcome has probability $\frac{1}{n}$, and $P(A) = \frac{k}{n} = \dfrac{\text{ size of }A}{\text{ size of }\Omega}$. Example: $P(\text{roll}<3)=2/6$. This needs a finite $\Omega$.
5. **MISSING: Axiom 1.** $P(A) \ge 0$.
6. **MISSING: Axiom 2.** $P(\Omega) = 1$, so no probability can exceed 1.
7. **PARTIAL: Axiom 3, the addition rule.** If $A \cap B = \emptyset$, then $P(A \cup B) = P(A) + P(B)$. Example: multiple of 5 or multiple of 2 gives $\frac{1}{6} + \frac{3}{6} = \frac{4}{6}$. *Handout: has only general inclusion-exclusion. It never states the addition rule or calls it an axiom.*
8. **MISSING: the impossible event $\emptyset$ (or $\{\}$).** It has no outcomes and $P(\emptyset)=0$. $\emptyset$ is a set, not the number 0. Example: rolling an 8.
9. **PARTIAL: union and intersection as sets.** $A\cup B$ = A or B or both, $A\cap B$ = A and B. With $A=\{1,2,3\}$, $B=\{1,3,5\}$: $A\cup B=\{1,2,3,5\}$ and $A\cap B=\{1,3\}$. *Handout: uses the symbols without defining them.*
10. **PARTIAL: mutually exclusive as a set statement.** $A \cap B = \emptyset$ (no common outcomes, cannot both happen), so $P(A \cap B) = P(\emptyset) = 0$. Examples: even and odd are mutually exclusive. Even and prime are not (both contain 2). Arsenal and Man City winning the same season are mutually exclusive; winning different seasons are not. *Handout: defines it only as $P(A\cap B)=0$.*
11. **MISSING: adding overlapping events double counts.** $A=\{2,\dots,6\}$, $B=\{1,\dots,4\}$: $5/6 + 4/6 = 9/6>1$, because the overlap $\{2,3,4\}$ is counted twice.
12. **MISSING: complement and the complement rule.** $A^C$ is the outcomes of $\Omega$ not in $A$, and $P(A) + P(A^C) = 1$, since $A \cup A^C = \Omega$ and $A \cap A^C = \emptyset$. Use it whenever the complement is easier to compute ("surprisingly often").
13. **MISSING: penguins example (categories that split $\Omega$ add to 1).** $P(G) = 1 - (P(A) + P(C)) = 1 - P(G^C) = 1 - 214/333 = 119/333$, with $P(A)=146/333$ and $P(C)=68/333$.
14. **MISSING: notation trap.** $P(A) \cup P(B)$, $P(A) \cap P(B)$, $A + B$, $A - B$ and $A \times B$ are meaningless: $A$ is a set and $P(A)$ is a number.
15. **MISSING: listing equally likely outcomes.** Two tosses: $\Omega = \{HH, HT, TH, TT\}$ (HT and TH listed separately), $P(\ge1\text{ head})=3/4 = 1-1/4$. Three tosses: $P(\ge1\text{ head})=1-1/8=7/8$ and $P(\text{exactly one head})=3/8$ from $\{HTT, THT, TTH\}$.
16. **MISSING: a box with repeated values.** With tickets 1, 2, 2, 3, 4, the event "even" is $\{2, 2, 4\}$: two distinct tickets both show 2, so $P(\text{even})=3/5$ and $P(\text{"2"})=2/5$.
17. **MISSING: Venn diagrams.** $\Omega$ is drawn as a rectangle and events as circles. Mutually exclusive events do not overlap.
18. **PARTIAL: how to specify a box model.** (i) Which tickets, with what values and how many of each. (ii) How many draws. (iii) With or without replacement. (iv) How the draws are summarized (usually sum or average). The tickets are identical except for their values and are drawn without looking, so each is equally likely ("uniformly at random"). An unqualified "die" means a fair six-sided die. *Handout: uses box models but never lists these four parts.*
19. **PARTIAL: with versus without replacement.** With replacement, the same ticket can be drawn again. Without replacement, the box changes after each draw and no ticket repeats. *Handout: uses the two modes but never explains what each does to the box.*
20. **MISSING: the 0/1 counting trick.** Mark the outcome you are counting 1 and every other outcome 0, so the sum of the draws is the count.
21. **MISSING: standard boxes.** Fair coin: tickets 1 and 0, drawn once or $n$ times with replacement and summed. Coin with $P(H)=5/6$: five 1s and one 0. One die: six tickets 1 to 6. Two rolls: draw twice with replacement and add.
22. **MISSING: roulette box.** 38 pockets: 18 red, 18 black, 2 green. The gain from a $1 bet on red is 18 tickets marked $+1$ and 20 marked $-1$. Ten spins: draw 10 times with replacement and sum.
23. **MISSING: a box for sampling from a data set.** Penguins: 333 tickets, one per penguin, each carrying several variables (species, sex, flipper length), with 50 drawn without replacement. Donkeys: 544 tickets with 2 variables (weight, girth), 50 drawn without replacement, and both averages computed.
24. **MISSING: de Méré's naive calculation.** $4 \times 1/6 = 2/3$ and $24\times1/36=2/3$, while 1000 simulations give 0.514 and 0.487. A simulation can estimate a probability that is hard to compute.

---

## 4. Computing Probabilities (`3-generalization/02-computing-probs`)

1. **MISSING: probability as long-run relative frequency.** The probability of an event is the proportion of times it happens when the action is repeated many times. 10,000 simulations give about 0.5156 and 0.4923.
2. **MISSING: box with 2 red and 2 blue tickets, 3 draws.** With replacement there are 8 equally likely sequences and $P(\text{exactly 2 red})=3/8$. Without replacement there are 6 sequences and $P=3/6$. Full distribution of the number of reds, with vs without replacement: 0: $1/8$ vs $0$; 1: $3/8$ vs $3/6$; 2: $3/8$ vs $3/6$; 3: $1/8$ vs $0$.
3. **MISSING: tree diagram for draws without replacement.** The leaves need not be equally likely: RB is twice as likely as RR.
4. **MISSING: definition of conditional probability.** $P(B | A) = \frac{ P(A \cap B)}{P(A)}$ (for $P(A)>0$). Knowing that $A$ happened makes $A$ the new outcome space, and dividing by $P(A)$ rescales it to total probability 1, so $P(A\mid A)=1$. *Handout: uses $P(A\mid B)$ but never defines it.*
5. **MISSING: multiplication rule.** $P(A \cap B) = P(A) \times P(B|A) = P(B) \times P(A | B)$. Red first then blue, without replacement: $\frac{2}{4} \times \frac{2}{3} = \frac{1}{3}$. Long-run reading: red comes first half the time, and blue follows two thirds of those times.
6. **MISSING: $B\mid A$ is not an event.** $P(B\mid A)$ is shorthand for a conditional probability.
7. **PARTIAL: $P(A\mid B)$ and $P(B\mid A)$ can be very different.** If $B$ lies almost entirely inside $A$, then $P(A|B)\approx\frac{P(B)}{P(B)}=1$ but $P(B|A)\approx\frac{P(B)}{P(A)}$, which is small. *Handout: computes the two conditionals 36/70 and 36/130 but never states the general warning or the Venn picture.*
8. **MISSING: unconditional versus conditional probability.** With no information about the first card, $P(\text{2nd card red})=2/4=1/2$: shuffle the four tickets and each position is equally likely to hold a red. Given a blue first card it is $2/3$, and given a red first card it is $1/3$.
9. **PARTIAL: independence defined by conditional probability.** $P(B\mid A)=P(B)$ and $P(B\mid A^C)=P(B)$: whether or not $A$ happens, the chance of $B$ does not change. Otherwise the events are dependent. Coin flips: $P(B | A) = P(B) = 0.5$. *Handout: gives the product form and $P(A\mid B)=P(A)$, but not the "whatever happens with A" form with $A^C$.*
10. **MISSING: an example of dependent events.** Oversleeping $P(A)=0.02$, being late $P(B)=0.10$, $P(B\mid A)=0.60 \gg P(B)$.
11. **PARTIAL: replacement and independence.** Draws with replacement are independent (the box resets). Draws without replacement are dependent: in the 2R2B box, $P(\text{red 2nd}\mid\text{red 1st})=1/3\ne1/2$. *Handout: states only the with-replacement half.*
12. **MISSING: choosing a committee of 2 from 5.** There are $5 \times 4 = 20$ ordered draws, and $20/2=10$ committees because order does not matter. $P(\text{Alex and Emi})=(1/5)(1/4)+(1/5)(1/4)=1/10$ (the two orders are mutually exclusive).
13. **MISSING: checking independence of two attributes on tickets.** Color and number on colored, numbered tickets, or two numbers on each ticket. A single value pair whose conditional probability differs (P(3 | red) = 1/3 but P(3 | blue) = 0) is enough to make them dependent. In box 2, P(second number is 6) rises from 1/2 to 2/3 given the first is 1.
14. **MISSING: Sally Clark, wrongly assuming independence.** Meadow squared 1/8543 to get "1 in 73 million", treating the two deaths as independent. In fact $P(\text{2nd SIDS}\mid\text{1st SIDS})\approx 1/60$. Before multiplying probabilities, check that the events are independent.
15. **MISSING: the prosecutor's fallacy.** Confusing $P(\text{innocence }\vert \text{ evidence})$ with the much smaller $P(\text{evidence }\vert \text{ innocence})$.
16. **MISSING: "at least one" via complement and independence.** $P(\text{at least one six in 4 rolls}) = 1 - \left( \frac{5}{6}\right)^4 \approx 0.518$ and $1 - \left( \frac{35}{36}\right)^{24} \approx 0.491$, which settles de Méré's paradox.
17. **PARTIAL: dependent does not imply mutually exclusive.** *Handout: proves that mutually exclusive events with positive probabilities are dependent, but never says the converse fails.*

---

## 5. Probability Distributions (`3-generalization/03-probability-dsns`)

1. **PARTIAL: probability distribution.** How the total probability 1 is spread over the outcomes, as a table. Box with tickets 1, 2, 2, 3, 4: $P = 1/5, 2/5, 1/5, 1/5$. *Handout: uses the term but never defines it this way.*
2. **MISSING: probability histogram.** A theoretical histogram with no data. Bars have width 1, so the area of each bar (and its height) is the probability, and the heights sum to 1.
3. **PARTIAL: empirical histogram compared with probability histogram.** Draw repeatedly with replacement and plot the proportions. 50 draws gave counts 10, 24, 10, 6 (proportions 0.2, 0.48, 0.2, 0.12) against the true 0.2, 0.4, 0.2, 0.2. With more draws (500) the proportions come closer to the truth. *Handout: describes the empirical distribution of one sample, not how it approaches the probability histogram as the number of draws grows.*
4. **MISSING: boxes for biased coins.** $P(H)=3/4$: three 1s and one 0. $P(H)=2/3$: two 1s and one 0. $P(H)=0.3$: three 1s and seven 0s.
5. **MISSING: distribution of the sum of two dice.** There are 36 equally likely pairs but 11 sums that are not equally likely: $\frac{1}{36},\frac{2}{36},\frac{3}{36},\frac{4}{36},\frac{5}{36},\frac{6}{36},\frac{5}{36},\dots,\frac{1}{36}$ for sums 2 to 12. *Handout: says only that sums of 3 dice are not equally likely.*
6. **MISSING: number of heads in 3 fair tosses.** $\frac18,\frac38,\frac38,\frac18$, with its probability histogram.
7. **MISSING: fundamental rule of counting.** $k_1 \times k_2 \times \ldots \times k_n$ outcomes for $n$ steps. Tree diagram example: 3 shirts × 2 pants = 6 outfits.
8. **MISSING: ordered sequences.** With replacement, letters C, R, A, T, E give $5\times5\times5=125$ three-letter words. Without replacement, $5 \times 4 \times 3 = 60 = \frac{5!}{2!}$ (order matters, so CRA ≠ CAR).
9. **MISSING: factorial.** $n! = n\times(n-1)\times \ldots \times 2 \times 1$ and $0!=1$. In R, `factorial(20)` = `2.432902e+18` (e+18 means $\times10^{18}$) and `factorial(100)` = `9.332622e+157`.
10. **MISSING: combinations.** $\binom{n}{k} = \frac{n!}{k!\times (n-k)!}$ ("n choose k") counts subsets when order does not matter. 3 letters out of 5: $\frac{5!}{2!\,3!}=10$, dividing the 60 ordered words by the $3!$ orderings of each. *Handout: uses $\binom{n}{k}$ throughout without ever defining it.*
11. **MISSING: permutations (optional in the notes).** $\frac{n!}{(n-k)!}$ ordered arrangements of $k$ out of $n$.
12. **MISSING: number of 5-card hands.** $\binom{52}{5} = \frac{52!}{47!\,5!} = 2{,}598{,}960$.
13. **MISSING: parameter of a probability distribution.** The constant(s) that determine every probability. This is a different use of "parameter" from a population parameter. Parameters: discrete uniform $n$, Bernoulli $p$, binomial $n,p$, hypergeometric $n,N,G$.
14. **MISSING: discrete uniform distribution.** Each of $1,\dots,n$ has probability $\frac1n$ (a fair die, or $n$ numbered tickets).
15. **MISSING: Bernoulli distribution.** One 0/1 trial with $p = P(\fbox{1})$ and $P(\fbox{0})=1-p$, where 1 marks a success.
16. **MISSING: deriving the binomial formula.** One particular sequence with $k$ successes and $n-k$ failures has probability $p^k \times (1-p)^{n-k}$ by the multiplication rule for independent trials. Every such sequence has the same probability, there are $\binom{n}{k}$ of them, and they are mutually exclusive, so adding gives $\binom{n}{k} p^k (1-p)^{n-k}$. Example: $P(HHH)=(2/3)^3=8/27$, and HHT, HTH, THH all have equal probability. $\binom nk$ is called the binomial coefficient.
17. **MISSING: simple random sample.** Draws without replacement in which every remaining ticket is equally likely on each draw, so the chance of a success changes from draw to draw.
18. **PARTIAL: deriving the hypergeometric formula.** Numerator $\binom{G}{k}\times \binom{N-G}{n-k}$ counts the samples with exactly $k$ ones. Denominator $\binom{N}{n}$ counts all simple random samples. Example: 6 ones and 4 zeros, 3 draws: $\frac{\binom{6}{2}\times \binom{4}{1}}{\binom{10}{3}} = \frac{60}{120} = \frac{1}{2}$. *Handout: has the formula with no derivation.*
19. **PARTIAL: binomial versus hypergeometric.** Both have a fixed number of trials with success or failure. In the binomial (with replacement) the success probability is the same on every trial. In the hypergeometric (without replacement) it changes from trial to trial. *Handout: contrasts the variances but never says this directly.*

---

## 6. Random Variables (`3-generalization/04-random-variables`)

1. **PARTIAL: a random variable as a function.** $X : \Omega \rightarrow \mathbb{R}$ assigns a real number to each outcome. Its range is the set of values it can take. Capital $X$ is the variable and lowercase $x$ a value. People write $X=3$ in place of $X(HHH)=3$. The 3-toss mapping sends HHH to 3, {HHT, HTH, THH} to 2, and so on. *Handout: says only "a number produced by a chance process".*
2. **MISSING: $\{X=x\}$ is an event.** It is the set of outcomes mapped to $x$. For the sum of two dice, $\{X=4\}=\{(1,3),(2,2),(3,1)\}$.
3. **PARTIAL: the distribution table of $X$.** One column for the values $x$ and one for $P(X=x)$, and $\sum_x P(X = x) = 1$. *Handout: never states that the probabilities sum to 1.*
4. **MISSING: discrete versus continuous random variables.** A discrete RV takes values in a finite or countably infinite list ($\{0,1\}$, $\{1,\tfrac12,\tfrac14,\dots\}$, $\{0,1,2,\dots\}$). A continuous RV takes any value in an interval. Discrete examples: tosses until the first head, ATM arrivals, typos. Continuous examples: time between arrivals, stock price, height, birth weight, rainfall.
5. **PARTIAL: the pmf.** $f(x) = P(X = x)$, written piecewise: $f(x)=\frac18$ for $x=0,3$, $\frac38$ for $x=1,2$, and 0 otherwise. *Handout: "PMF" appears only in a figure caption and is never defined.*
6. **MISSING: notation $X\sim$ Discrete Uniform$(n)$.** $P(X = k) = \frac{1}{n}$ for $1\le k\le n$. The sum of two dice is not discrete uniform ($P(2)=1/36$, $P(7)=6/36$). In R it needs no special function: use `sample()`.
7. **MISSING: notation $X\sim$ Bernoulli$(p)$.** $X$ is 1 with probability $p$ and 0 with probability $1-p$, and indicates whether a trial succeeded.
8. **PARTIAL: notation $X\sim Bin(n,p)$, and complement by hand.** Schiff poll: $X\sim Bin(10,0.25)$, $P(X > 2) = 1 - \left(P(X = 0) + P(X = 1) + P(X = 2)\right) = 1-\left(\binom{10}{0}(0.25)^0 (0.75)^{10} + \binom{10}{1}(0.25)^1 (0.75)^9 + \binom{10}{2}(0.25)^2 (0.75)^8\right)\approx 0.474$. The "success" is whatever is being counted. *Handout: gives `1 - pbinom(2, ...)` only and never writes out the hand calculation or the $Bin(n,p)$ notation.*
9. **MISSING: putting events in words.** For $X\sim Bin(10,0.4)$: $X=5$ is exactly five successes, $X\le5$ is at most five, and $3\le X\le 8$ is at least three but no more than eight.
10. **MISSING: notation $X\sim HG(N,G,n)$, and the values $k$ can take.** $k$ is at most $\min(n,G)$. If $n$ is larger than the number of failures $N-G$, then $k\ge n-(N-G)$. Example: $N=20,G=12,n=10$ forces $k\ge2$.
11. **MISSING: supermarket training example.** $P(X = 0) = \frac{\binom{500}{0} \times \binom{500}{10}}{\binom{1000}{10}}\approx 0.00093$.
12. **MISSING: the binomial approximates the hypergeometric when $n\ll N$.** $\binom{10}{0}(\tfrac12)^0(\tfrac12)^{10} = 0.0009765625$ against the exact hypergeometric $0.0009331878$.
13. **MISSING: the Poisson distribution.** $X \sim Poisson(\lambda)$ has $P(X = k) = e^{-\lambda} \frac{\lambda^k}{k!}$ for $k=0,1,2,\dots$. The rate $\lambda$ is the average count per unit of time.
14. **MISSING: when to use the Poisson.** Very many independent trials, each with a tiny success probability that stays constant, and $np$ moderate. Then $P(X = 0) = (1-p)^n \approx e^{-\lambda}$ with $\lambda=np$. The distribution is right-skewed, and large values are improbable because $k!$ grows faster than $\lambda^k$.
15. **MISSING: Bortkiewicz's horse-kick data.** 14 corps × 20 years = 280 observations, 0.7 deaths per corps-year, just over half with zero deaths. The empirical histogram is right-skewed like a Poisson.
16. **MISSING: roulette net gain as a random variable.** Six $1 bets on red: net gain $= W-(6-W)=2W-6$, with values $-6,-4,\dots,6$ (all even). The notes give a table of wins, losses and net gain.
17. **MISSING: two Gentoo penguins without replacement.** $\frac{124}{344}\times\frac{123}{343}\approx13\%$ (multiplication rule with a conditional probability).
18. **PARTIAL: the CDF as a sum.** $F(x) = \sum_{y \le x} f(y)$. You get $F$ from $f$ by accumulating, and $f$ from $F$ by reading the jump sizes. *Handout: has the jumps but not the sum formula.*
19. **PARTIAL: CDF of a Bernoulli(0.5).** $F=0$ for $x<0$, $0.5$ on $[0,1)$, and $1$ for $x\ge1$. Open circles ($\circ$) and closed dots ($\bullet$) mark which endpoint belongs to each step. *Handout: the figure draws rings and dots but the text never explains them.*
20. **MISSING: find a missing pmf value, then the full CDF.** With $P(-1)=0.2$, $P(1)=0.3$, $P(2)=0.4$: $f(4)=1-(0.2+0.3+0.4)=0.1$. Then write and graph $F(x)$ for every real $x$.
21. **PARTIAL: simulating coin tosses in R.**
   ```r
   set.seed(1)
   tosses_10 <- sample(c(0,1), 10, replace = TRUE)
   tosses_10
   mean(tosses_10)
   ```
   Output `0 1 0 0 1 0 0 0 1 1`, and the mean `0.4` is the proportion of heads. *Handout: does not have `set.seed()` or the fact that the mean of 0/1 draws is a proportion.*

---

## 7. Expected Value and Variance (`3-generalization/05-ev-se`)

1. **PARTIAL: what $E(X)$ means.** A weighted average of the values, each weighted by its probability. It is the balancing point (center of mass) of the probability histogram, and "expectation" and "mean" are synonyms. *Handout: has the formula only.*
2. **MISSING: mean of a fair die and of the discrete uniform.** Fair die: $E(X)=3.5$. Discrete uniform on $1,\dots,n$: $E(X)=(n+1)/2$.
3. **MISSING: different distributions can share a mean.** The fair die and the weighted die both have $E=3.5$, so the mean alone says little about a distribution.
4. **MISSING: weighted die, pmf from ratios.** $P(4)=P(6)=2P(1)$ and $P(2)=3P(1)$, with odd faces equal. Setting the total to 1 gives 0.1, 0.3, 0.1, 0.2, 0.1, 0.2, and $E(X)=1(0.1)+2(0.3)+\dots+6(0.2)=3.5$.
5. **MISSING: Bernoulli mean.** $E(X) = 1 \times p + 0 \times (1-p) = p$. A proportion is the average of 0/1 values.
6. **PARTIAL: linearity in two variables.** $E(aX + bY) = a\cdot E(X) +b \cdot E(Y)$. Carnival example: $E(W_1 + W_2 - 2 - 2) = 1.50 + 2.50 - 4 = 0$. *Handout: has $E(aX+b)$ and $E(X+Y)$ separately but not this combined form or the example.*
7. **PARTIAL: expectation of a function of $X$.** $E(g(X)) = \sum_x g(x) \times f(x)$. Apply $g$ to the values and never to the probabilities. Table method: columns $x$, $P$, $g(x)$, $g(x)P$. Example: $X\in\{-2,-1,0,1,3\}$ with probabilities 0.2, 0.1, 0.2, 0.3, 0.2 gives $E(X)=0.4$ and $E(X^2)=3$. *Handout: computes $E(X^2)$ in one example but never states the rule or the warning.*
8. **MISSING: deriving $E=np$ for the binomial.** $X=X_1+\dots+X_n$ with each $X_k\sim$ Bernoulli$(p)$, so additivity gives $E(X)=p+\dots+p=np$. *Handout: has the formula with no derivation.*
9. **MISSING: Poisson mean.** $E(X)=\lambda$ ($\lambda=np$ for a binomial with large $n$ and small $p$). Optional derivation: $\sum_{k\ge1} k e^{-\lambda}\frac{\lambda^k}{k!}=e^{-\lambda}\lambda\sum_{j\ge0}\frac{\lambda^j}{j!}=\lambda$.
10. **PARTIAL: reading the SD.** A typical value of $X$ is $\mu$ give or take $SD(X)$. The SD is never negative, and the variance is in squared units. *Handout: defines SD but gives no interpretation.*
11. **MISSING: variance from the definition, using a table.** Add a column $g(x)=(x-\mu)^2$. Weighted die: $Var(X)=2.85$, $SD\approx1.688$. Fair die: $Var=2.917$, $SD=1.708$. The fair die is more spread out because more of its probability lies on the extreme faces.
12. **PARTIAL: shortcut formula for the variance, with derivation.** $Var(X) = E\left(X^2\right) - \mu^2$. Derivation: $E[(X-\mu)^2]=E[X^2-2\mu X+\mu^2]=E(X^2)-2\mu^2+\mu^2$. Check on the weighted die: $15.1-3.5^2=2.85$. *Handout: uses the formula in one example but never states or derives it.*
13. **MISSING: the variance of a constant is 0.** $Var(c)=E(c^2)-c^2=0$, so $SD(c)=0$.
14. **MISSING: variance of a difference.** For independent $X, Y$: $Var(X - Y) = Var(X) + Var(Y)$, because $Var(-Y) = (-1)^2 Var(Y)$. *Handout: has only $Var(X+Y)$.*
15. **MISSING: SDs do not add.** $SD(X +Y) = \sqrt{Var(X) + Var(Y)}$, not $SD(X)+SD(Y)$.
16. **MISSING: independence of random variables.** The events $X=x$ and $Y=y$ are independent for every $x, y$.
17. **PARTIAL: one draw from a box.** $E$ equals the average of the tickets, and $Var$ equals the variance of the tickets divided by $N$ (population), not $N-1$. Box of 30 tickets (8 ones, 7 twos, 10 zeros, 5 minus-ones): $E=17/30\approx0.567$, $E(X^2)=41/30$, $Var=\frac{41}{30}-\left(\frac{17}{30}\right)^2=\frac{941}{900}\approx1.046$, $SD\approx1.023$. The sample variance with $n-1$ is $\frac{941}{870}\approx1.082$. *Handout: says `var()` uses $n-1$ but never connects a box to a population variance.*
18. **MISSING: Bernoulli variance.** $E(X^2)=p$, so $Var(X) = p - p^2 = p(1-p)$.
19. **PARTIAL: binomial variance and SD, derived.** As a sum of independent Bernoullis, $Var(X)=np(1-p)$ and $SD(X) = \sqrt{np(1-p)}$. *Handout: has the variance formula only, with no derivation and no SD.*
20. **MISSING: Poisson variance.** $Var(X)=\lambda$.

---

## 8. Continuous Distributions and Normal Approximations (`3-generalization/06-normal-approx`)

1. **MISSING: the simple random walk (drunkard's walk).** Each step is $\pm1$ with probability $\tfrac12$, so $E(X)=0$ and $Var(X)=E(X^2)-0=1$. The position $S_n = X_1 + \ldots + X_n$ has $E(S_n) = 0$, $Var(S_n) = n$ and $SD(S_n) = \sqrt{n}$. Positions are running sums: steps 1, −1, −1, 1, −1 give positions 1, 0, −1, 0, −1.
2. **MISSING: i.i.d. random variables.** Independent, with the same pmf and CDF. Draws with replacement from one box are i.i.d., and a binomial is a sum of i.i.d. Bernoullis.
3. **MISSING: a box model for any discrete random variable.** Choose the tickets so that one draw has the variable's distribution, and say the ticket values, how many of each, and how many draws. $E$ = average of the tickets, and $Var$ = variance of the tickets dividing by the number of tickets (the box is the population).
4. **MISSING: worked box.** $f(x) = 0.2$ for $x = 0, 3, 4$, $0.1$ for $x = 2$, $0.3$ for $x = 1$. Then $E(X_k)=1.9$, $Var(X_k) = \sum_x (x-1.9)^2 P(X=x) = 2.09$, $SD\approx1.45$. The sum of 25 draws lies between 0 and 100.
5. **PARTIAL: simulating sums in R.**
   ```r
   set.seed(12345)
   box <-  c(0,0,1,1,1,2,3,3,4,4)
   # or: box <- c(rep(0, 2), rep(1, 3), 2, rep(3,2), rep(4, 2))
   replicate(n = 10, expr = sum(sample(x = box, size = 25, replace = TRUE)))
   ```
   *Handout: lists `replicate(B, expr)` in a table, but has no `rep()`, `set.seed()`, or this sum-of-draws pattern with named arguments.*
6. **MISSING: mean and variance of a sum.** $E(S_n) = n \times E(X_1)$ and $Var(S_n) = n \times Var(X_1)$ (additivity of expectation, and of variance under independence).
7. **MISSING: square root law for sums.** $SD(S_n) = \sqrt{n} \times SD(X_1)$. The expected sum grows like $n$ but its SD grows only like $\sqrt n$.
8. **PARTIAL: mean and variance of an average.** $\overline{X} = \frac{S_n}{n}$, $E(\overline{X}) = E(X_1)$ (it does not grow with $n$), and $Var(\overline{X}) = \frac{1}{n^2} Var(S_n) = \frac{1}{n} Var(X_1)$. *Handout: states only $SE(\bar X)=\sigma/\sqrt n$, with no $E(\bar X)$, no $Var(\bar X)$, and no derivation.*
9. **PARTIAL: standard error.** The SD of a statistic, written $SE(S_n)$ and $SE(\overline{X})$, as opposed to the SD of a single random variable. *Handout: uses SE for $\bar X$ and $\hat p$, but never defines SE in general or gives $SE(S_n)$.*
10. **PARTIAL: numbers for sum versus average.** With $n=25$: $E(S_n)=47.5$ and $SE(S_n)=5\times1.45=7.25$. Going from $n=25$ to $n=100$, $SE(S_n)$ doubles from about 7.2 to 14.5, while $SE(\bar X)$ halves from about 0.29 to 0.145. The center of the sum's distribution moves with $n$ but the average's does not. *Handout: has the $k^2$ sample-size rule for the mean only.*
11. **MISSING: density histogram.** The total area of the bars is 1 and the y-axis is density, so height × width = proportion. It approximates the probability histogram.
12. **MISSING: probability density function (pdf).** $f(x)\ge0$ and $\int_{-\infty}^\infty f(x)\, dx = 1$.
13. **MISSING: probability of an interval.** $P(a < X < b) = \int_{a}^b f(x)\, dx$, the area under the density curve.
14. **MISSING: a single point has probability 0.** For continuous $X$, $P(X=x)=0$, so $P(a < X < b) = P(a \le X < b) = P(a < X \le b) = P(a \le X \le b)$.
15. **MISSING: CDF of a continuous variable.** $F(x) = P(X \le x) = \int_{-\infty}^x f(t)\, dt$.
16. **MISSING: Uniform(0,1).** $f(x)=1$ on $(0,1)$ and 0 elsewhere, written $X\sim U(0,1)$. The probability of a sub-interval is its width (use geometry rather than integrals). $F(0.3)=\int_0^{0.3}1\,dt=0.3$, and in general $F(x)=x$.
17. **MISSING: the Normal distribution.** $X \sim \textrm{N}(\mu, \sigma^2)$, where $\mu$ is the mean and $\sigma$ the SD. It is bell-shaped, also called Gaussian. The standard Normal has $\mu=0,\sigma=1$. Density (footnote): $f(x) = \frac{1}{\sigma \sqrt{2 \pi}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$. *Handout: has `pnorm`/`qnorm` and a Normal figure, but never defines the distribution or the notation.*
18. **MISSING: standard units.** $z=\frac{x-\mu}{\sigma}$: subtract $\mu$ and divide by $\sigma$ to turn any Normal curve into the standard Normal.
19. **MISSING: the empirical rule (68-95-99.7).** The area under the standard Normal curve is 0.68 between −1 and 1, 0.95 between −2 and 2, and 0.997 between −3 and 3.
20. **PARTIAL: the Central Limit Theorem.** For large $n$, sums and averages of i.i.d. draws, in standard units, are approximately Normal, whatever the tickets in the box. *Handout: states it for $\bar X$ and $\hat p$ only. It never covers sums, standardization, or "whatever the box".*
21. **MISSING: CLT and empirical rule applied to the random walk.** With $n=30$, $SD=\sqrt{30}\approx5.5$. There is about a 1/3 chance of ending more than one SD from the start, about 1/6 on each side.

---

## Counts

| Page | Missing or partial items |
|---|---|
| 05 Summarizing associations | 29 |
| 06 Data visualization | 16 |
| 01 Probability foundations | 24 |
| 02 Computing probabilities | 17 |
| 03 Probability distributions | 19 |
| 04 Random variables | 21 |
| 05 Expected value and variance | 20 |
| 06 Normal approximation | 21 |
| **Total** | **167** |
