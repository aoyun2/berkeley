r"""Exercises on the Stat 20 Fall 2026 final-review page.

Every exercise here is written for this page. The datasets are simulated (the
setup code below builds them) and follow the scenarios of the final-review
practice problems: commuters, delivery orders, coffee tasters, clinic waits,
apartments, churn, a clinic with two severity levels, and a wellness program.
The R in starters, solutions and prompts uses only calls from the Fall 2026
Stat 20 notes and extra practice (programming-exercise standard, Stat 20).

Exercise fields
  key, title, level ("Easy", "Normal", "Hard"), setup (a key of SETUPS),
  prompt (HTML; math as \( \) or \[ \]), template ({{n}} marks blank n),
  parts (the reference text of each blank), targets (objects compared with
  the reference run), tol (numeric tolerance), fixtures (R code run after the
  setup that changes the data; the comparison is repeated on each), check
  (extra hidden R returning problems as a character vector), editorial (HTML
  shown under Solution), hint (HTML, only for hard exercises).
Concept questions have kind "concept", a prompt and an answer.
Each section has a focus example (code and the output it prints) that teaches
the move once; scripts/exercise_pages/check_stat20_final.py re-runs it.
"""

SETUPS = {
    "commuters": [
        "library(dplyr)\nlibrary(ggplot2)",
        """set.seed(2026)
commuters <- data.frame(
  badge_id = 5001:5120,
  mode = rep(c("Bus", "Bike"), times = c(70, 50)),
  commute_min = round(c(rnorm(70, mean = 31, sd = 6), rnorm(50, mean = 22, sd = 5))),
  late = c(rep(c("Yes", "No"), times = c(28, 42)), rep(c("Yes", "No"), times = c(8, 42)))
)""",
    ],
    "orders": [
        "library(dplyr)\nlibrary(ggplot2)",
        """set.seed(7)
tier <- rep(c("Basic", "Silver", "Gold"), times = 20)
dist_km <- round(5 + 1.8 * rnorm(60), 1)
wait_min <- round(8 + 2.5 * dist_km - 1.2 * (tier == "Silver") - 3 * (tier == "Gold") + 3 * rnorm(60))
orders_df <- data.frame(
  order_id = 101:160,
  tier = tier,
  dist_km = dist_km,
  wait_min = wait_min,
  on_time = ifelse(wait_min <= 22, "Yes", "No"),
  rating = c(4, 5, NA, 3, 4, 5, 2, 4, NA, 5, 3, 4, 5, 4, 3, NA, 4, 5, 3, 4,
             rep(c(4, 5, 3, 4, 5), times = 8))
)
rm(tier, dist_km, wait_min)""",
    ],
    "plain": ["invisible(NULL)"],
    "inference": [
        "library(dplyr)\nlibrary(infer)",
        """tasters <- data.frame(pref = rep(c("A", "B"), times = c(34, 16)))
set.seed(144)
waits <- data.frame(wait = round(10 + 14 * rnorm(40)^2, 1))
set.seed(31)
bootcamp <- data.frame(
  student = 1:40,
  group = rep(c("bootcamp", "control"), each = 20),
  score = round(c(rnorm(20, mean = 76, sd = 9), rnorm(20, mean = 70, sd = 9)))
)
rehab <- data.frame(
  patient = 1:12,
  before = c(52, 61, 47, 70, 58, 64, 49, 55, 67, 60, 53, 62),
  after  = c(57, 66, 49, 75, 59, 71, 55, 54, 74, 63, 60, 65)
)""",
    ],
    "apartments": [
        "library(dplyr)",
        """set.seed(110)
district <- rep(c("Downtown", "Eastside", "Northside", "Westside"), times = 25)
sqft <- round(850 + 220 * rnorm(100))
transit_min <- round(18 + 7 * rnorm(100))
rent <- round(400 + 2.1 * sqft - 18 * transit_min + 300 * (district == "Downtown") -
              150 * (district == "Eastside") + 180 * rnorm(100))
apartments <- data.frame(apt_id = 1:100, district = district, sqft = sqft,
                         transit_min = transit_min, rent = rent)
rm(district, sqft, transit_min, rent)
set.seed(10)
shuffled <- slice_sample(apartments, replace = FALSE, n = nrow(apartments))
apt_train <- slice(shuffled, seq(from = 1, to = 80))
apt_test <- slice(shuffled, -seq(from = 1, to = 80))
rm(shuffled)""",
    ],
    "churn": [
        "library(dplyr)",
        """set.seed(12)
months_active <- round(2 + 22 * (rnorm(300)^2 / 3))
support_tickets <- rbinom(300, size = 8, prob = 0.3)
p_churn <- 1 / (1 + exp(-(-1.0 - 0.15 * months_active + 0.6 * support_tickets)))
churned <- rbinom(300, size = 1, prob = p_churn)
churn <- data.frame(customer = 1:300, months_active = months_active,
                    support_tickets = support_tickets, churned = churned)
rm(months_active, support_tickets, p_churn, churned)
churn_train <- slice(churn, 1:200)
churn_test <- slice(churn, 201:300)""",
    ],
    "causation": [
        "library(dplyr)\nlibrary(infer)\nlibrary(Matching)\nlibrary(cobalt)",
        """set.seed(31)
bootcamp <- data.frame(
  student = 1:40,
  group = rep(c("bootcamp", "control"), each = 20),
  score = round(c(rnorm(20, mean = 76, sd = 9), rnorm(20, mean = 70, sd = 9)))
)
clinic <- data.frame(
  severity = rep(c("Mild", "Mild", "Severe", "Severe"), times = c(20, 80, 80, 20)),
  treated = rep(c("Yes", "No", "Yes", "No"), times = c(20, 80, 80, 20)),
  success = c(rep(c(1, 0), times = c(18, 2)), rep(c(1, 0), times = c(68, 12)),
              rep(c(1, 0), times = c(48, 32)), rep(c(1, 0), times = c(10, 10)))
)
set.seed(14)
joined <- rep(c(1, 0), times = c(30, 60))
age <- round(c(rnorm(30, mean = 47, sd = 7), rnorm(60, mean = 43, sd = 9)))
fitness <- round(c(rnorm(30, mean = 44, sd = 8), rnorm(60, mean = 51, sd = 9)))
health <- round(20 + 0.8 * fitness - 0.2 * age + 4 * joined + 4 * rnorm(90), 1)
wellness <- data.frame(employee = 1:90, joined = joined, age = age,
                       fitness = fitness, health = health)
rm(joined, age, fitness, health)""",
    ],
}

# Packages the browser installs before the first run (the setups load them).
R_PACKAGES = ["dplyr", "ggplot2", "infer", "Matching", "cobalt"]

# Fixtures: hidden data changes that make a typed-in number fail.
FX_COMMUTERS = 'commuters$late[71:90] <- "Yes"\ncommuters$commute_min <- commuters$commute_min + c(5, -3)'
FX_ORDERS = ('orders_df$wait_min <- orders_df$wait_min + rep(c(4, -2, 1), times = 20)\n'
             'orders_df$on_time <- ifelse(orders_df$wait_min <= 22, "Yes", "No")\n'
             'orders_df$dist_km <- orders_df$dist_km + rep(c(0.5, 0, -0.3, 0.2), times = 15)')
FX_APTS = ('apt_train$rent <- apt_train$rent + rep(c(120, -80, 40, -60), times = 20)\n'
           'apt_test$rent <- apt_test$rent + rep(c(-50, 90), times = 10)')
FX_CHURN = ('churn_train$churned[c(3, 8, 15, 22, 40, 51)] <- 1 - churn_train$churned[c(3, 8, 15, 22, 40, 51)]\n'
            'churn_test$churned[1:12] <- 1 - churn_test$churned[1:12]')

SECTIONS = [
    # ------------------------------------------------------------------
    dict(
        id="vectors", title="Vectors and data frames",
        aliases=["coding-basics", "data-types-data-frames", "types-of-claims"],
        intro=r"""<p>A data frame is a list of columns of equal length, one row per observational unit. We build each column as a vector with <code>c()</code>, and <code>data.frame()</code> lines them up. One row of <code>commuters</code> is one commuter:</p>
<table class="schema"><thead><tr><th>column</th><th>value</th><th>type</th></tr></thead><tbody>
<tr><td><code>badge_id</code></td><td>badge number, 5001 to 5120</td><td>categorical (an identifier, even though it is written with digits)</td></tr>
<tr><td><code>mode</code></td><td><code>"Bus"</code> (70 riders) or <code>"Bike"</code> (50 riders)</td><td>categorical, nominal</td></tr>
<tr><td><code>commute_min</code></td><td>commute time in minutes</td><td>numerical, continuous</td></tr>
<tr><td><code>late</code></td><td><code>"Yes"</code> or <code>"No"</code></td><td>categorical, nominal</td></tr>
</tbody></table>
<p>Inside <code>summarize()</code> or <code>mutate()</code>, a comparison such as <code>late == "Yes"</code> produces one <code>TRUE</code> or <code>FALSE</code> per row. R counts <code>TRUE</code> as 1 and <code>FALSE</code> as 0, so <code>sum()</code> counts matching rows and <code>mean()</code> gives their proportion:</p>""",
        focus=dict(setup="commuters",
                   code='x <- c(31, 24, 18)\nx > 20\nsum(x > 20)\nmean(x > 20)\ncommuters |>\n  summarize(prop_bus = mean(mode == "Bus"))',
                   output='[1]  TRUE  TRUE FALSE\n[1] 2\n[1] 0.6666667\n# A tibble: 1 × 1\n  prop_bus\n     <dbl>\n1    0.583'),
        items=[
            dict(key="build-frame", title="Build a small commuter table", level="Easy", setup="plain",
                 prompt=r"""<p>Create a data frame <code>commuters_small</code> with these five rows, in this order, and the columns <code>badge_id</code> (numbers), <code>mode</code> and <code>late</code> (text):</p>
<table class="schema"><thead><tr><th>badge_id</th><th>mode</th><th>late</th></tr></thead><tbody>
<tr><td>5001</td><td>Bus</td><td>Yes</td></tr><tr><td>5002</td><td>Bike</td><td>No</td></tr><tr><td>5003</td><td>Bus</td><td>No</td></tr><tr><td>5004</td><td>Bus</td><td>Yes</td></tr><tr><td>5005</td><td>Bike</td><td>No</td></tr></tbody></table>""",
                 template='commuters_small <- data.frame(\n  badge_id = {{1}},\n  mode = {{2}},\n  late = {{3}}\n)\ncommuters_small',
                 parts=['c(5001, 5002, 5003, 5004, 5005)', 'c("Bus", "Bike", "Bus", "Bus", "Bike")', 'c("Yes", "No", "No", "Yes", "No")'],
                 targets=["commuters_small"],
                 editorial=r"""<p>Each argument of <code>data.frame()</code> is one column, written as a vector of the five values in row order. Text values need quotes; without them R looks for objects named <code>Bus</code> and <code>Bike</code> and stops with "object not found". <code>5001:5005</code> is a shorter way to write the first column.</p>"""),
            dict(key="late-rate", title="Proportion of late commuters", level="Easy", setup="commuters",
                 prompt=r"""<p>Set <code>late_rate</code> to the proportion of all commuters in <code>commuters</code> who were late, and <code>n_bus</code> to the number of bus riders. Compute both from the data using <code>dplyr</code> (a hidden second dataset checks this).</p>""",
                 template='late_rate <- commuters |>\n  {{1}} |>\n  pull(rate)\nn_bus <- commuters |>\n  {{2}} |>\n  pull(n_bus)\nlate_rate\nn_bus',
                 parts=['summarize(rate = mean(late == "Yes"))', 'summarize(n_bus = sum(mode == "Bus"))'],
                 targets=["late_rate", "n_bus"], fixtures=[FX_COMMUTERS],
                 editorial=r"""<p>Inside <code>summarize()</code>, <code>late == "Yes"</code> is a logical vector of 120 values (<code>TRUE</code> or <code>FALSE</code>), and <code>pull()</code> extracts the computed scalar. Its mean is \(36/120 = 0.3\) (28 bus riders and 8 cyclists were late), and <code>sum(mode == "Bus")</code> counts the 70 bus riders.</p>"""),
            dict(kind="concept", key="claims", title="Types of claims", level="Easy",
                 prompt=r"""<p>Classify each claim as a summary, a generalization, a causal claim or a prediction.</p>
<ol>
<li>"Of the 120 commuters we surveyed, 30% were late at least once."</li>
<li>"About 30% of all commuters in the city are late at least once a week."</li>
<li>"Switching from the bus to a bike makes a commuter less likely to be late."</li>
<li>"Priya, who joined last month, has an estimated 72% chance of renewing her subscription."</li>
</ol>""",
                 answer=r"""<ol>
<li>A summary: it describes the data we have and nothing beyond it.</li>
<li>A generalization: it extends the sample to a population, so it depends on how the sample was drawn.</li>
<li>A causal claim: it says what would change if we intervened on one variable, which an observed difference between bus riders and cyclists alone does not show.</li>
<li>A prediction: it is about one unit's unobserved outcome.</li>
</ol>"""),
            dict(kind="concept", key="what-type", title="Which type does R give?", level="Easy",
                 prompt=r"""<p>What does <code>c(5001, "Bus", TRUE)</code> contain, and of what type? Why is <code>badge_id</code> a categorical variable even though <code>commuters</code> stores it as integers?</p>""",
                 answer=r"""<p>A vector holds one type. One element is text, so R turns all three into text: <code>"5001" "Bus" "TRUE"</code>, of class <code>"character"</code>. The class R stores is not the variable type: a badge number names a commuter, and averaging badge numbers means nothing, so <code>badge_id</code> is categorical (nominal).</p>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="pipelines", title="Data pipelines with dplyr",
        aliases=["data-wrangling", "summarization_code", "finals-r-drills"],
        intro=r"""<p>A pipeline answers a question about a table in steps, each step a function that takes a data frame and returns one. <code>|&gt;</code> passes the result on: <code>df |&gt; f(x)</code> is <code>f(df, x)</code>. The verbs we combine:</p>
<ul>
<li><code>filter(condition)</code> keeps the rows where the condition is <code>TRUE</code>; <code>select(a, b)</code> keeps the columns <code>a</code> and <code>b</code>.</li>
<li><code>arrange(x)</code> sorts rows by <code>x</code>, smallest first; <code>arrange(desc(x))</code> sorts largest first; <code>slice(1:3)</code> keeps rows 1 to 3.</li>
<li><code>mutate(new = ...)</code> adds a column computed row by row.</li>
<li><code>group_by(g)</code> splits the rows by the values of <code>g</code>; the next <code>summarize(name = ...)</code> collapses each group to one row. <code>n()</code> counts the rows of a group.</li>
</ul>
<p>Order matters: a column dropped by <code>select()</code> is gone for every later step, and a <code>summarize()</code> before <code>group_by()</code> collapses the whole table to one row. For example, the share of late riders by mode among commuters whose trip takes at least 30 minutes:</p>""",
        data=r"""<p>The exercises use the orders data, one row per delivery order:</p>
<table class="schema"><thead><tr><th>column</th><th>value</th></tr></thead><tbody>
<tr><td><code>order_id</code></td><td>101 to 160</td></tr>
<tr><td><code>tier</code></td><td>membership tier: <code>"Basic"</code>, <code>"Silver"</code> or <code>"Gold"</code> (20 orders each)</td></tr>
<tr><td><code>dist_km</code></td><td>delivery distance in kilometres</td></tr>
<tr><td><code>wait_min</code></td><td>wait in minutes</td></tr>
<tr><td><code>on_time</code></td><td><code>"Yes"</code> when the wait was at most 22 minutes, else <code>"No"</code></td></tr>
<tr><td><code>rating</code></td><td>customer rating from 1 to 5; three orders have no rating (<code>NA</code>)</td></tr>
</tbody></table>""",
        focus=dict(setup="commuters",
                   code='commuters |>\n  filter(commute_min >= 30) |>\n  group_by(mode) |>\n  summarize(n = n(), prop_late = mean(late == "Yes"))',
                   output='# A tibble: 2 × 3\n  mode      n prop_late\n  <chr> <int>     <dbl>\n1 Bike      4     0.25 \n2 Bus      39     0.410'),
        items=[
            dict(key="top-gold", title="The three longest Gold waits", level="Easy", setup="orders",
                 prompt=r"""<p>Fill the four blanks so that <code>top_gold</code> holds the three Gold orders with the longest waits, longest first, with only the columns <code>order_id</code>, <code>dist_km</code> and <code>wait_min</code>.</p>""",
                 template='top_gold <- {{1}} |>\n  filter({{2}}) |>\n  {{3}}(desc(wait_min)) |>\n  slice(1:3) |>\n  {{4}}(order_id, dist_km, wait_min)\ntop_gold',
                 parts=['orders_df', 'tier == "Gold"', 'arrange', 'select'],
                 targets=["top_gold"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>Filter first, so that <code>slice(1:3)</code> takes the top three among Gold orders and not among all 60. <code>==</code> compares (one <code>=</code> names an argument), and <code>"Gold"</code> needs quotes. <code>select()</code> can come last because no later step needs <code>tier</code>.</p>"""),
            dict(key="wait-by-tier", title="Mean wait in each tier", level="Easy", setup="orders",
                 prompt=r"""<p>Make <code>wait_by_tier</code>: one row per tier with the columns <code>tier</code>, <code>mean_wait</code> (the mean of <code>wait_min</code>) and <code>n</code> (the number of orders).</p>""",
                 template='wait_by_tier <- orders_df |>\n  {{1}}\nwait_by_tier',
                 parts=['group_by(tier) |>\n  summarize(mean_wait = mean(wait_min), n = n())'],
                 targets=["wait_by_tier"], fixtures=[FX_ORDERS],
                 editorial=r"""<p><code>group_by(tier)</code> then <code>summarize()</code> gives one row per tier, sorted alphabetically (Basic, Gold, Silver). Without <code>group_by()</code>, <code>summarize()</code> returns a single row for all 60 orders.</p>"""),
            dict(key="late-by-mode", title="Conditional proportions", level="Normal", setup="commuters",
                 prompt=r"""<p>Make <code>late_by_mode</code>: one row per <code>mode</code> with the column <code>prop_late</code> giving \(\mathbb{P}(\text{late}\mid\text{mode})\). Then make <code>bus_given_late</code>: a one-row table with the column <code>prop_bus</code> giving \(\mathbb{P}(\text{Bus}\mid\text{late})\).</p>""",
                 template='late_by_mode <- commuters |>\n  {{1}}\nbus_given_late <- commuters |>\n  {{2}}\nlate_by_mode\nbus_given_late',
                 parts=['group_by(mode) |>\n  summarize(prop_late = mean(late == "Yes"))', 'filter(late == "Yes") |>\n  summarize(prop_bus = mean(mode == "Bus"))'],
                 targets=["late_by_mode", "bus_given_late"], fixtures=[FX_COMMUTERS],
                 editorial=r"""<p>The conditioning group determines which rows stay in scope or form groups, and the target event goes inside <code>mean()</code>. For \(\mathbb{P}(\text{late}\mid\text{mode})\), group by <code>mode</code> and average <code>late == "Yes"</code>: 0.16 for cyclists and 0.4 for bus riders. For \(\mathbb{P}(\text{Bus}\mid\text{late})\), keep only the 36 late commuters and average <code>mode == "Bus"</code>: \(28/36 \approx 0.778\). The two conditional proportions answer different questions and are not equal.</p>"""),
            dict(key="long-orders", title="Mean wait of long deliveries per tier", level="Normal", setup="orders",
                 prompt=r"""<p>An order is long when <code>dist_km</code> is at least 5. Make <code>long_waits</code>: for each tier, the mean wait of its long orders only, in a column <code>avg_wait</code>.</p>""",
                 template='long_waits <- orders_df |>\n  {{1}}\nlong_waits',
                 parts=['filter(dist_km >= 5) |>\n  group_by(tier) |>\n  summarize(avg_wait = mean(wait_min))'],
                 targets=["long_waits"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>The rows to drop are the short orders, so <code>filter()</code> comes before <code>summarize()</code>. Two pipelines that look close give other numbers: <code>summarize(avg_wait = mean(dist_km &gt;= 5))</code> is the proportion of long orders, and adding a <code>mutate(long = dist_km &gt;= 5)</code> column without filtering on it keeps every order in the mean.</p>"""),
            dict(key="fix-pipeline", title="Fix a broken pipeline", level="Normal", setup="commuters",
                 prompt=r"""<p>This pipeline is meant to return the mean commute of bus riders as a single number, but it has four mistakes (including a misplaced, redundant <code>group_by()</code>):</p>
<pre><code class="language-r">commuters |&gt;
  select(mode == Bus) |&gt;
  summarize(avg = mean("commute_min")) |&gt;
  group_by(mode) |&gt;
  pull(avg)</code></pre>
<p>Replace the middle steps cleanly in two blanks so that <code>bus_avg</code> is that mean.</p>""",
                 template='bus_avg <- commuters |>\n  {{1}} |>\n  {{2}} |>\n  pull(avg)\nbus_avg',
                 parts=['filter(mode == "Bus")', 'summarize(avg = mean(commute_min))'],
                 targets=["bus_avg"], fixtures=[FX_COMMUTERS],
                 editorial=r"""<p>The four mistakes: <code>select()</code> picks columns whereas keeping rows requires <code>filter()</code>; unquoted <code>Bus</code> is read as an object name; <code>mean("commute_min")</code> tries to average text and returns <code>NA</code>; and <code>group_by(mode)</code> fails after <code>summarize()</code> collapses the table (besides being unnecessary once only bus riders remain).</p>"""),
            dict(key="in-and-na", title="Two tiers at once, and missing ratings", level="Normal", setup="orders",
                 prompt=r"""<p>Set <code>gs_rating</code> to a one-row table with the column <code>avg</code>: the mean <code>rating</code> of the Gold and Silver orders, skipping the missing ratings.</p>""",
                 template='gs_rating <- orders_df |>\n  filter({{1}}) |>\n  summarize(avg = {{2}})\ngs_rating',
                 parts=['tier %in% c("Gold", "Silver")', 'mean(rating, na.rm = TRUE)'],
                 targets=["gs_rating"], fixtures=['orders_df$rating <- c(rep(c(1, 5), times = 29), NA, NA)'],
                 editorial=r"""<p><code>tier %in% c("Gold", "Silver")</code> is <code>TRUE</code> when the tier is either one. <code>tier == c("Gold", "Silver")</code> compares row 1 with <code>"Gold"</code>, row 2 with <code>"Silver"</code>, row 3 with <code>"Gold"</code> again, and so on, so it keeps only the Gold and Silver rows that happen to line up with the repeated pair; which rows those are depends on the row order. One <code>NA</code> makes <code>mean()</code> return <code>NA</code>; <code>na.rm = TRUE</code> drops the missing values first.</p>"""),
            dict(key="nested", title="The same pipeline without the pipe", level="Normal", setup="orders",
                 prompt=r"""<p>Without using <code>|&gt;</code>, make <code>med_tbl</code>: the median wait of each tier in a column <code>med_wait</code>, sorted from the largest median to the smallest. Then make <code>sorted_orders</code>: all of <code>orders_df</code> sorted by <code>tier</code> alphabetically and, within a tier, by <code>dist_km</code> from largest to smallest.</p>""",
                 template='med_tbl <- arrange(\n  summarize({{1}}, med_wait = {{2}}),\n  {{3}}\n)\nsorted_orders <- {{4}}\nmed_tbl\nhead(sorted_orders, 3)',
                 parts=['group_by(orders_df, tier)', 'median(wait_min)', 'desc(med_wait)', 'arrange(orders_df, tier, desc(dist_km))'],
                 targets=["med_tbl", "sorted_orders"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>Since <code>df |&gt; f(x)</code> is <code>f(df, x)</code>, a pipeline read from the top is a nested call read from the inside out: <code>group_by()</code> is innermost and <code>arrange()</code> outermost. <code>arrange()</code> sorts by its first column and breaks ties with the next one.</p>"""),
            dict(key="ontime-share", title="On-time share by tier, best first", level="Hard", setup="orders",
                 prompt=r"""<p>Make <code>ontime_tbl</code> with one row per tier and the columns <code>tier</code>, <code>prop_on_time</code> (proportion with <code>on_time == "Yes"</code>), and <code>prop_fast</code> (proportion with a wait under 15 minutes), sorted by <code>prop_on_time</code> from largest to smallest.</p>""",
                 hint=r"""<p>Inside <code>summarize()</code>, the mean of a logical condition is a proportion; sort the summarized rows last.</p>""",
                 template='ontime_tbl <- orders_df |>\n  {{1}}\nontime_tbl',
                 parts=['group_by(tier) |>\n  summarize(prop_on_time = mean(on_time == "Yes"),\n            prop_fast = mean(wait_min < 15)) |>\n  arrange(desc(prop_on_time))'],
                 targets=["ontime_tbl"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>Group by <code>tier</code>, summarize both logical comparisons with <code>mean()</code>, then sort with <code>arrange(desc(prop_on_time))</code>. Sorting before <code>summarize()</code> would be undone, because summary rows come out in alphabetical order of <code>tier</code>.</p>"""),
            dict(kind="concept", key="order-matters", title="Which pipelines work?", level="Normal",
                 prompt=r"""<p>Which of these give the mean wait of Gold orders, and why do the others fail?</p>
<pre><code class="language-r">orders_df |&gt; select(wait_min) |&gt; filter(tier == "Gold") |&gt; summarize(m = mean(wait_min))   # (a)
orders_df |&gt; filter(tier == "Gold") |&gt; select(wait_min) |&gt; summarize(m = mean(wait_min))   # (b)
orders_df |&gt; group_by(tier) |&gt; filter(tier == "Gold") |&gt; summarize(m = mean(wait_min))   # (c)
orders_df |&gt; filter(tier == "Gold") |&gt; mean(wait_min)                                    # (d)</code></pre>""",
                 answer=r"""<p>(b) and (c) work. (a) fails because <code>select(wait_min)</code> drops <code>tier</code>, so the filter cannot find it. (c) keeps one group, Gold, and summarizes it. (d) passes the whole data frame to <code>mean()</code> as its first argument; <code>mean()</code> is not a dplyr verb, and it returns <code>NA</code> with a warning.</p>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="plots", title="Plots with ggplot2",
        aliases=[],
        intro=r"""<p>A ggplot is data plus mappings plus a geometry. <code>aes()</code> maps columns to positions and colors; the <code>geom_</code> layer sets how each row or group is drawn. Which geometry fits depends on the variable types:</p>
<table class="schema"><thead><tr><th>variables</th><th>geometry</th></tr></thead><tbody>
<tr><td>one numerical</td><td><code>geom_histogram()</code>, <code>geom_density()</code>, <code>geom_boxplot()</code></td></tr>
<tr><td>one categorical</td><td><code>geom_bar()</code> (counts)</td></tr>
<tr><td>numerical by categorical</td><td><code>geom_boxplot()</code> with the category on <code>x</code></td></tr>
<tr><td>two categorical</td><td><code>geom_bar(position = "fill")</code> with one on <code>x</code> and one on <code>fill</code>: each bar shows conditional proportions</td></tr>
<tr><td>two numerical</td><td><code>geom_point()</code></td></tr>
</tbody></table>
<p>An argument inside <code>aes()</code> maps a column; the same argument given to the geom outside <code>aes()</code> sets a fixed value for every point. <code>labs()</code> only writes titles: it does not check that they match the mappings. Mapping <code>color = tier</code> inside <code>aes()</code> colors each tier separately with a legend:</p>""",
        focus=dict(setup="orders",
                   code='ggplot(orders_df, aes(x = dist_km, y = wait_min, color = tier)) +\n  geom_point() +\n  labs(x = "Distance (km)", y = "Wait (min)")',
                   output='[draws a scatter plot colored by tier]'),
        items=[
            dict(key="histogram", title="The distribution of commute times", level="Easy", setup="commuters",
                 prompt=r"""<p>Make <code>p</code>, a histogram of <code>commute_min</code> for all commuters with bins 5 minutes wide, with the two modes in different fill colors.</p>""",
                 template='p <- ggplot(commuters, aes(x = {{1}}, fill = {{2}})) +\n  {{3}}\np',
                 parts=['commute_min', 'mode', 'geom_histogram(binwidth = 5)'],
                 check=r'''c(if (!identical(.geoms(p), "GeomBar") || !inherits(p$layers[[1]]$stat, "StatBin")) "Use one layer, geom_histogram().",
  if (length(p$layers) && !identical(p$layers[[1]]$stat_params$binwidth, 5)) "Set binwidth = 5 in geom_histogram().",
  if (!identical(.aes_of(p, "x"), "commute_min")) "Map commute_min to x.",
  if (!identical(.aes_of(p, "fill"), "mode")) "Map mode to fill.")''',
                 editorial=r"""<p>A histogram needs only <code>x</code>: it counts the rows in each 5-minute bin. Mapping <code>mode</code> to <code>fill</code> stacks the two modes inside each bin, and the bus riders sit about 8 minutes to the right of the cyclists.</p>"""),
            dict(key="box-by-tier", title="Wait times by tier", level="Easy", setup="orders",
                 prompt=r"""<p>Make <code>p</code>, a plot of the distribution of <code>wait_min</code> in each tier, with the tiers on the x-axis.</p>""",
                 template='p <- ggplot(orders_df, aes(x = {{1}}, y = {{2}})) +\n  {{3}}\np',
                 parts=['tier', 'wait_min', 'geom_boxplot()'],
                 check=r'''c(if (!identical(.geoms(p), "GeomBoxplot")) "Use one layer, geom_boxplot().",
  if (!identical(.aes_of(p, "x"), "tier")) "Map tier to x.",
  if (!identical(.aes_of(p, "y"), "wait_min")) "Map wait_min to y.")''',
                 editorial=r"""<p>A numerical variable split by a categorical one: one box per tier, with the median line, the quartiles as the box edges, and the points beyond 1.5 IQR drawn alone.</p>"""),
            dict(key="fill-bars", title="On-time share within each tier", level="Normal", setup="orders",
                 prompt=r"""<p>Make <code>p</code>, a bar chart with one bar per tier, where each bar is split into the proportions of on-time and late orders of that tier (every bar has height 1).</p>""",
                 template='p <- ggplot(orders_df, aes(x = {{1}}, fill = {{2}})) +\n  {{3}}\np',
                 parts=['tier', 'on_time', 'geom_bar(position = "fill")'],
                 check=r'''c(if (!identical(.geoms(p), "GeomBar")) "Use one layer, geom_bar().",
  if (identical(.geoms(p), "GeomBar") && !inherits(p$layers[[1]]$position, "PositionFill")) "Give geom_bar() the argument position = \"fill\" so each bar has height 1.",
  if (!identical(.aes_of(p, "x"), "tier")) "Map tier to x.",
  if (!identical(.aes_of(p, "fill"), "on_time")) "Map on_time to fill.")''',
                 editorial=r"""<p>Two categorical variables. <code>position = "fill"</code> stretches every bar to height 1, so a bar shows the conditional proportions \(\mathbb{P}(\text{on time}\mid\text{tier})\); stacked counts would mix the tier sizes into the picture. Swapping <code>x</code> and <code>fill</code> conditions on the other variable instead.</p>"""),
            dict(key="fix-labels", title="Fix the labels and the color", level="Normal", setup="orders",
                 prompt=r"""<p>This scatter plot of wait against distance has its axis titles swapped and was meant to draw every point in dark blue:</p>
<pre><code class="language-r">ggplot(orders_df, aes(x = dist_km, y = wait_min, color = "darkblue")) +
  geom_point() +
  labs(x = "Wait (min)", y = "Distance (km)")</code></pre>
<p>Fix both mistakes in <code>p</code>.</p>""",
                 template='p <- ggplot(orders_df, aes(x = dist_km, y = wait_min)) +\n  {{1}} +\n  {{2}}\np',
                 parts=['geom_point(color = "darkblue")', 'labs(x = "Distance (km)", y = "Wait (min)")'],
                 check=r'''lab <- function(a) { v <- p$labels[[a]]; if (is.null(v)) "" else as.character(v) }
col <- if (length(p$layers)) p$layers[[1]]$aes_params$colour else NULL
c(if (!identical(.geoms(p), "GeomPoint")) "Use one layer, geom_point().",
  if (!is.na(.aes_of(p, "colour"))) "Take color out of aes(): inside aes() it maps a constant to a legend.",
  if (is.null(col) || !identical(col, "darkblue")) "Give geom_point() the fixed color \"darkblue\".",
  if (!grepl("dist", lab("x"), ignore.case = TRUE)) "The x title should describe distance (km).",
  if (!grepl("wait", lab("y"), ignore.case = TRUE)) "The y title should describe the wait (min).")''',
                 editorial=r"""<p>Inside <code>aes()</code>, <code>color = "darkblue"</code> maps a column whose every value is the text "darkblue"; ggplot gives that one category its first default color (red) and a legend. A fixed color goes to the geom, outside <code>aes()</code>. <code>labs()</code> titles should name the variables that <code>aes()</code> put on each axis.</p>"""),
            dict(kind="concept", key="bar-mean", title="Bars cannot show a mean here", level="Normal",
                 prompt=r"""<p>Why does <code>ggplot(orders_df, aes(x = tier, y = wait_min)) + geom_bar(position = "fill")</code> fail to show the mean wait of each tier?</p>""",
                 answer=r"""<p><code>geom_bar()</code> counts rows: it draws one bar per <code>x</code> value with height equal to the count, and it does not accept a <code>y</code> mapping (R stops with an error saying <code>stat_count()</code> must only have an x or y aesthetic). To show the means, compute them first with <code>group_by(tier) |&gt; summarize(m = mean(wait_min))</code> and draw them with <code>geom_col(aes(x = tier, y = m))</code>; to show the whole distribution, use <code>geom_boxplot()</code>.</p>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="probability", title="Probability with R",
        aliases=["coding-probability", "intro-prob", "box-models", "distributions-parameters-probabilities",
                 "mutually-exclusive-vs-independent", "reading-cdfs", "ev-var-sd"],
        intro=r"""<p>When a probability has a named distribution, R computes it exactly; when it does not, we simulate the box model and count. For \(X\sim\mathrm{Binomial}(n,p)\), the number of successes in \(n\) independent draws with replacement:</p>
<ul>
<li><code>dbinom(k, size = n, prob = p)</code> is \(\mathbb{P}(X = k)\), and <code>pbinom(k, size = n, prob = p)</code> is \(\mathbb{P}(X\le k)\).</li>
<li>\(\mathbb{P}(X\ge k) = 1-\mathbb{P}(X\le k-1)\), so "at least \(k\)" is <code>1 - pbinom(k - 1, ...)</code>; a range is <code>sum(dbinom(a:b, ...))</code>.</li>
<li>Draws without replacement from a box with \(m\) good and \(n\) other tickets, \(k\) draws: <code>dhyper(x, m = m, n = n, k = k)</code>. The argument <code>n</code> is the number of other tickets, not the total.</li>
</ul>
<p>To simulate, put the tickets in a vector, draw with <code>sample(box, size, replace = TRUE)</code>, repeat with <code>replicate()</code>, and take <code>mean()</code> of the event. Each draw of the box has to be one equally likely outcome: the sum of two dice is two draws from <code>1:6</code>, added, and not one draw from <code>2:12</code>, because a sum of 7 happens in 6 ways and a sum of 2 in only 1. Exactly 2 and at most 2 heads in 4 fair coin tosses, then the chance that two dice sum to 7, by simulation (exactly \(6/36\approx 0.167\)):</p>""",
        focus=dict(setup="plain",
                   code='dbinom(2, size = 4, prob = 0.5)\npbinom(2, size = 4, prob = 0.5)\nset.seed(1)\nsums <- replicate(10000, sum(sample(1:6, size = 2, replace = TRUE)))\nmean(sums == 7)',
                   output='[1] 0.375\n[1] 0.6875\n[1] 0.1655'),
        items=[
            dict(key="binom-four", title="Exactly, at most, at least, between", level="Easy", setup="plain",
                 prompt=r"""<p>Each of 10 bus riders is late with probability 0.4, independently. Let \(X\) be the number who are late. Set <code>p_exact</code> \(=\mathbb{P}(X=3)\), <code>p_at_most</code> \(=\mathbb{P}(X\le 3)\), <code>p_at_least</code> \(=\mathbb{P}(X\ge 4)\), and <code>p_between</code> \(=\mathbb{P}(2\le X\le 5)\).</p>""",
                 template='p_exact <- {{1}}\np_at_most <- {{2}}\np_at_least <- {{3}}\np_between <- {{4}}\nc(p_exact, p_at_most, p_at_least, p_between)',
                 parts=['dbinom(3, size = 10, prob = 0.4)', 'pbinom(3, size = 10, prob = 0.4)', '1 - pbinom(3, size = 10, prob = 0.4)', 'sum(dbinom(2:5, size = 10, prob = 0.4))'],
                 targets=["p_exact", "p_at_most", "p_at_least", "p_between"],
                 editorial=r"""<p>\(\mathbb{P}(X\ge 4)\) and \(\mathbb{P}(X\le 3)\) are complements, so the third answer is one minus the second, about 0.618. A common slip is <code>1 - pbinom(4, ...)</code>, which is \(\mathbb{P}(X\ge 5)\).</p>"""),
            dict(key="sensor-crate", title="Draws without replacement", level="Normal", setup="plain",
                 prompt=r"""<p>A crate holds 25 sensors: 15 pass calibration and 10 fail. We draw 8 without replacement. Set <code>p_five</code> to the probability that exactly 5 of the 8 pass, and <code>p_six_up</code> to the probability that at least 6 pass.</p>""",
                 template='p_five <- {{1}}\np_six_up <- {{2}}\nc(p_five, p_six_up)',
                 parts=['dhyper(5, m = 15, n = 10, k = 8)', 'sum(dhyper(6:8, m = 15, n = 10, k = 8))'],
                 targets=["p_five", "p_six_up"],
                 editorial=r"""<p>Without replacement, each draw changes the box, so the count is hypergeometric: \(\mathbb{P}(5\text{ pass}) = \binom{15}{5}\binom{10}{3}/\binom{25}{8}\approx 0.333\). In <code>dhyper()</code>, <code>n = 10</code> is the number of failing sensors; writing <code>n = 25</code> describes a crate of 40.</p>"""),
            dict(key="first-defect", title="The first defect on the fourth test", level="Normal", setup="plain",
                 prompt=r"""<p>Sensors are tested one at a time; each is defective with probability 0.2, independently. Set <code>p_fourth</code> to the probability that the first defective sensor is the fourth one tested, and <code>mean_tests</code> to the expected number of tests up to and including the first defect.</p>""",
                 template='p_fourth <- {{1}}\nmean_tests <- {{2}}\nc(p_fourth, mean_tests)',
                 parts=['(1 - 0.2)^3 * 0.2', '1 / 0.2'],
                 targets=["p_fourth", "mean_tests"],
                 editorial=r"""<p>The first defect is on test 4 exactly when tests 1 to 3 pass and test 4 fails: \(0.8^3\cdot 0.2 = 0.1024\). This count of tests is geometric, not binomial: the number of trials is not fixed in advance, and the expected number of tests is \(1/p = 5\).</p>"""),
            dict(key="dice-product", title="The product of two four-sided dice", level="Normal", setup="plain",
                 prompt=r"""<p>Simulate 10000 rolls of two fair four-sided dice (faces 1 to 4) and store the product of each pair in <code>products</code>. Then set <code>p_four</code> to the proportion of products equal to 4.</p>""",
                 template='set.seed(20)\nproducts <- replicate(10000, {{1}})\np_four <- mean(products == 4)\np_four',
                 parts=['sample(1:4, size = 1) * sample(1:4, size = 1)'],
                 targets=["p_four"], tol=0.015,
                 check=r'''if (length(products) != 10000 || !all(products %in% c(1, 2, 3, 4, 6, 8, 9, 12, 16))) "Every product should be one of 1, 2, 3, 4, 6, 8, 9, 12, 16: multiply two separate rolls of 1:4." else character(0)''',
                 editorial=r"""<p>One draw from <code>1:16</code> would make every integer from 1 to 16 equally likely (including 5 and 7, which no product of two dice can produce) and give product 4 probability \(1/16\). Multiplying two separate rolls gives each of the 16 pairs probability \(1/16\), so only \((1,4)\), \((2,2)\), and \((4,1)\) give 4 and the simulated proportion lands near \(3/16 = 0.1875\).</p>"""),
            dict(key="three-dice", title="The sum of three dice", level="Normal", setup="plain",
                 prompt=r"""<p>Someone simulates the sum of three fair six-sided dice with <code>sample(3:18, size = 1)</code>. Write a correct simulation of 10000 sums in <code>sums</code>, and set <code>p_ten</code> to the proportion equal to 10.</p>""",
                 template='set.seed(3)\nsums <- replicate(10000, {{1}})\np_ten <- mean(sums == 10)\np_ten',
                 parts=['sum(sample(1:6, size = 3, replace = TRUE))'],
                 targets=["p_ten"], tol=0.015,
                 check=r'''if (length(sums) != 10000 || !all(sums %in% 3:18)) "Every sum should be between 3 and 18." else if (mean(sums == 3) > 0.02) "A sum of 3 needs three 1s (probability 1/216); roll three dice and add them." else character(0)''',
                 editorial=r"""<p><code>sample(3:18, size = 1)</code> gives every sum probability \(1/16\), whereas a sum of 3 requires three ones (1 way in 216) and a sum of 10 occurs in 27 ways (\(27/216 = 0.125\)). Rolling three dice with <code>replace = TRUE</code> (a die can repeat a face) and adding them matches the true box model.</p>"""),
            dict(key="coffee-box", title="A box model for the coffee claim", level="Normal", setup="plain",
                 prompt=r"""<p>A roaster claims that 80% of tasters prefer Blend A. Under that claim, simulate 2000 samples of 50 tasters: build <code>box</code> so that drawing from it gives <code>"A"</code> with probability 0.8 and <code>"B"</code> otherwise, draw 50 with replacement, and count the A's. Set <code>p_low</code> to the proportion of samples with 34 or fewer A's.</p>""",
                 template='set.seed(8)\nbox <- {{1}}\ncounts <- replicate(2000, {{2}})\np_low <- mean(counts <= 34)\np_low',
                 parts=['c("A", "A", "A", "A", "B")', 'sum(sample(box, size = 50, replace = TRUE) == "A")'],
                 targets=["p_low"], tol=0.015,
                 check=r'''c(if (!is.character(box) || abs(mean(box == "A") - 0.8) > 1e-9) "The box should be 80% \"A\" tickets, for example c(\"A\", \"A\", \"A\", \"A\", \"B\").",
  if (length(counts) != 2000 || max(counts) > 50) "Each count should be the number of A's in one sample of 50.")''',
                 editorial=r"""<p>Any box with 80% A tickets works, such as four A's and one B, because draws are with replacement: every draw faces the same box, matching <code>pbinom(34, 50, 0.8)</code> \(\approx 0.031\). Drawing without replacement from 80 A's and 20 B's would model a finite population of 100 tasters instead of independent draws with \(p = 0.8\).</p>"""),
            dict(key="pmf-ev", title="Expected value and variance from a CDF", level="Normal", setup="plain",
                 prompt=r"""<p>A discrete random variable \(X\) has CDF \(F(x)=0\) for \(x&lt;-2\), \(0.10\) on \([-2,1)\), \(0.50\) on \([1,4)\), \(0.80\) on \([4,5)\), and \(1\) for \(x\ge 5\). Its possible values are the jump points. Set <code>p</code> to the probabilities of the values in <code>x</code>, then compute <code>ev</code> \(=\mathbb{E}[X]\) and <code>var_x</code> \(=\mathrm{Var}(X)\).</p>""",
                 template='x <- c(-2, 1, 4, 5)\np <- {{1}}\nev <- {{2}}\nvar_x <- {{3}}\nc(ev, var_x)',
                 parts=['c(0.10, 0.40, 0.30, 0.20)', 'sum(x * p)', 'sum((x - ev)^2 * p)'],
                 targets=["p", "ev", "var_x"],
                 editorial=r"""<p>Each probability is the size of the jump of \(F\) at that value: \(0.10\), \(0.50-0.10\), \(0.80-0.50\), \(1-0.80\). Then \(\mathbb{E}[X]=\sum x\,\mathbb{P}(X=x)=2.4\) and \(\mathrm{Var}(X)=\sum (x-2.4)^2\,\mathbb{P}(X=x)=4.84\). Between jumps the CDF is flat, so \(\mathbb{P}(X=2)=0\).</p>"""),
            dict(key="attendance", title="Shift and scale, checked by simulation", level="Hard", setup="plain",
                 prompt=r"""<p>Each of 72 students attends a review session with probability \(5/6\), independently, and 4 teaching assistants always attend. Let \(T\) be the total attendance. Set <code>ev_T</code> and <code>sd_T</code> to the exact \(\mathbb{E}[T]\) and \(\mathrm{SD}(T)\), then simulate 10000 values of \(T\) in <code>totals</code> with <code>rbinom()</code> and check that <code>mean(totals)</code> and <code>sd(totals)</code> come out close.</p>""",
                 hint=r"""<p>Separate the random Binomial student count \(S\) from the constant \(+4\) TAs before computing expectation and SD.</p>""",
                 template='ev_T <- {{1}}\nsd_T <- {{2}}\nset.seed(72)\ntotals <- {{3}}\nc(ev_T, sd_T, mean(totals), sd(totals))',
                 parts=['72 * 5/6 + 4', 'sqrt(72 * 5/6 * 1/6)', 'rbinom(10000, size = 72, prob = 5/6) + 4'],
                 targets=["ev_T", "sd_T"],
                 check=r'''if (length(totals) != 10000 || abs(mean(totals) - 64) > 0.2 || abs(sd(totals) - sqrt(10)) > 0.2) "totals should hold 10000 simulated values of T: the binomial count plus 4." else character(0)''',
                 editorial=r"""<p>\(T = S + 4\) with \(S\sim\mathrm{Binomial}(72,5/6)\). Then \(\mathbb{E}[T]=72\cdot\tfrac56+4=64\) and \(\mathrm{SD}(T)=\mathrm{SD}(S)=\sqrt{72\cdot\tfrac56\cdot\tfrac16}=\sqrt{10}\approx 3.16\): a shift moves the center and not the spread. For \(aX+b\) in general, \(\mathbb{E}=a\,\mathbb{E}[X]+b\) and \(\mathrm{SD}=|a|\,\mathrm{SD}(X)\).</p>"""),
            dict(kind="concept", key="me-vs-indep", title="Mutually exclusive or independent?", level="Normal",
                 prompt=r"""<p>Two fair dice are rolled. \(A\): the first die shows 1 or 2. \(B\): the sum is even. Are \(A\) and \(B\) mutually exclusive, independent, both, or neither? Can two events with positive probability be both?</p>""",
                 answer=r"""<p>Independent and not mutually exclusive. \(\mathbb{P}(A)=1/3\) and \(\mathbb{P}(B)=1/2\). Whatever the first die shows, the second die makes the sum even with probability \(1/2\), so \(\mathbb{P}(A\cap B)=1/6=\mathbb{P}(A)\,\mathbb{P}(B)\). The roll (1, 1) is in both, so they are not mutually exclusive. Two events with positive probability cannot be both: mutually exclusive means \(\mathbb{P}(A\cap B)=0\), but independence needs \(\mathbb{P}(A\cap B)=\mathbb{P}(A)\,\mathbb{P}(B)&gt;0\).</p>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="inference", title="Bootstrap intervals and hypothesis tests",
        aliases=["finals-code-reading"],
        intro=r"""<p>The <code>infer</code> package writes every interval and test as the same four steps: <code>specify()</code> names the variables, <code>hypothesize()</code> states the null (tests only), <code>generate()</code> makes many simulated datasets, and <code>calculate()</code> turns each one into a statistic. What changes from problem to problem is the kind of data we generate:</p>
<ul>
<li>A bootstrap interval resamples the data with replacement: <code>generate(reps, type = "bootstrap")</code>, then <code>get_ci(level = 0.95, type = "percentile")</code> takes the middle 95% of the bootstrap statistics.</li>
<li>A test about one proportion draws new samples from the box of the null: <code>hypothesize(null = "point", p = 0.8)</code> then <code>generate(reps, type = "draw")</code>.</li>
<li>A test of no difference between two groups shuffles the group labels: <code>hypothesize(null = "independence")</code> then <code>generate(reps, type = "permute")</code>.</li>
</ul>
<p>The observed statistic is the same pipeline without <code>hypothesize()</code> and <code>generate()</code>. The p-value is the proportion of null statistics at least as extreme as the observed one: <code>get_p_value(obs_stat, direction)</code>, or by hand <code>summarize(p_value = mean(stat &gt;= obs))</code>. For a two-sided test we double the smaller tail. In <code>calculate(stat = "diff in means", order = c("B", "A"))</code>, the statistic is the mean of group B minus the mean of group A.</p>
<p>For example, a 90% interval for the median of the 40 clinic waiting times in <code>waits</code>:</p>""",
        focus=dict(setup="inference",
                   code='set.seed(1)\nwaits |>\n  specify(response = wait) |>\n  generate(reps = 500, type = "bootstrap") |>\n  calculate(stat = "median") |>\n  get_ci(level = 0.90, type = "percentile")',
                   output='# A tibble: 1 × 2\n  lower_ci upper_ci\n     <dbl>    <dbl>\n1     12.9     19.9'),
        items=[
            dict(key="normal-approx", title="The Normal approximation for a sample mean", level="Normal", setup="plain",
                 prompt=r"""<p>Clinic waiting times have population mean 24 minutes and SD 12 minutes, skewed right. For a random sample of \(n=144\) patients, set <code>se</code> to the standard error of the sample mean, <code>p_over_26</code> to the Normal approximation of \(\mathbb{P}(\bar X&gt;26)\), and <code>n_third</code> to the sample size that makes a 95% interval one third as wide.</p>""",
                 template='se <- {{1}}\np_over_26 <- {{2}}\nn_third <- {{3}}\nc(se, p_over_26, n_third)',
                 parts=['12 / sqrt(144)', '1 - pnorm(26, mean = 24, sd = se)', '144 * 3^2'],
                 targets=["se", "p_over_26", "n_third"],
                 editorial=r"""<p>The sample mean has SE \(\sigma/\sqrt n = 12/12 = 1\), and by the Central Limit Theorem its distribution is close to Normal even though single waits are skewed, so \(\mathbb{P}(\bar X&gt;26)\approx 1-\Phi(2)\approx 0.0228\). An interval's width is proportional to \(1/\sqrt n\); a third of the width needs \(\sqrt n\) three times larger, so \(n = 9\cdot 144 = 1296\).</p>"""),
            dict(key="obs-prop", title="The observed proportion", level="Easy", setup="inference",
                 prompt=r"""<p>In <code>tasters</code>, each of 50 rows is one taster and <code>pref</code> is <code>"A"</code> or <code>"B"</code>. Make <code>obs_prop</code>, the sample proportion preferring A, with <code>specify()</code> and <code>calculate()</code>.</p>""",
                 template='obs_prop <- tasters |>\n  specify({{1}}) |>\n  calculate({{2}})\nobs_prop',
                 parts=['response = pref, success = "A"', 'stat = "prop"'],
                 targets=["obs_prop"], fixtures=['tasters$pref[1:5] <- "B"'],
                 editorial=r"""<p>For a categorical response, <code>specify()</code> needs <code>success</code> to know which level counts; the statistic <code>"prop"</code> is then \(\hat p = 34/50 = 0.68\).</p>"""),
            dict(key="coffee-test", title="Testing the 80% claim", level="Normal", setup="inference",
                 prompt=r"""<p>Test \(H_0\colon p = 0.8\) against \(H_A\colon p\neq 0.8\) for <code>tasters</code> (<code>pref == "A"</code>). Compute the observed proportion <code>obs_p</code>, build <code>null_dist</code> from 1000 samples drawn under the null, and set <code>p_two</code> to a one-row table whose column <code>p_value</code> is the two-sided p-value.</p>""",
                 template='obs_p <- tasters |>\n  summarize(p = mean(pref == "A")) |>\n  pull(p)\nset.seed(50)\nnull_dist <- tasters |>\n  specify(response = pref, success = "A") |>\n  {{1}} |>\n  {{2}} |>\n  calculate(stat = "prop")\np_two <- null_dist |>\n  summarize(p_value = {{3}})\np_two',
                 parts=['hypothesize(null = "point", p = 0.8)', 'generate(reps = 1000, type = "draw")', '2 * mean(stat <= obs_p)'],
                 targets=["p_two"], tol=0.03, fixtures=['tasters$pref <- rep(c("A", "B"), times = c(46, 4))'],
                 check=r'''if (abs(mean(null_dist$stat) - 0.8) > 0.02) "The null distribution should be centered at 0.8: draw from the null with hypothesize(null = \"point\", p = 0.8) and type = \"draw\"." else character(0)''',
                 editorial=r"""<p>The null distribution is centered at the claimed 0.8, not at the observed \(\hat p = 0.68\): we ask how often a world where the claim is true produces a proportion at least as far from 0.8 as ours. The lower tail is about 0.03 and doubling it gives about 0.06, so at \(\alpha=0.05\) we fail to reject, and at \(\alpha=0.10\) we reject. Calling <code>get_p_value(null_dist, obs_stat = obs_p, direction = "two-sided")</code> works on both lower and upper tails automatically (note on the hidden fixture where \(\hat p > 0.8\), you would also compare <code>stat &gt;= obs_p</code> or use <code>get_p_value()</code>).</p>"""),
            dict(key="perm-test", title="A permutation test for the bootcamp", level="Normal", setup="inference",
                 prompt=r"""<p>In <code>bootcamp</code>, 40 students were randomly assigned to a <code>group</code> (<code>"bootcamp"</code> or <code>"control"</code>) and took a test (<code>score</code>). Compute <code>obs_diff</code>, the bootcamp mean minus the control mean, then the null distribution of that difference from 1000 shuffles, and <code>p_val</code>, the p-value for \(H_A\): the bootcamp raises the mean score.</p>""",
                 template='obs_diff <- bootcamp |>\n  specify(response = score, explanatory = group) |>\n  calculate(stat = "diff in means", order = {{1}})\nset.seed(1996)\nnull_diffs <- bootcamp |>\n  specify(response = score, explanatory = group) |>\n  {{2}} |>\n  generate(reps = 1000, type = "permute") |>\n  calculate(stat = "diff in means", order = c("bootcamp", "control"))\np_val <- get_p_value(null_diffs, obs_stat = obs_diff, direction = {{3}})\nobs_diff\np_val',
                 parts=['c("bootcamp", "control")', 'hypothesize(null = "independence")', '"greater"'],
                 targets=["obs_diff", "p_val"], tol=0.01,
                 editorial=r"""<p>Under the null the group label has nothing to do with the score, so shuffling the labels gives differences that could have happened by the random assignment alone. The observed difference is 7.2 points and few shuffles reach it, so the p-value is small. The order <code>c("bootcamp", "control")</code> makes a positive difference favor the bootcamp, which is why the direction is <code>"greater"</code>; with the order reversed the same evidence sits in the lower tail.</p>"""),
            dict(key="boot-ci", title="A percentile interval for a mean", level="Normal", setup="inference",
                 prompt=r"""<p><code>waits</code> holds 40 clinic waiting times (<code>wait</code>, in minutes), skewed right. Make <code>ci</code>, a 95% percentile bootstrap interval for the mean wait, from 1000 resamples.</p>""",
                 template='set.seed(6)\nci <- waits |>\n  specify(response = wait) |>\n  {{1}} |>\n  {{2}} |>\n  {{3}}\nci',
                 parts=['generate(reps = 1000, type = "bootstrap")', 'calculate(stat = "mean")', 'get_ci(level = 0.95, type = "percentile")'],
                 targets=["ci"], tol=0.6,
                 editorial=r"""<p>Each resample has 40 rows drawn with replacement from the 40 waits, and its mean is one bootstrap statistic. The middle 95% of the 1000 means is the interval, about 17.4 to 26.1 minutes. More resamples make the endpoints more stable but do not make the interval narrower: its width comes from the sample size, 40.</p>"""),
            dict(key="paired-gain", title="Paired gains", level="Hard", setup="inference",
                 prompt=r"""<p>In <code>rehab</code>, each of 12 patients has a score <code>before</code> and <code>after</code> a program. Make <code>gain_ci</code>, a 95% percentile bootstrap interval for the mean gain (after minus before) from 1000 resamples, and set <code>excludes_zero</code> to <code>TRUE</code> or <code>FALSE</code> by comparing <code>gain_ci</code> with 0.</p>""",
                 hint=r"""<p>The 12 patients are the units, so resample patients, not single scores: add the column <code>gain</code> with <code>mutate()</code> first, then bootstrap its mean. Extract endpoints via <code>summarize(lower_ci &gt; 0 | upper_ci &lt; 0) |&gt; pull()</code>.</p>""",
                 template='set.seed(5)\ngain_ci <- rehab |>\n  {{1}}\nexcludes_zero <- {{2}}\ngain_ci\nexcludes_zero',
                 parts=['mutate(gain = after - before) |>\n  specify(response = gain) |>\n  generate(reps = 1000, type = "bootstrap") |>\n  calculate(stat = "mean") |>\n  get_ci(level = 0.95, type = "percentile")', 'gain_ci |>\n  summarize(out = lower_ci > 0 | upper_ci < 0) |>\n  pull(out)'],
                 targets=["gain_ci", "excludes_zero"], tol=0.4,
                 fixtures=['rehab$after <- rehab$before + rep(c(-4, 4), times = 6)'],
                 editorial=r"""<p>The before and after scores of one patient are linked, so the comparison happens inside each patient: the gain. Treating the two columns as two independent groups would add the differences between patients to the noise. The interval, about 2.7 to 5.5, does not contain 0, which matches rejecting \(H_0\colon\) mean gain \(=0\) at the 5% level.</p>"""),
            dict(kind="concept", key="infer-bugs", title="Four bugs in two infer pipelines", level="Hard",
                 prompt=r"""<p>An analyst wants a 95% bootstrap interval for the proportion of patients who improved, and a test of independence between <code>arm</code> (<code>"treated"</code> or <code>"control"</code>) and <code>improved</code> (<code>"yes"</code> or <code>"no"</code>) with an observed difference treated minus control of <code>obs_diff = 0.14</code>. Find the four mistakes.</p>
<pre><code class="language-r">ci &lt;- trial |&gt;
  specify(response = improved, success = "yes") |&gt;
  hypothesize(null = "point", p = 0.5) |&gt;
  generate(reps = 2000, type = "bootstrap") |&gt;
  calculate(stat = "prop") |&gt;
  get_ci(level = 0.95)

null_dist &lt;- trial |&gt;
  specify(response = improved, explanatory = arm, success = "yes") |&gt;
  hypothesize(null = "independence") |&gt;
  generate(reps = 1000, type = "draw") |&gt;
  calculate(stat = "diff in props")

null_dist |&gt;
  visualize() |&gt;
  shade_p_value(obs_stat = obs_diff, direction = "both")</code></pre>""",
                 answer=r"""<ol>
<li>An interval estimates \(p\) from the data and assumes no null, so <code>hypothesize()</code> does not belong in the first pipeline.</li>
<li>A null of independence is simulated by shuffling the labels: <code>type = "permute"</code>, not <code>"draw"</code>.</li>
<li>Without <code>order</code>, <code>calculate()</code> takes the levels alphabetically, control minus treated, the opposite sign of <code>obs_diff</code>. Add <code>order = c("treated", "control")</code>.</li>
<li><code>shade_p_value()</code> is a ggplot layer, so it joins <code>visualize()</code> with <code>+</code>, not <code>|&gt;</code>.</li>
</ol>"""),
            dict(kind="concept", key="p-meaning", title="What a p-value is not", level="Normal",
                 prompt=r"""<p>A supplier claims 98% of pods are defect-free (\(H_0\colon p=0.98\), \(H_A\colon p&lt;0.98\)). A sample gives a p-value of 0.0784. Someone writes: "Since 0.0784 &gt; 0.05, we accept \(H_0\), and there is a 7.84% chance that the claim is true." What is wrong, and what are the Type I and Type II errors here?</p>""",
                 answer=r"""<p>The p-value is computed assuming the claim is true: it is the probability of data at least this far below 98% if \(p=0.98\), not the probability that \(p=0.98\). A large p-value means the data are consistent with the claim, so we fail to reject \(H_0\); that is weaker than accepting it. A Type I error is concluding the pods are worse than claimed when the claim is true; a Type II error is failing to detect that they are worse when they are. Raising \(\alpha\) from 0.05 to 0.10 makes Type I errors more likely and Type II errors less likely.</p>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="regression", title="Linear regression and test error",
        aliases=["prediction-case-studies", "prediction-extra-practice"],
        intro=r"""<p><code>lm(y ~ x1 + x2, data = train)</code> finds the coefficients that make the mean squared residual, \(\frac1n\sum (y_i-\hat y_i)^2\), as small as possible. A categorical predictor with \(k\) levels becomes \(k-1\) indicator columns; the level left out, the first in alphabetical order, is the baseline, and each indicator's coefficient is that level's shift from the baseline when the other predictors are held fixed.</p>
<p>To judge a model as a predictor we score it on rows it did not see. With <code>Y_hat</code> the predictions on the test set and <code>Y_bar</code> the mean of the training response:</p>
\[ \mathrm{MSE} = \operatorname{mean}\big((Y-\hat Y)^2\big),\qquad \mathrm{RMSE}=\sqrt{\mathrm{MSE}},\qquad R^2 = 1-\frac{\mathrm{MSE}}{\operatorname{mean}\big((Y-\bar Y)^2\big)}. \]
<p>\(R^2\) compares the model with always predicting the training mean. The simplest case, one predictor, on the orders data:</p>""",
        data=r"""<p>Several exercises use the apartments data, one row per apartment: <code>district</code> (four levels), <code>sqft</code>, <code>transit_min</code> (minutes to transit) and <code>rent</code> in dollars. <code>apt_train</code> (80 rows) and <code>apt_test</code> (20 rows) are a random split of it.</p>""",
        focus=dict(setup="orders",
                   code='m <- lm(wait_min ~ dist_km, data = orders_df)\ncoef(m)\npredict(m, newdata = data.frame(dist_km = c(2, 6)))',
                   output='(Intercept)     dist_km \n   5.430472    2.760963 \n       1        2 \n10.95240 21.99625'),
        items=[
            dict(key="fit-coef", title="Fit the model and read the baseline", level="Easy", setup="orders",
                 prompt=r"""<p>Fit <code>m_wait</code>, a linear model of <code>wait_min</code> on <code>dist_km</code> and <code>tier</code> using <code>orders_df</code>, and set <code>n_coef</code> to its number of coefficients. Which tier is the baseline?</p>""",
                 template='m_wait <- lm({{1}}, data = orders_df)\nn_coef <- {{2}}\ncoef(m_wait)\nn_coef',
                 parts=['wait_min ~ dist_km + tier', 'length(coef(m_wait))'],
                 targets=["m_wait", "n_coef"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>Four coefficients: the intercept, the slope of <code>dist_km</code>, and indicators for Gold and Silver. Basic comes first alphabetically and has no indicator, so it is the baseline: the intercept is the predicted wait of a Basic order 0 km away, and <code>tierGold</code> is how much shorter a Gold wait is than a Basic wait at the same distance.</p>"""),
            dict(key="gold-silver", title="Gold minus Silver at the same distance", level="Normal", setup="orders",
                 prompt=r"""<p>With <code>m_wait</code>, the model of <code>wait_min</code> on <code>dist_km</code> and <code>tier</code> (refitted in the first line), predict the wait of a Gold order and of a Silver order, both 4 km away, with <code>predict()</code>. Set <code>gap</code> to Gold minus Silver.</p>""",
                 template='m_wait <- lm(wait_min ~ dist_km + tier, data = orders_df)\nnew_orders <- data.frame(dist_km = c(4, 4), tier = c("Gold", "Silver"))\npreds <- {{1}}\ngap <- {{2}}\npreds\ngap',
                 parts=['predict(m_wait, newdata = new_orders)', 'preds[1] - preds[2]'],
                 targets=["gap"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>The two predictions share the intercept and the distance term, which cancel, so the gap is <code>tierGold - tierSilver</code> \(\approx -3.11-(-0.98) = -2.13\) minutes whatever the distance. That is why the lines for the tiers in this model are parallel.</p>"""),
            dict(key="cor-slope", title="Correlation and the least-squares slope", level="Normal", setup="orders",
                 prompt=r"""<p>Using <code>dplyr</code> on <code>orders_df</code>, set <code>r</code> to the correlation of <code>dist_km</code> and <code>wait_min</code>, and <code>slope</code> to the least-squares slope of <code>wait_min</code> on <code>dist_km</code> computed from \(r\) and the two standard deviations, \(b_1 = r\,s_y/s_x\). It should equal the <code>dist_km</code> coefficient in <code>lm(wait_min ~ dist_km, data = orders_df)</code>.</p>""",
                 template='stats_tbl <- orders_df |>\n  {{1}}\nr <- stats_tbl |> pull(r)\nslope <- stats_tbl |> pull(slope)\nc(r, slope)',
                 parts=['summarize(r = cor(dist_km, wait_min),\n            slope = r * sd(wait_min) / sd(dist_km))'],
                 targets=["r", "slope"], fixtures=[FX_ORDERS],
                 editorial=r"""<p>The correlation has no units; multiplying by \(s_y/s_x\) puts it in minutes per kilometre. The formula also shows why <code>lm(dist_km ~ wait_min)</code> has slope \(r\,s_x/s_y\), which is not \(1/b_1\) unless \(|r|=1\).</p>"""),
            dict(key="split", title="Split into training and test rows", level="Easy", setup="apartments",
                 prompt=r"""<p>Shuffle <code>apartments</code> (100 rows) and split it into <code>train</code>, the first 80 shuffled rows, and <code>test</code>, the other 20, so no apartment is in both.</p>""",
                 template='set.seed(10)\nshuffled <- {{1}}\ntrain_rows <- seq(from = 1, to = 80)\ntrain <- {{2}}\ntest <- {{3}}\nc(nrow(train), nrow(test))',
                 parts=['slice_sample(apartments, replace = FALSE, n = nrow(apartments))', 'slice(shuffled, train_rows)', 'slice(shuffled, -train_rows)'],
                 targets=["train", "test"],
                 editorial=r"""<p>Shuffling first makes the split random; slicing the first 80 rows of the unshuffled table would put whatever order the file had into the split. A negative index keeps every row except those, so <code>train</code> and <code>test</code> never share an apartment, which keeps the test score honest.</p>"""),
            dict(key="test-score", title="Test MSE, RMSE and R²", level="Normal", setup="apartments",
                 prompt=r"""<p>Fit <code>m_rent</code> on <code>apt_train</code>, predicting <code>rent</code> from <code>sqft</code>, <code>transit_min</code> and <code>district</code>. Then make <code>scores</code>, a one-row table with the test <code>MSE</code>, <code>RMSE</code> and <code>R2</code> computed on <code>apt_test</code>.</p>""",
                 template='m_rent <- lm({{1}}, data = apt_train)\nY_bar <- apt_train |> summarize(m = mean(rent)) |> pull(m)\nscores <- apt_test |>\n  mutate(Y_hat = {{2}}) |>\n  summarize(MSE = {{3}},\n            RMSE = sqrt(MSE),\n            R2 = {{4}})\nscores',
                 parts=['rent ~ sqft + transit_min + district', 'predict(m_rent, newdata = apt_test)', 'mean((rent - Y_hat)^2)', '1 - MSE / mean((rent - Y_bar)^2)'],
                 targets=["scores"], fixtures=[FX_APTS],
                 editorial=r"""<p><code>predict(m_rent, newdata = apt_test)</code> uses the coefficients learned on the training rows; <code>predict(m_rent)</code> without <code>newdata</code> would return the 80 training predictions. \(R^2\) uses the training mean <code>Y_bar</code> as the baseline prediction, the best constant we could have chosen before seeing the test rows.</p>"""),
            dict(key="overfit", title="Overfitting with a high-degree polynomial", level="Hard", setup="apartments",
                 prompt=r"""<p>Use only the first 15 training rows, <code>small_train</code>. Fit <code>m1</code>, rent on <code>sqft</code>, and <code>m6</code>, rent on a degree-6 polynomial in <code>sqft</code>. Make <code>mse_tbl</code>, a one-row table with the columns <code>train_1</code>, <code>train_6</code> (MSE on <code>small_train</code>) and <code>test_1</code>, <code>test_6</code> (MSE on <code>apt_test</code>). Which model overfits?</p>""",
                 hint=r"""<p><code>predict(model)</code> gives predictions on the rows the model was fitted to, and <code>predict(model, newdata = apt_test)</code> on the test rows. Add all four prediction columns with <code>mutate()</code> on the right table before summarizing; then combine the two summaries with <code>data.frame()</code>.</p>""",
                 template='small_train <- slice(apt_train, 1:15)\nm1 <- lm(rent ~ sqft, data = small_train)\nm6 <- {{1}}\ntrain_mse <- small_train |>\n  mutate(Y_hat_1 = predict(m1), Y_hat_6 = predict(m6)) |>\n  summarize(train_1 = mean((rent - Y_hat_1)^2), train_6 = mean((rent - Y_hat_6)^2))\ntest_mse <- apt_test |>\n  {{2}}\nmse_tbl <- data.frame(train_mse, test_mse)\nmse_tbl',
                 parts=['lm(rent ~ poly(sqft, 6), data = small_train)', 'mutate(Y_hat_1 = predict(m1, newdata = apt_test),\n         Y_hat_6 = predict(m6, newdata = apt_test)) |>\n  summarize(test_1 = mean((rent - Y_hat_1)^2), test_6 = mean((rent - Y_hat_6)^2))'],
                 targets=["mse_tbl"], tol=1,
                 editorial=r"""<p>The degree-6 polynomial has a lower training MSE (it can bend toward the 15 points) and a much higher test MSE: it follows the noise of those 15 apartments and swings wildly for sizes between and beyond them. That is overfitting. Training MSE always goes down as we add terms, so only the test MSE can tell the two models apart.</p>"""),
            dict(key="interaction", title="An interaction adds slopes", level="Normal", setup="orders",
                 prompt=r"""<p>Fit <code>m_int</code> so the slope of <code>dist_km</code> may differ by <code>tier</code>, set <code>n_int</code> to its number of coefficients, and compute <code>slope_basic</code> and <code>slope_gold</code>, the fitted distance slopes for Basic and Gold orders.</p>""",
                 template='m_int <- lm({{1}}, data = orders_df)\nb <- coef(m_int)\nn_int <- length(b)\nslope_basic <- {{2}}\nslope_gold <- {{3}}\nc(n_int, slope_basic, slope_gold)',
                 parts=['wait_min ~ dist_km * tier', 'b["dist_km"]', 'b["dist_km"] + b["dist_km:tierGold"]'],
                 targets=["m_int", "n_int", "slope_basic", "slope_gold"], fixtures=[FX_ORDERS],
                 editorial=r"""<p><code>dist_km * tier</code> expands to <code>dist_km + tier + dist_km:tier</code>: an intercept, one baseline distance slope, two tier shifts, and two slope changes, giving six coefficients. Basic is the baseline tier so its slope is <code>dist_km</code>; adding the interaction term <code>dist_km:tierGold</code> gives the distance slope for Gold orders.</p>"""),
            dict(kind="concept", key="reg-edges", title="Edge cases of lm() and predict()", level="Hard",
                 prompt=r"""<ol>
<li>What does <code>lm()</code> report for the slope if every training row has the same <code>dist_km</code>?</li>
<li>What happens if the test data has a tier, <code>"Platinum"</code>, that never appears in the training data?</li>
<li>Rents are converted from dollars to euros (multiply by 0.92) and floor areas from square feet to square metres (divide by 10.76). What happens to the slope, the MSE and \(R^2\)?</li>
<li>Why is <code>lm(sqft ~ rent)</code> not the inverse of <code>lm(rent ~ sqft)</code>?</li>
</ol>""",
                 answer=r"""<ol>
<li>The slope is <code>NA</code>: with no spread in \(x\) there is no way to tell how \(y\) changes with it, and the model predicts \(\bar y\) for every row.</li>
<li><code>predict()</code> stops with an error saying the factor has a new level: the model has no coefficient for it.</li>
<li>The slope is in euros per square metre: \(0.92\times 10.76\) times the old slope. The MSE is in squared euros, so it is multiplied by \(0.92^2\). \(R^2\) has no units and stays the same.</li>
<li>Each fit makes its own vertical residuals small: one measures errors in rent, the other in square feet. The two lines coincide only when \(|r|=1\).</li>
</ol>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="classification", title="Logistic regression and classification",
        aliases=[],
        intro=r"""<p>To predict a 0/1 outcome we model its probability. Logistic regression makes the log-odds linear, \(\log\frac{p}{1-p} = b_0+b_1x_1+b_2x_2\), so the probability is</p>
\[ \hat p = \frac{1}{1+e^{-(b_0+b_1x_1+b_2x_2)}}, \]
<p>always between 0 and 1. <code>glm(y ~ x1 + x2, data = train, family = "binomial")</code> fits it; <code>predict(model, newdata = test, type = "response")</code> returns \(\hat p\), and without <code>type = "response"</code> it returns the log-odds. A class comes from a threshold: <code>ifelse(p_hat &gt; 0.5, 1, 0)</code>. Comparing classes with the truth gives the counts TP, FP, TN, FN, and from them</p>
\[ \mathrm{MCR}=\frac{FP+FN}{TP+FP+TN+FN},\qquad \text{Precision}=\frac{TP}{TP+FP},\qquad \text{Recall}=\frac{TP}{TP+FN}. \]
<p>The churn data: one row per customer, <code>months_active</code>, <code>support_tickets</code>, and <code>churned</code> (1 if the customer left). <code>churn_train</code> has 200 rows and <code>churn_test</code> 100. Log-odds and probabilities for customers with 0 and 4 support tickets:</p>""",
        focus=dict(setup="churn",
                   code='m <- glm(churned ~ support_tickets, data = churn_train, family = "binomial")\nnew <- data.frame(support_tickets = c(0, 4))\npredict(m, newdata = new)\npredict(m, newdata = new, type = "response")',
                   output='         1          2 \n-2.0506321  0.4389099 \n        1         2 \n0.1139885 0.6079993'),
        items=[
            dict(key="churn-prob", title="One customer's churn probability", level="Easy", setup="churn",
                 prompt=r"""<p>Fit <code>m_churn</code> on <code>churn_train</code>, predicting <code>churned</code> from <code>months_active</code> and <code>support_tickets</code>. Set <code>p_new</code> to the predicted churn probability of a customer with 10 active months and 5 tickets using <code>predict()</code>, and <code>p_formula</code> to the same number from the coefficients and the formula above.</p>""",
                 template='m_churn <- glm({{1}}, data = churn_train, family = "binomial")\nnew_customer <- data.frame(months_active = 10, support_tickets = 5)\np_new <- {{2}}\nb <- coef(m_churn)\np_formula <- {{3}}\nc(p_new, p_formula)',
                 parts=['churned ~ months_active + support_tickets', 'predict(m_churn, newdata = new_customer, type = "response")', '1 / (1 + exp(-(b["(Intercept)"] + b["months_active"] * 10 + b["support_tickets"] * 5)))'],
                 targets=["m_churn", "p_new", "p_formula"], fixtures=[FX_CHURN],
                 editorial=r"""<p>The linear part is \(b_0+10\,b_1+5\,b_2\), the log-odds; the formula turns it into a probability. At threshold 0.5 this customer is predicted to churn exactly when the log-odds is positive.</p>"""),
            dict(key="confusion", title="Confusion counts and rates", level="Normal", setup="churn",
                 prompt=r"""<p>With the model of the previous exercise (refitted in the first line), classify the test customers at threshold 0.5 and make <code>rates</code>: one row with <code>TP</code>, <code>FP</code>, <code>TN</code>, <code>FN</code>, <code>MCR</code>, <code>Precision</code> and <code>Recall</code>, where a positive is a churn.</p>""",
                 template='m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")\nrates <- churn_test |>\n  mutate(p_hat = {{1}},\n         decision = {{2}}) |>\n  summarize(TP = {{3}},\n            FP = sum(churned == 0 & decision == 1),\n            TN = sum(churned == 0 & decision == 0),\n            FN = sum(churned == 1 & decision == 0)) |>\n  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),\n         Precision = {{4}},\n         Recall = TP / (TP + FN))\nrates',
                 parts=['predict(m_churn, newdata = churn_test, type = "response")', 'ifelse(p_hat > 0.5, 1, 0)', 'sum(churned == 1 & decision == 1)', 'TP / (TP + FP)'],
                 targets=["rates"], fixtures=[FX_CHURN],
                 editorial=r"""<p>A true positive is a customer who churned and was predicted to churn: both conditions joined with <code>&amp;</code>, counted with <code>sum()</code>. Precision divides by everyone we flagged; recall divides by everyone who churned. Here 22 of 37 flagged customers churned (precision 0.59) and we caught 22 of 33 churners (recall 0.67).</p>"""),
            dict(key="threshold", title="Raising the threshold", level="Hard", setup="churn",
                 prompt=r"""<p>Repeat the previous exercise at threshold 0.7 and store the row in <code>rates_70</code> (keeping all seven columns <code>TP</code>, <code>FP</code>, <code>TN</code>, <code>FN</code>, <code>MCR</code>, <code>Precision</code>, <code>Recall</code>). Then set <code>precision_up</code> and <code>recall_up</code> to <code>TRUE</code> or <code>FALSE</code> comparing threshold 0.7 with <code>rates_50</code>.</p>""",
                 hint=r"""<p>A higher threshold flags fewer customers; compare <code>rates_70</code> and <code>rates_50</code> using <code>pull()</code>.</p>""",
                 template='m_churn <- glm(churned ~ months_active + support_tickets, data = churn_train, family = "binomial")\nrates_50 <- churn_test |>\n  mutate(p_hat = predict(m_churn, newdata = churn_test, type = "response"),\n         decision = ifelse(p_hat > 0.5, 1, 0)) |>\n  summarize(TP = sum(churned == 1 & decision == 1),\n            FP = sum(churned == 0 & decision == 1),\n            TN = sum(churned == 0 & decision == 0),\n            FN = sum(churned == 1 & decision == 0)) |>\n  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),\n         Precision = TP / (TP + FP),\n         Recall = TP / (TP + FN))\nrates_70 <- churn_test |>\n  {{1}}\nprecision_up <- {{2}}\nrecall_up <- {{3}}\nrates_70\nc(precision_up, recall_up)',
                 parts=['mutate(p_hat = predict(m_churn, newdata = churn_test, type = "response"),\n         decision = ifelse(p_hat > 0.7, 1, 0)) |>\n  summarize(TP = sum(churned == 1 & decision == 1),\n            FP = sum(churned == 0 & decision == 1),\n            TN = sum(churned == 0 & decision == 0),\n            FN = sum(churned == 1 & decision == 0)) |>\n  mutate(MCR = (FP + FN) / (TP + FP + TN + FN),\n         Precision = TP / (TP + FP),\n         Recall = TP / (TP + FN))', '(rates_70 |> pull(Precision)) > (rates_50 |> pull(Precision))', '(rates_70 |> pull(Recall)) > (rates_50 |> pull(Recall))'],
                 targets=["rates_70", "precision_up", "recall_up"], fixtures=[FX_CHURN],
                 editorial=r"""<p>At 0.7 the model flags only customers with stronger evidence of churn. The flagged group is purer, so precision rises (0.59 to 0.67), while more churners go unflagged, so recall falls (0.67 to 0.30). Raising the threshold shrinks the predicted-positive set, so recall never rises; precision often rises but is not guaranteed to.</p>"""),
            dict(kind="concept", key="odds", title="Reading a logistic coefficient", level="Normal",
                 prompt=r"""<p>A default model <code>glm(default ~ util + income_k, family = "binomial")</code> has slope 0.40 for <code>util</code>. What does \(e^{0.40}\approx 1.49\) mean? What scale does <code>predict()</code> return without <code>type = "response"</code>?</p>""",
                 answer=r"""<p>One more unit of <code>util</code>, with <code>income_k</code> held fixed, adds 0.40 to the log-odds of default, so it multiplies the odds \(p/(1-p)\) by \(e^{0.40}\approx 1.49\): the odds go up by about 49%. The probability does not change by a fixed amount, because the curve is flatter near 0 and 1. Without <code>type = "response"</code>, <code>predict()</code> returns the log-odds, which can be any real number; comparing it with 0.5 is a mistake.</p>"""),
        ],
    ),
    # ------------------------------------------------------------------
    dict(
        id="causation", title="Experiments, confounding and matching",
        aliases=["causation-extra-practice"],
        intro=r"""<p>A causal effect compares the same units under treatment and under control, \(Y_i(1)-Y_i(0)\), and only one of the two is ever observed. In a randomized experiment, chance alone assigns treatment, so the groups are alike on average in everything else and the difference of group means estimates the average treatment effect:</p>
<pre><code class="language-r">df |&gt; group_by(D) |&gt; summarize(mean_Y = mean(Y))</code></pre>
<p>In observational data the treated chose to be treated, and a confounder, a variable that affects both treatment and outcome, can make the raw difference wrong, even reverse its sign. Two ways to compare like with like: stratify (compare within levels of the confounder) or match (pair each treated unit with the most similar control). We check balance with the standardized mean difference of each covariate,</p>
\[ \mathrm{SMD} = \frac{\bar x_{\text{treated}}-\bar x_{\text{control}}}{\sqrt{(s_{\text{treated}}^2+s_{\text{control}}^2)/2}}, \]
<p>and call a covariate balanced when \(|\mathrm{SMD}|&lt;0.1\). In <code>wellness</code>, one row per employee: <code>joined</code> (1 if the employee joined a fitness program), <code>age</code>, baseline <code>fitness</code>, and <code>health</code>, a score a year later. Those who joined started less fit:</p>""",
        focus=dict(setup="causation",
                   code='wellness |>\n  group_by(joined) |>\n  summarize(n = n(), mean_fitness = mean(fitness), mean_health = mean(health))',
                   output='# A tibble: 2 × 4\n  joined     n mean_fitness mean_health\n   <dbl> <int>        <dbl>       <dbl>\n1      0    60         50.0        51.0\n2      1    30         44.3        49.6'),
        items=[
            dict(key="experiment", title="Difference in means in an experiment", level="Easy", setup="causation",
                 prompt=r"""<p>In <code>bootcamp</code>, students were randomly assigned to <code>group</code> <code>"bootcamp"</code> or <code>"control"</code>. Make <code>group_means</code>, the mean <code>score</code> per group in a column <code>mean_score</code>, and <code>ate_hat</code>, the bootcamp mean minus the control mean, with <code>calculate()</code>.</p>""",
                 template='group_means <- bootcamp |>\n  {{1}}\nate_hat <- bootcamp |>\n  specify(response = score, explanatory = group) |>\n  {{2}}\ngroup_means\nate_hat',
                 parts=['group_by(group) |>\n  summarize(mean_score = mean(score))', 'calculate(stat = "diff in means", order = c("bootcamp", "control"))'],
                 targets=["group_means", "ate_hat"], fixtures=['bootcamp$score[1:20] <- bootcamp$score[1:20] - 5'],
                 editorial=r"""<p>Random assignment is what lets us read 7.2 points as the effect of the bootcamp: chance alone assigned students to groups, and the permutation test in the inference section measures how large chance differences get.</p>"""),
            dict(key="simpson", title="Simpson's paradox in a clinic", level="Normal", setup="causation",
                 prompt=r"""<p>In <code>clinic</code>, each row is a patient with <code>severity</code> (<code>"Mild"</code> or <code>"Severe"</code>), <code>treated</code> (<code>"Yes"</code> or <code>"No"</code>) and <code>success</code> (1 or 0). Make <code>pooled</code>, the success rate by <code>treated</code> (column <code>rate</code>), and <code>by_severity</code>, the success rate by <code>severity</code> and <code>treated</code> (columns <code>rate</code> and <code>n</code>). Compare them.</p>""",
                 template='pooled <- clinic |>\n  {{1}}\nby_severity <- clinic |>\n  {{2}}\npooled\nby_severity',
                 parts=['group_by(treated) |>\n  summarize(rate = mean(success))', 'group_by(severity, treated) |>\n  summarize(rate = mean(success), n = n())'],
                 targets=["pooled", "by_severity"],
                 fixtures=['clinic$success[c(19, 20, 121:124)] <- 1'],
                 editorial=r"""<p>Within each severity the treated do better (0.90 vs 0.85 mild, 0.60 vs 0.50 severe), but pooled they do worse (0.66 vs 0.78). Severity is a confounder: 80 of the 100 treated patients were severe, and severe cases succeed less whatever the treatment, so the pooled treated rate is pulled down by who was treated, not by the treatment.</p>"""),
            dict(key="smd", title="Balance before matching", level="Normal", setup="causation",
                 prompt=r"""<p>Make <code>bal</code> with <code>bal.tab()</code> from <code>cobalt</code>: the balance of <code>age</code> and <code>fitness</code> between employees who joined and who did not, with the pooled standard deviation in the denominator. Which covariates are out of balance?</p>""",
                 template='bal <- bal.tab({{1}}, data = wellness,\n               s.d.denom = {{2}}, binary = "std")\nbal',
                 parts=['joined ~ age + fitness', '"pooled"'],
                 check=r'''if (!inherits(bal, "bal.tab")) "bal should be the result of bal.tab()." else {
  s <- bal$Balance; r <- ref$bal$Balance
  if (!identical(sort(rownames(s)), sort(rownames(r)))) "Check balance on age and fitness: the formula is joined ~ age + fitness." else
  if (!.close(s[rownames(r), "Diff.Un"], r$Diff.Un, 1e-6)) "The SMDs differ from the pooled-SD values: use s.d.denom = \"pooled\"." else character(0)
}''',
                 editorial=r"""<p>The SMDs are about \(1.10\) for age and \(-0.67\) for fitness, far beyond 0.1: those who joined are older and less fit. The program group starts from worse fitness, so the raw health difference (49.6 vs 51.0) mixes the program's effect with that head start. A t-test p-value is not used for balance because it shrinks as the sample grows even when the gap stays the same.</p>"""),
            dict(key="match", title="Nearest-neighbor matching", level="Hard", setup="causation",
                 prompt=r"""<p>Match each employee who joined with the most similar non-joiner on <code>age</code> and <code>fitness</code> (one neighbor, with replacement, scaled Euclidean distance) using <code>Match()</code>, and set <code>att_hat</code> to the estimated average effect of joining on <code>health</code> for those who joined.</p>""",
                 hint=r"""<p>Build the covariate matrix with <code>model.matrix(~ age + fitness, data = wellness)</code> and drop its intercept column. The estimand for "those who joined" is <code>"ATT"</code>.</p>""",
                 template='X <- {{1}}\nout <- with(wellness,\n  Match(Y = {{2}},\n        Tr = {{3}},\n        X = X,\n        estimand = {{4}},\n        M = 1,\n        replace = TRUE,\n        Weight = 1))\natt_hat <- out[["est"]]\natt_hat',
                 parts=['model.matrix(~ age + fitness, data = wellness)[, -1]', 'health', 'joined', '"ATT"'],
                 targets=["att_hat"], fixtures=['wellness$health <- wellness$health + 2 * wellness$joined'],
                 editorial=r"""<p>The raw comparison indicates joiners end about 1.4 points less healthy; after matching on age and fitness the estimate is about \(+3.7\) points. The sign flips because joiners started less fit, and fitness drives later health. Matching only balances measured covariates: an unmeasured confounder, such as motivation, can still bias the estimate.</p>"""),
            dict(kind="concept", key="dag-roles", title="Confounder, mediator or collider?", level="Normal",
                 prompt=r"""<p>Baseline fitness affects both joining the program and later health. Joining raises weekly steps, which improve later health. Joining and later health both affect winning a year-end health award. For the total effect of joining on later health, classify baseline fitness, weekly steps and the award, and say which ones belong in a regression or matching.</p>""",
                 answer=r"""<p>Baseline fitness is a confounder: adjust for it. Weekly steps are a mediator: the effect travels through them, so adjusting for them removes part of the effect we want. The award is a collider (two arrows point into it): adjusting for it, for example by studying only award winners, creates a link between joining and health that is not causal.</p>"""),
            dict(kind="concept", key="before-after", title="Before and after a bike lane", level="Normal",
                 prompt=r"""<p>Daily riders on a street were 1200 and 1600 in the two months before a protected bike lane opened, and 2400 and 2200 in the two months after. What is the before-and-after difference, and why can it not be read as the lane's effect on its own? What would a difference in differences add?</p>""",
                 answer=r"""<p>The difference is \(2300-1400=900\) riders. Everything else that changed between the two periods (weather, season, a new employer) is mixed into it. A difference in differences also tracks a similar street without a lane over the same months and subtracts its change, \((\text{after}_T-\text{before}_T)-(\text{after}_C-\text{before}_C)\), which removes changes common to both streets; it assumes the two streets would have changed in parallel without the lane.</p>"""),
        ],
    ),
]

# Plausible wrong answers, each with the misconception it represents. The check
# script runs them and requires every one to fail.
WRONG = {
    "late-by-mode": [(['group_by(late) |>\n  summarize(prop_late = mean(mode == "Bus"))', 'filter(late == "Yes") |>\n  summarize(prop_bus = mean(mode == "Bus"))'],
                      "conditions on the wrong variable")],
    "top-gold": [(['orders_df', 'tier == "Gold"', 'arrange', 'filter'], "select() and filter() confused")],
    "long-orders": [(['group_by(tier) |>\n  summarize(avg_wait = mean(dist_km >= 5))'], "averages the condition instead of filtering on it")],
    "in-and-na": [(['tier == c("Gold", "Silver")', 'mean(rating, na.rm = TRUE)'], "== against a vector recycles"),
                  (['tier %in% c("Gold", "Silver")', 'mean(rating)'], "forgets na.rm, gets NA")],
    "nested": [(['group_by(orders_df, tier)', 'median(wait_min)', 'med_wait', 'arrange(orders_df, tier, dist_km)'], "ascending instead of desc()")],
    "histogram": [(['commute_min', 'mode', 'geom_bar()'], "bar chart of a numerical variable")],
    "normal-approx": [(['12 / 144', '1 - pnorm(26, mean = 24, sd = se)', '144 * 3'], "SD over n, and n scaled by 3 instead of 9")],
    "cor-slope": [(['summarize(r = cor(dist_km, wait_min),\n            slope = r * sd(dist_km) / sd(wait_min))'], "SD ratio upside down")],
    "fill-bars": [(['tier', 'on_time', 'geom_bar()'], "stacked counts, not proportions")],
    "fix-labels": [(['geom_point(aes(color = "darkblue"))', 'labs(x = "Distance (km)", y = "Wait (min)")'], "constant inside aes()")],
    "binom-four": [(['dbinom(3, size = 10, prob = 0.4)', 'pbinom(3, size = 10, prob = 0.4)', '1 - pbinom(4, size = 10, prob = 0.4)', 'sum(dbinom(2:5, size = 10, prob = 0.4))'], "off-by-one complement")],
    "sensor-crate": [(['dhyper(5, m = 15, n = 25, k = 8)', 'sum(dhyper(6:8, m = 15, n = 25, k = 8))'], "n as the total, not the other tickets")],
    "dice-product": [(['sample(1:16, size = 1)'], "one draw from the range of products")],
    "three-dice": [(['sample(3:18, size = 1)'], "one draw from the range of sums")],
    "coffee-box": [(['c("A", "B")', 'sum(sample(box, size = 50, replace = TRUE) == "A")'], "a 50% box")],
    "coffee-test": [(['hypothesize(null = "point", p = 0.8)', 'generate(reps = 1000, type = "draw")', '2 * mean(stat >= obs_p)'], "doubles the wrong tail")],
    "perm-test": [(['c("bootcamp", "control")', 'hypothesize(null = "independence")', '"less"'], "wrong direction for the order")],
    "paired-gain": [(['mutate(gain = after - before) |>\n  specify(response = gain) |>\n  generate(reps = 1000, type = "bootstrap") |>\n  calculate(stat = "mean") |>\n  get_ci(level = 0.95, type = "percentile")', 'gain_ci |>\n  summarize(out = lower_ci < 0) |>\n  pull(out)'], "decision rule reversed")],
    "gold-silver": [(['predict(m_wait, newdata = new_orders)', 'preds[2] - preds[1]'], "Silver minus Gold")],
    "split": [(['slice_sample(apartments, replace = FALSE, n = nrow(apartments))', 'slice(apartments, train_rows)', 'slice(apartments, -train_rows)'], "slices the unshuffled table")],
    "test-score": [(['rent ~ sqft + transit_min + district', 'predict(m_rent)', 'mean((rent - Y_hat)^2)', '1 - MSE / mean((rent - Y_bar)^2)'], "training predictions on the test rows")],
    "confusion": [(['predict(m_churn, newdata = churn_test, type = "response")', 'ifelse(p_hat > 0.5, 1, 0)', 'sum(churned == 1 & decision == 1)', 'TP / (TP + FN)'], "precision and recall confused"),
                  (['predict(m_churn, newdata = churn_test)', 'ifelse(p_hat > 0.5, 1, 0)', 'sum(churned == 1 & decision == 1)', 'TP / (TP + FP)'], "log-odds compared with 0.5")],
    "simpson": [(['group_by(treated) |>\n  summarize(rate = mean(success))', 'group_by(treated) |>\n  summarize(rate = mean(success), n = n())'], "no stratification")],
    "smd": [(['joined ~ age + fitness', '"treated"'], "treated-group SD in the denominator")],
    "match": [(['model.matrix(~ age + fitness, data = wellness)[, -1]', 'health', 'joined', '"ATE"'], "estimates the ATE instead of the ATT")],
}
for _sec in SECTIONS:
    for _it in _sec["items"]:
        if _it["key"] in WRONG:
            _it["wrong"] = [w for w in WRONG[_it["key"]]]

# Within a section, tasks run from Easy to Normal to Hard (stable within a level).
_RANK = {"Easy": 0, "Normal": 1, "Hard": 2}
for _sec in SECTIONS:
    _sec["items"].sort(key=lambda it: _RANK[it["level"]])
