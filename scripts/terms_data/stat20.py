"""STAT 20 terms. Entries with no source packet are course-note terms defined only here."""
from terms_core import Term

TITLE = "Definitions"
UNDATED = {"review-weeks-9-12": "2026-11-09", "final-review": "zzzz"}
LA_ONLY = set()
LA_ONLY_UNTIL = None

W1='2026-08-24-understanding-data-taxonomy'; W2='2026-08-31-summarizing-categorical-numerical'; W3='2026-09-07-grammar-of-graphics-wrangling'; W4='2026-09-14-numerical-associations-visualization'
W5='2026-09-21-probability-computing'; W6='2026-09-28-probability-distributions-random-variables'; W7='2026-10-05-expected-value-variance-normal'; W8='2026-10-12-samples-populations-confidence-intervals'
W9='2026-10-19-bootstrapping-hypothesis-tests'; W10='2026-10-26-hypothesis-tests-wrong-by-design'; W11='2026-11-02-prediction-least-squares-overfitting'; W12='2026-11-09-logistic-regression'
R='review-weeks-9-12'; C='2026-11-16-causation-experiments'; O='2026-11-30-observational-studies-impromptu-science'

TERMS = [
    Term(pattern='\\b(sample|group|population|treated|control|outcome|weighted|overall|cell|conditional) means?\\b|\\bmean of\\b|\\\\bar\\{|\\\\bar [a-zA-Z]|mean\\(\\)', name='Mean', slug='mean', source=W2, anchor='\\vocab{mean}',
         text='the average $\\bar x=\\frac1n(x_1+\\dots+x_n)$ of $n$ values.'),
    Term(pattern='\\bmedians?\\b', name='Median', slug='median', source=W2, anchor='\\vocab{median}',
         text='the middle value of the sorted data (the average of the two middle values when $n$ is even).'),
    Term(pattern='standard deviation|\\bsd\\(|\\bSD\\b|\\bvariances?\\b|\\\\mathrm\\{Var\\}|\\\\operatorname\\{Var\\}', name='Variance, standard deviation', slug='var-sd', source=W2, anchor='\\textbf{Sample variance and SD:}',
         text='the variance of $x_1,\\dots,x_n$ is $\\frac1{n-1}\\sum_i(x_i-\\bar x)^2$ (as computed by \\cd{var()}), and the standard deviation (\\cd{sd()}) is its square root, the typical distance of a value from the mean.'),
    Term(pattern='\\bpopulation\\b|\\bparameters?\\b', name='Population, parameter', slug='pop-param', source=W8, anchor='A \\vocab{population}',
         text='the population is the full group of units a question is about; a parameter is a number describing it, such as the population mean.'),
    Term(pattern='\\bsamples?\\b(?! size)|\\bstatistics?\\b', name='Sample, statistic', slug='sample-stat', source=W8, anchor='A \\vocab{sample}',
         text='a sample is the subset of units actually observed; a statistic is a number computed from the sample, used to estimate a parameter.'),
    Term(pattern='random(ly)? (sample|sampling|draw)', name='Random sample', slug='random-sample', source=W8, anchor='\\vocab{simple random sample}',
         text='a sample drawn by chance so that every unit of the population has a known, nonzero chance of selection (in a simple random sample, every subset of size $n$ is equally likely).'),
    Term(pattern='null hypothes|\\bH_0\\b|alternative hypothes|\\bH_A\\b|\\bH_1\\b', name='Null and alternative hypotheses', slug='hypotheses', source=W9, anchor='The \\vocab{null hypothesis}',
         text='the null hypothesis $H_0$ is the claim being tested (for example, no difference between groups); the alternative $H_A$ is the claim that the data are not explained by $H_0$.'),
    Term(pattern='test statistic|null distribution', name='Test statistic, null distribution', slug='test-stat', source=W9, anchor='The \\vocab{test statistic}',
         text='the test statistic is the number computed from the data to measure departure from the null hypothesis; its null distribution is the distribution of that statistic when the null hypothesis is true, built by simulation or exact counting.'),
    Term(pattern='p-value|\\$p\\$-value|statistically significant|significance level|\\\\alpha\\b', name='$p$-value, significance level', slug='p-value', source=W9, anchor='The \\vocab{$p$-value}',
         text='the $p$-value is the probability, computed assuming the null hypothesis is true, of a test statistic at least as extreme as the observed one; the result is statistically significant at level $\\alpha$ (often $0.05$) when $p\\le\\alpha$.'),
    Term(pattern='permutation test|permut', name='Permutation test', slug='perm-test', source=W10, anchor='a \\vocab{permutation test}',
         text='a test of the null hypothesis that group labels do not matter; it reshuffles the labels many times and recomputes the statistic to build the null distribution.'),
    Term(pattern='type (i|ii|1|2) error|\\bpower\\b', name='Type I error, Type II error, power', slug='type-errors', source=W10, anchor='A \\vocab{Type I error}',
         text='a Type I error rejects a true null hypothesis (probability $\\alpha$), a Type II error fails to reject a false one, and power is the probability of rejecting the null hypothesis when it is false.'),
    Term(pattern='confidence intervals?|percentile interval', name='Confidence interval', slug='ci', source=W8, anchor='\\vocab{confidence interval}',
         text='a range computed from the sample by a method that captures the parameter in a stated share (the confidence level, such as $95\\%$) of repeated samples.'),
    Term(pattern='bootstrap', name='Bootstrap', slug='boot', source=R, anchor='A \\vocab{bootstrap resample}',
         text='a bootstrap resample draws $n$ values with replacement from the sample of size $n$; the statistic computed on many resamples forms the bootstrap distribution.'),
    Term(pattern='linear (model|regression)|\\blm\\(|\\bslopes?\\b|\\bintercepts?\\b|coefficients?', name='Linear model', slug='linear-model', source=W11, anchor='The \\vocab{linear model}',
         text='$\\hat y=b_0+b_1x_1+\\dots+b_px_p$; $b_0$ is the intercept, and the coefficient (slope) $b_j$ is the predicted change in $y$ per unit increase in $x_j$ with the other predictors held fixed.'),
    Term(pattern='residuals?|least squares|\\bR\\^2\\b|R-squared|\\\\mathrm\\{MSE\\}|mean squared error', name='Residual, least squares, $R^2$', slug='ls-r2', source=W11, anchor='a \\vocab{residual}',
         text='a residual is $y_i-\\hat y_i$; least squares chooses the coefficients minimizing $\\sum_i(y_i-\\hat y_i)^2$; $\\mathrm{MSE}=\\frac{1}{n}\\sum_i(y_i-\\hat y_i)^2$, and $R^2=1-\\sum(y_i-\\hat y_i)^2/\\sum(y_i-\\bar y)^2$ is the share of the variance of $y$ explained by the model.'),
    Term(pattern='\\bassociat|correlat', name='Association, correlation', slug='assoc-corr', source=W4, anchor='\\vocab{associated}',
         text='two variables are associated when the distribution of one changes with the value of the other; the correlation $r\\in[-1,1]$ measures the strength and direction of a linear association.'),
    Term(pattern='random variable|\\bE\\(|\\bE\\[|expected value|expectation', name='Random variable, expected value', slug='rv-ev', source=W7, anchor='\\vocab{expected value}',
         text='a random variable is a numerical outcome of a chance process; its expected value $E(Y)$ is the probability-weighted average of its possible values.'),
    Term(pattern='\\bindependen', name='Independence', slug='indep', source=W5, anchor='\\vocab{independent}',
         text='events $A$ and $B$ are independent if $P(A\\cap B)=P(A)P(B)$; random variables $U$ and $V$ are independent, written $U \\perp V$, if knowing one does not change the distribution of the other.'),
    Term(pattern='categorical|numerical', name='Categorical, numerical variables', slug='cat-num', source=W1, anchor='\\textbf{Taxonomy of variables}',
         text='a categorical variable records a group label (nominal, or ordinal if the labels are ordered); a numerical variable records a number (discrete counts or continuous measurements).'),
    Term(pattern='train(ing)?( set| data|/)|test (set|data)|validation', name='Training and test sets', slug='train-test', source=W11, anchor='We fit a model on the \\vocab{training set}',
         text='a model is fit on the training set; its accuracy on new data is estimated on a separate test set that played no part in fitting (a validation set is held out to choose among models).'),
    Term(pattern='overfit', name='Overfitting', slug='overfit', source=R, anchor='A model \\vocab{overfits}',
         text='a model overfits when it memorizes noise in the training data, so its training error is much smaller than its test error.'),
    Term(pattern='\\bfeatures?\\b|\\btarget\\b|classification', name='Features, target', slug='features', source=R, anchor='A predictive task maps known \\vocab{features}',
         text='a prediction model maps known features $X_1,\\dots,X_q$ to an unknown target $Y$ (regression when $Y$ is numerical, classification when it is categorical).'),
    Term(pattern='confound', name='Confounder', slug='confounder', source=C, anchor='(\\vocab{confounder})',
         text='a third variable that drives both the treatment and the outcome, so an association between them need not be causal.'),
    Term(pattern='potential outcomes?|Y_\\{?t|Y_\\{?c', name='Potential outcomes', slug='potential-outcomes', source=C, anchor='Every unit $i$ has two \\vocab{potential outcomes}',
         text='each unit $i$ has an outcome $Y_{t,i}$ if treated and $Y_{c,i}$ if not; only one of them is ever observed.'),
    Term(pattern='average treatment effect|\\\\mathrm\\{ATE\\}|\\bATE\\b', name='Average treatment effect', slug='ate', source=C, anchor='the \\vocab{average treatment effect} is',
         text='$\\mathrm{ATE}=\\frac1n\\sum_i(Y_{t,i}-Y_{c,i})$, the average over units of the treated-minus-control difference.'),
    Term(pattern='experiments?\\b|observational stud', name='Experiment, observational study', slug='experiment', source=C, anchor='\\noindent In an \\vocab{experiment}',
         text='in an experiment the researcher assigns units to conditions; in an observational study the units sort themselves and the researcher only records what happens.'),
    Term(pattern='randomized controlled trial|\\bRCT', name='Randomized controlled trial', slug='rct', source=C, anchor='\\vocab{randomized controlled trial}',
         text='an experiment that assigns treatment by chance, so that treated and control groups differ only randomly before treatment.'),
    Term(pattern='covariates?', name='Covariate', slug='covariate', source=C, anchor='A \\vocab{covariate} is any variable',
         text='a variable measured or fixed before treatment is assigned, so treatment cannot affect it.'),
    Term(pattern='causal claim|counterfactual', name='Causal claim, counterfactual', slug='counterfactual', source=C, anchor='A \\vocab{counterfactual} is a hypothetical',
         text='a causal claim says that intervening on one variable changes another; a counterfactual is the hypothetical world in which the event did not occur, with prior circumstances fixed.'),
]
