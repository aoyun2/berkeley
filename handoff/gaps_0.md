# Gaps from the first six Stat 20 notes (checked by hand)

## 1-01 Understanding the world with data
- Four claim types (summary, generalization, causal, prediction): covered.

## 1-02 Taxonomy of data
- Data frame: rows = units of observation, columns = variables, one value per cell. Unit of observation (what one row represents). Missing.
- Level = a unique value of a categorical variable. Missing.
- A contingency table / table of totals is not a data frame (its cells are counts; 144 sightings must be 144 rows). Missing.
- Numerical test: is arithmetic on the values meaningful? (zip/area codes, IDs are categorical). Partly covered.
- Continuous (any value in an interval; recorded values are rounded) vs discrete (gaps: shoe sizes, household size). Covered briefly; add examples.
- Ordinal: ordered levels with possibly uneven gaps (T-shirt sizes, agreement scale, age ranges). Covered briefly.

## 2-01 Summarizing categorical data
- Joint / marginal / conditional proportions: covered.
- Association of two categorical variables: conditional proportions change across the levels of the conditioning variable; no association = equal conditional proportions. Partly covered.
- Bar charts: stacked (`geom_bar()` with `fill =`), dodged (`position = "dodge"`), normalized stacked (`position = "fill"`); conditioning on x vs conditioning on fill gives different conditional proportions. Only "fill" is covered.

## 2-02 Summarizing numerical data (almost entirely missing)
- Statistic: a function f(x_1,...,x_n) of the data.
- Center: mean $\bar x=\frac1n\sum x_i$, median (average of the two middle values when n is even), mode (the usual center for nominal data; median for ordinal).
- Mean minimizes $\frac1n\sum(x_i-g)^2$; median minimizes $\frac1n\sum|x_i-g|$ (notes' example: guesses 40, 41, 45; g = 41 gives mean absolute deviation 1.667 and mean squared deviation 5.667; g = 42 gives 2 and 4.667).
- Mean is pulled by outliers; median is robust (salary example: adding a $200k manager leaves the median unchanged).
- Spread: range = max − min; sample variance $s^2=\frac1{n-1}\sum(x_i-\bar x)^2$; SD $s=\sqrt{s^2}$ (data units); MAD $\frac1n\sum|x_i-\bar x|$ (divides by n); IQR $=Q_3-Q_1$; quartiles $Q_0$ (min), $Q_1$ (25th pct), $Q_2$ (median), $Q_3$, $Q_4$ (max). Deviations from the mean sum to 0, hence squares or absolute values.
- Robust (resistant) statistics: median, IQR (and MAD per notes' guidance) vs mean, SD, range. Range fails the criterion of not changing much as data grows.
- Choice rules: skewed data → median and IQR; symmetric → mean and SD.
- Shape: modality (unimodal, bimodal — a second mode suggests subgroups), skew (right skew: long right tail, e.g. household income; left; symmetric).
- Plots of one numerical variable: dot plot (all information), rug plot, histogram (binwidth vs number of bins; large binwidth = coarse), density plot (bandwidth: small = wiggly, large = smooth; heights relative), violin plot (mirrored density), box plot. R: `geom_histogram(binwidth = )`, `geom_density()`, `geom_violin()`, `geom_boxplot()`, `geom_dotplot()`.
- R: `mean()`, `median()`, `var()`, `sd()`, `IQR()`.
- Notes' worked numbers: vector 8, 11, 7, 7, 8, 11, 9, 6, 10, 7, 9: mean 93/11 ≈ 8.45, s² ≈ 2.87, s ≈ 1.69, range 5, Q1 = 7, Q3 = 9.5, IQR 2.5.

## 2-03 A grammar of graphics (missing)
- Three elements: data (a data frame containing every plotted variable), aesthetic mapping (`aes()`: which variable sets which visual attribute), geometry (`geom_*`: the mark).
- Aesthetics: x, y, color, fill, alpha (transparency), size, shape. "Aesthetics" means encoding, not prettiness.
- Geometries: point, bar, line, histogram, density, violin, dotplot, boxplot.
- `ggplot(data, aes(x = ..., y = ...)) + geom_...()`; layers added with `+`; same data and mapping with a different geom gives a different plot (violin vs boxplot); `geom_point() + geom_line()` combined.
- `mutate(arbuthnot, total = boys + girls)` then a line plot over `year`.

## 2-04 Data wrangling (partly missing)
- `filter()` with `==`, `!=`, `<`, `<=`, `>`, `>=`, `&`, `|`, parentheses (`vore == "herbi" & (sleep_total < 5 | sleep_total > 15)`), `%in%` (`name %in% c("a","b")`).
- `select(df, -col)` drops columns; `select` keeps listed order.
- `mutate()` adds or overwrites a column; functions return new data frames — reassign with `<-` to keep the change.
- `arrange(col)` ascending, `arrange(desc(col))` descending.
- `group_by()` attaches groups without changing rows; `summarize()` then computes per group; `n()` counts rows; `mean(x, na.rm = TRUE)`.
- `mean(sleep_total > 8)` is the proportion of TRUE values.
- `log()` is natural log; `log10()` for orders of magnitude; log scale for right-skewed variables (body weight).
- `=` assigns or names an argument; `==` tests equality; `x <- 4` assignment.
- Pipe: `x |> f(y)` is `f(x, y)`; `c(1,2,3) |> mean() |> sqrt()` equals `sqrt(mean(c(1,2,3)))`; `|>` between dplyr steps, `+` between ggplot layers.
