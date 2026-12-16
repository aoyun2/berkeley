"""Build the Stat 20 Fall 2026 final-review exercise page from the official extras.

python -B scripts/exercise_pages/build_stat20_final.py [--fetch]

The Stat 20 extras (https://stat20.berkeley.edu/fall-2026/extras/) are licensed
CC BY 4.0. This script copies their questions, answers and R exercises word for
word, with attribution, into one page. With --fetch it downloads the extras
again; otherwise it uses scripts/exercise_pages/stat20_extras/ (the last fetch).

Each R exercise becomes an editor: the official starter's setup lines are
locked and the answer goes in the blank. A run is checked against the official
expected output when that output is text and not random.
"""
import base64
import html
import json
import os
import re
import sys
import urllib.request
from urllib.parse import urljoin

from bs4 import BeautifulSoup, NavigableString

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "stat20_extras")
OUT = os.path.join(ROOT, "semesters", "2026-fall", "stat20", "handouts", "final-review")
BASE = "https://stat20.berkeley.edu/fall-2026/extras/"
ASSET_VERSION = "20261216a"
STORAGE_PREFIX = "stat20_fa26_final_v5_"

# Course order within each group: R coding first, then concept & probability.
R_EXTRAS = [
    ("coding-basics", "Coding basics"),
    ("summarization_code", "Summarization and coding"),
    ("data-wrangling", "Data wrangling"),
    ("coding-probability", "Coding probability"),
    ("prediction-case-studies", "Prediction case studies"),
    ("prediction-extra-practice", "Prediction extra practice"),
    ("causation-extra-practice", "Causation extra practice"),
    ("finals-r-drills", "Finals R drills"),
]
CONCEPT_EXTRAS = [
    ("types-of-claims", "Types of claims"),
    ("data-types-data-frames", "Data types and data frames"),
    ("intro-prob", "Intro to probability"),
    ("box-models", "Box models"),
    ("mutually-exclusive-vs-independent", "Mutually exclusive vs. independent"),
    ("distributions-parameters-probabilities", "Distributions, parameters, probabilities"),
    ("reading-cdfs", "Reading CDFs"),
    ("ev-var-sd", "Expected value, variance and SD"),
    ("finals-code-reading", "Finals code reading (infer, cobalt, MatchIt)"),
]
EXTRAS = R_EXTRAS + CONCEPT_EXTRAS
R_SLUGS = {s for s, _ in R_EXTRAS}
CUSTOM_SLUGS = {"finals-r-drills", "finals-code-reading"}

RANDOM_HINT = re.compile(r"will be different|will look a little different|close to|random|for example|usually", re.I)

# Official answers that do not answer their own question (checked 2026-12-11).
ANSWER_FIXES = {
    # "Use rep() to make a box ... 20 tickets marked "X" and 20 tickets marked "O"."
    "coding-probability-13": 'c(rep("X", 20), rep("O", 20))',
}
# Official setup code rewritten without calls the Fall 2026 notes do not teach
# (same values and types, so the official expected outputs still match).
SETUP_FIXES = {
    'as.integer(format(date, "%Y"))': '1900L + as.POSIXlt(date)$year',
}
PLACEHOLDER = re.compile(r"YOUR CODE|_{3,}|\.\.\.")


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    for slug, _ in EXTRAS:
        if slug in CUSTOM_SLUGS:
            continue
        with urllib.request.urlopen(BASE + slug + ".html", timeout=60) as r:
            data = r.read()
        with open(os.path.join(CACHE, slug + ".html"), "wb") as f:
            f.write(data)


def decode_cell(script):
    raw = "".join(script.get_text().split())
    return json.loads(base64.b64decode(raw))


def code_text(tag):
    return tag.get_text().rstrip("\n")


ALTERNATIVE = re.compile(r"also works|alternative|one line|\bor\b|instead|same (result|answer)|equivalent|could also|another way", re.I)


def answer_code(details):
    """The answer's code: every code block, except blocks offered as another way to write the same thing."""
    box = details.find(class_="answer-box") or details
    blocks, between = [], ""
    for el in box.descendants:
        if getattr(el, "name", None) == "pre" and el.find_parent(class_="cell-output") is None \
                and "sourceCode" in " ".join(el.get("class") or []):
            if blocks and ALTERNATIVE.search(between):
                break
            blocks.append(code_text(el))
            between = ""
        elif getattr(el, "name", None) == "p":
            between += " " + el.get_text(" ", strip=True)
    return "\n\n".join(blocks) if blocks else None


def prompt_text(cell):
    """The question an exercise cell answers: the paragraphs just before it."""
    parts = []
    node = cell
    while node is not None and not parts:
        for sib in node.find_previous_siblings():
            cls = sib.get("class") or []
            if sib.name in ("h1", "h2", "h3", "h4", "h5", "details") \
                    or "exercise-block" in cls or "expected-output" in cls:
                break
            if sib.name in ("p", "ol", "ul") or "practice-task" in cls:
                parts.append(sib.get_text(" ", strip=True))
            if len(parts) >= 4:
                break
        if node.name == "details" and "answer" in (node.get("class") or []):
            return "Code from the answer to the question above."
        node = node.parent if node.parent is not None and node.parent.name not in ("main", "section") else None
    return "\n".join(reversed(parts))


def new_tag(soup, markup):
    return BeautifulSoup(markup, "html.parser")


class Builder:
    def __init__(self):
        self.exercises = {}   # key -> dict
        self.setups = {}      # envir -> [setup code]
        self.order = []
        self.prompts = {}     # key -> (section title, page url, prompt text)
        self.answer_cells = set()  # cells inside an answer: they hold the previous exercise's answer

    def convert_custom(self, slug, title):
        if slug == "finals-code-reading":
            cards = [
                (
                    "Drill 1. Bugs in <code>library(infer)</code> pipelines",
                    "<p>An analyst estimates a 95% bootstrap confidence interval for a proportion and tests \\(H_0\\): independence between <code>arm</code> (<code>\"treated\"</code> vs. <code>\"control\"</code>) and binary outcome <code>improved</code> (<code>\"yes\"</code>/<code>\"no\"</code>) with <code>obs_diff = 0.14</code>.</p>"
                    "<pre><code class=\"language-r\">ci &lt;- trial |&gt;\n"
                    "  specify(response = improved, success = \"yes\") |&gt;\n"
                    "  hypothesize(null = \"point\", p = 0.5) |&gt;\n"
                    "  generate(reps = 2000, type = \"bootstrap\") |&gt;\n"
                    "  calculate(stat = \"prop\") |&gt;\n"
                    "  get_ci(level = 0.95)\n\n"
                    "null_dist &lt;- trial |&gt;\n"
                    "  specify(response = improved, explanatory = arm, success = \"yes\") |&gt;\n"
                    "  hypothesize(null = \"independence\") |&gt;\n"
                    "  generate(reps = 1000, type = \"draw\") |&gt;\n"
                    "  calculate(stat = \"diff in props\")\n\n"
                    "null_dist |&gt;\n"
                    "  visualize() |&gt;\n"
                    "  shade_p_value(obs_stat = obs_diff, direction = \"both\")</code></pre>"
                    "<p>Identify the four bugs across the two pipelines and plot.</p>",
                    "<ol>"
                    "<li>A bootstrap CI estimates variability around \\(\\hat p\\), not a null value, so remove <code>hypothesize(null = \"point\", p = 0.5)</code>.</li>"
                    "<li>Testing <code>null = \"independence\"</code> requires <code>type = \"permute\"</code> inside <code>generate()</code>, not <code>\"draw\"</code>.</li>"
                    "<li>Because <code>\"control\"</code> precedes <code>\"treated\"</code> alphabetically, omitting <code>order = c(\"treated\", \"control\")</code> inside <code>calculate()</code> flips the sign relative to <code>obs_diff = 0.14</code>.</li>"
                    "<li>In <code>visualize() + shade_p_value(...)</code>, <code>ggplot2</code> layers join with <code>+</code>, not <code>|&gt;</code>.</li>"
                    "</ol>",
                ),
                (
                    "Drill 2. Covariate balance and optimal matching (<code>cobalt</code> and <code>MatchIt</code>)",
                    "<p>An observational study tracks \\(18\\) treated students (<code>treat</code> is <code>TRUE</code>/<code>FALSE</code>) and \\(42\\) controls with covariates <code>gpa</code>, <code>units</code>, and 3-level <code>standing</code> (<code>\"Frosh\"</code>, <code>\"Soph\"</code>, <code>\"Junior\"</code>).</p>"
                    "<pre><code class=\"language-r\">m_out &lt;- matchit(treat ~ gpa + units + standing, data = study,\n"
                    "                 method = \"optimal\", distance = \"euclidean\")\n"
                    "m_df &lt;- match.data(m_out)</code></pre>"
                    "<ol>"
                    "<li>Why does calling <code>bal.tab()</code> with a character column <code>group</code> (<code>\"treat\"</code>/<code>\"ctrl\"</code>) fail, what do <code>s.d.denom = \"pooled\"</code> and <code>binary = \"std\"</code> specify, and why add <code>un = TRUE</code> before calling <code>love.plot()</code>?</li>"
                    "<li>How many rows does <code>m_df</code> contain if every treated student matches \\(1\\)-to-\\(1\\) without replacement, and what does <code>plot(m_out, type = \"density\")</code> display?</li>"
                    "</ol>",
                    "<ol>"
                    "<li><code>bal.tab()</code> requires binary numeric (<code>0</code>/<code>1</code>) or logical (<code>TRUE</code>/<code>FALSE</code>) treatment, never character strings. <code>s.d.denom = \"pooled\"</code> divides by \\(\\sqrt{\\frac{1}{2}(\\hat\\sigma_t^2+\\hat\\sigma_c^2)}\\), <code>binary = \"std\"</code> standardizes dummy indicators by pooled binary SDs using \\(p(1-p)\\), and <code>un = TRUE</code> keeps unadjusted SMDs so <code>love.plot()</code> compares balance before and after matching.</li>"
                    "<li>\\(18\\) matched pairs keep \\(18 + 18 = 36\\) rows in <code>m_df</code>. Calling <code>plot(m_out, type = \"density\")</code> overlays treated vs. control covariate densities before and after matching.</li>"
                    "</ol>",
                ),
                (
                    "Drill 3. Regression edge cases (<code>poly()</code> and <code>predict()</code>)",
                    "<p>An analyst fits two models where <code>region</code> has training levels <code>\"East\"</code>, <code>\"North\"</code>, <code>\"West\"</code>:</p>"
                    "<pre><code class=\"language-r\">m1 &lt;- lm(sales ~ ad_k * region + poly(ad_k, 2, raw = TRUE), data = train_df)\n"
                    "m2 &lt;- glm(converted ~ ad_k + region, data = train_df, family = \"binomial\")</code></pre>"
                    "<ol>"
                    "<li>Why pass <code>raw = TRUE</code> inside <code>poly()</code>, and what slope does <code>lm()</code> report if every row in <code>train_df</code> has <code>ad_k = 10</code>?</li>"
                    "<li>What happens if <code>test_df</code> has <code>region = \"South\"</code> in <code>predict(m1, newdata = test_df)</code>, and what scale does <code>predict(m2, newdata = test_df)</code> return without <code>type = \"response\"</code>?</li>"
                    "</ol>",
                    "<ol>"
                    "<li>Default <code>poly(ad_k, 2)</code> builds orthogonalized polynomials whose weights do not equal coefficients on \\(x, x^2\\); <code>raw = TRUE</code> keeps monomials \\(x, x^2\\). Constant <code>ad_k = 10</code> gives \\(S_{xx}=0\\), so <code>lm()</code> reports <code>NA</code> for the slope and predicts \\(\\bar y\\).</li>"
                    "<li>An unseen level <code>\"South\"</code> causes <code>predict()</code> to throw an error (<code>factor region has new levels South</code>). Without <code>type = \"response\"</code>, <code>predict(m2, ...)</code> returns log-odds \\(\\eta\\) instead of probabilities \\(\\hat p\\in(0,1)\\).</li>"
                    "</ol>",
                ),
            ]
            blocks = ['<p>Conceptual code-reading questions using packages that are not pre-installed in browser WebR.</p>']
            for h_t, q_html, a_html in cards:
                blocks.append(f'<h3 class="ex-title">{h_t}</h3>\n{q_html}\n<details class="answer"><summary>Answer</summary><div class="answer-box">{a_html}</div></details>')
            return (f'<section class="extra" id="{slug}">\n<h2><span>{html.escape(title)}</span></h2>\n'
                    + "\n".join(blocks) + "\n</section>")

        # finals-r-drills: live WebR drills covering paper finals coding problems
        env = "finals_r_drills"
        self.setups[env] = [
            "library(dplyr)\nlibrary(ggplot2)\noptions(scipen = 999, width = 80)",
            'commuters_df <- tibble(\n  badge_id = 5001:5006,\n  mode = c("Bus", "Bus", "Bike", "Bus", "Bike", "Bus"),\n  commute_min = c(32, 24, 18, 28, 22, 36)\n)',
            'penguins_small <- tibble(\n  species = c("Adelie", "Chinstrap", "Gentoo", "Adelie", "Gentoo", "Chinstrap"),\n  year = c(2008, 2008, 2007, 2007, 2008, 2007),\n  body_mass_g = c(3700, 3500, 5000, 3900, NA, 3800),\n  bill_length_mm = c(39.1, 46.5, 46.1, 38.9, 48.7, 50.0),\n  height = c(18, 17, 15, 19, 16, 17)\n)',
            "set.seed(20)\nnull_dist_coffee <- tibble(stat = rbinom(1000, size = 50, prob = 0.80) / 50)\nnull_dist_trial <- tibble(stat = rnorm(1000, mean = 0, sd = 0.08))",
            'study <- tibble(\n  treat = c(rep(TRUE, 6), rep(FALSE, 6)),\n  gpa = c(3.2, 3.5, 3.8, 3.1, 3.6, 3.4, 3.0, 3.3, 3.7, 2.9, 3.5, 3.2),\n  units = c(15, 16, 14, 13, 17, 15, 14, 16, 13, 15, 16, 14),\n  standing = factor(rep(c("Frosh", "Soph", "Junior"), 4))\n)',
            'ad_train <- tibble(\n  ad_k = c(2, 4, 6, 3, 5, 7, 2, 5, 8, 3, 6, 4),\n  region = factor(rep(c("East", "North", "West"), each = 4)),\n  sales = c(12, 18, 25, 15, 22, 27, 16, 23, 31, 14, 24, 19),\n  converted = c(0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1)\n)\nad_test <- tibble(ad_k = c(4, 6), region = factor(c("East", "North"), levels = c("East", "North", "West")))',
        ]
        drills = [
            (
                "finals-r-drills-1",
                "Drill 1. Fix the <code>dplyr</code> commuter pipeline",
                "<p>This broken pipeline has four errors: <code>commuters_df |&gt; select(mode == Bus) |&gt; summarize(avg = mean(\"commute_min\")) |&gt; group_by(mode)</code>. Fill the three blanks so it keeps <code>\"Bus\"</code> rows, groups by <code>mode</code>, computes <code>avg = mean(commute_min)</code>, and pulls <code>avg</code>.</p>",
                "commuters_df |>\n  {{1}} |>\n  {{2}} |>\n  {{3}} |>\n  pull(avg)",
                ['filter(mode == "Bus")', "group_by(mode)", "summarize(avg = mean(commute_min))"],
                "[1] 30",
                "Use <code>filter()</code> (not <code>select()</code>) with <code>==</code> and quotes on <code>\"Bus\"</code>, put <code>group_by(mode)</code> before <code>summarize()</code>, and pass <code>commute_min</code> unquoted inside <code>mean()</code>.",
            ),
            (
                "finals-r-drills-2",
                "Drill 2. Nested <code>dplyr</code> syntax and multi-key <code>arrange()</code>",
                "<p>Rewrite <code>penguins_small |&gt; group_by(species) |&gt; summarize(med_mass = median(body_mass_g, na.rm = TRUE))</code> as a <em>non-piped nested</em> call, sort alphabetically by <code>species</code>, and also sort <code>penguins_small</code> ascending by <code>year</code> then descending by <code>height</code>.</p>",
                "med_tbl <- arrange(\n  summarize({{1}}, med_mass = {{2}}),\n  {{3}}\n)\nsorted_tbl <- {{4}}\ncat(med_tbl$med_mass, \"|\", head(sorted_tbl$height, 3), \"\\n\")",
                [
                    "group_by(penguins_small, species)",
                    "median(body_mass_g, na.rm = TRUE)",
                    "species",
                    "arrange(penguins_small, year, desc(height))",
                ],
                "3800 3650 5000 | 19 17 15",
                "Nest <code>group_by(penguins_small, species)</code> directly inside <code>summarize(...)</code>, then pass <code>arrange(penguins_small, year, desc(height))</code> for tie-breaking.",
            ),
            (
                "finals-r-drills-3",
                "Drill 3. Fix <code>%in%</code>, quoted column mean, and constant <code>color</code> in <code>ggplot2</code>",
                "<p>Fix the recycling filter <code>species == c(\"Adelie\", \"Gentoo\")</code>, the quoted mean <code>mean(\"bill_length_mm\")</code>, and the constant color bug so points are plotted in real blue rather than mapped inside <code>aes()</code>.</p>",
                "ans <- penguins_small |>\n  filter({{1}}) |>\n  summarize(avg = {{2}})\np <- ggplot(penguins_small, aes(x = bill_length_mm, y = body_mass_g)) +\n  {{3}}\ncat(round(ans$avg, 2), p$layers[[1]]$aes_params$colour, \"\\n\")",
                [
                    'species %in% c("Adelie", "Gentoo")',
                    "mean(bill_length_mm, na.rm = TRUE)",
                    'geom_point(color = "blue")',
                ],
                "43.2 blue",
                "Use <code>%in%</code> instead of <code>== c(...)</code>, unquote <code>bill_length_mm</code> with <code>na.rm = TRUE</code>, and place fixed aesthetics like <code>color = \"blue\"</code> inside <code>geom_point()</code> outside <code>aes()</code>.",
            ),
            (
                "finals-r-drills-4",
                "Drill 4. Box simulation with <code>sample()</code> and <code>pbinom()</code> right tail",
                "<p>Keeping <code>set.seed(20)</code>, fill the four blanks: (1) single product of two fair \\(4\\)-sided dice, (2) single sum of two fair \\(6\\)-sided dice, (3) count of resolved calls in \\(25\\) independent trials with a \\(75\\%\\) resolution rate using the 4-ticket box <code>c(0, 1, 1, 1)</code>, and (4) exact \\(P(X\\ge 2)\\) for \\(X\\sim\\mathrm{Binomial}(5, 0.20)\\) using <code>pbinom()</code>.</p>",
                "set.seed(20)\nd4_prod <- {{1}}\nd6_sum  <- {{2}}\ncalls25 <- {{3}}\np_ge_2  <- {{4}}\ncat(d4_prod, d6_sum, calls25, round(p_ge_2, 5), \"\\n\")",
                [
                    "prod(sample(1:4, size = 2, replace = TRUE))",
                    "sum(sample(1:6, size = 2, replace = TRUE))",
                    "sum(sample(c(0, 1, 1, 1), size = 25, replace = TRUE))",
                    "1 - pbinom(1, size = 5, prob = 0.20)",
                ],
                "6 5 14 0.26272",
                "Simulate each die separately with <code>replace = TRUE</code> (do not sample uniformly from <code>1:16</code> or <code>2:12</code>), and use <code>1 - pbinom(1, ...)</code> for \\(P(X\\ge 2) = 1 - P(X\\le 1)\\).",
            ),
            (
                "finals-r-drills-5",
                "Drill 5. Hypergeometric <code>dhyper()</code> and Geometric <code>dgeom()</code> off-by-one",
                "<p>Fill the two blanks: (1) \\(P(4\\text{ defective})\\) when \\(6\\) laptops are drawn without replacement from \\(30\\) laptops containing \\(12\\) defective units, and (2) \\(P(\\text{first defect on the }4\\text{th test})\\) when parts fail independently with rate \\(p=0.25\\).</p>",
                "p_hyp  <- {{1}}\np_geom <- {{2}}\ncat(round(p_hyp, 6), round(p_geom, 6), \"\\n\")",
                [
                    "dhyper(x = 4, m = 12, n = 18, k = 6)",
                    "dgeom(x = 3, prob = 0.25)",
                ],
                "0.127548 0.105469",
                "In <code>dhyper()</code>, <code>n = 30 - 12 = 18</code> is the number of non-defective units (not total \\(30\\)). In <code>dgeom()</code>, <code>x</code> counts failures <em>before</em> the first success, so 4th test means <code>x = 3</code>.",
            ),
            (
                "finals-r-drills-6",
                "Drill 6. Two-sided \\(p\\)-values from <code>null_dist</code> via <code>summarize()</code>",
                "<p>Compute the two-sided \\(p\\)-value (twice the smaller one-sided tail, capped at \\(1\\)) using <code>summarize(p_val = ...)</code> on case (1) <code>null_dist_coffee</code> centered at \\(0.80\\) with <code>obs_stat = 0.68</code>, and case (2) <code>null_dist_trial</code> centered at \\(0\\) with <code>obs_diff = 0.14</code>.</p>",
                "p_coffee <- null_dist_coffee |> {{1}} |> pull(p_val)\np_trial  <- null_dist_trial  |> {{2}} |> pull(p_val)\ncat(round(p_coffee, 4), round(p_trial, 4), \"\\n\")",
                [
                    "summarize(p_val = min(1, 2 * mean(stat <= 0.68)))",
                    "summarize(p_val = min(1, 2 * mean(stat >= 0.14)))",
                ],
                "0.086 0.088",
                "Since \\(0.68 &lt; 0.80\\), double the lower tail <code>stat &lt;= 0.68</code>; since \\(0.14 &gt; 0\\), double the upper tail <code>stat &gt;= 0.14</code>.",
            ),
            (
                "finals-r-drills-7",
                "Drill 7. Predictor matrix <code>X</code> for <code>Matching::Match()</code>",
                "<p>Construct the numeric predictor matrix <code>X</code> on <code>study</code> from predictors <code>gpa</code>, <code>units</code>, and 3-level factor <code>standing</code> (<code>\"Frosh\"</code>, <code>\"Soph\"</code>, <code>\"Junior\"</code>), dropping the intercept column of \\(1\\)s for <code>Match(..., Weight = 1)</code>.</p>",
                "X <- {{1}}\ncat(ncol(X), paste(colnames(X), collapse = \",\"), \"\\n\")",
                ["model.matrix(~ gpa + units + standing, data = study)[, -1]"],
                "4 gpa,units,standingJunior,standingSoph",
                "Dropping column \\(1\\) via <code>[, -1]</code> removes the zero-variance intercept column while keeping <code>gpa</code>, <code>units</code>, and \\(3-1=2\\) factor indicators.",
            ),
            (
                "finals-r-drills-8",
                "Drill 8. Interaction formula and logistic <code>predict(type = \"response\")</code>",
                "<p>Fit (1) <code>m1</code> predicting <code>sales</code> from <code>ad_k</code> interacting with <code>region</code> on <code>ad_train</code>, (2) logistic model <code>m2</code> predicting <code>converted</code> from <code>ad_k + region</code>, and (3) predicted probabilities on <code>ad_test</code>.</p>",
                "m1 <- lm({{1}}, data = ad_train)\nm2 <- glm({{2}}, data = ad_train, family = \"binomial\")\np_hat <- predict(m2, newdata = ad_test, {{3}})\ncat(length(coef(m1)), paste(round(p_hat, 4), collapse = \",\"), \"\\n\")",
                [
                    "sales ~ ad_k * region",
                    "converted ~ ad_k + region",
                    'type = "response"',
                ],
                "6 0.5905,0.7597",
                "<code>ad_k * region</code> expands to <code>ad_k + region + ad_k:region</code> (\\(6\\) coefficients across \\(3\\) regions), and <code>type = \"response\"</code> turns log-odds into predicted probabilities \\(\\hat p\\).",
            ),
        ]
        blocks = ['<p>Interactive R drills moved from the paper practice sheet so you can edit, run, and check them live in WebR.</p>']
        for key, h_t, prompt_html, tpl, parts, expected, sol_note in drills:
            prompt_plain = re.sub(r"<[^>]+>", "", html.unescape(prompt_html)).strip()
            self.prompts[key] = (title, "Finals practice sheet", prompt_plain)
            self.exercises[key] = {
                "lang": "r",
                "template": tpl,
                "parts": parts,
                "envir": env,
                "expected": expected,
                "graded": True,
                "starter": re.sub(r"\{\{\d+\}\}", "____", tpl),
                "freeform": False,
            }
            self.order.append(key)
            toolbar = (
                f'<div class="exercise-block r-exercise code-cell" id="{key}">'
                f'<div class="cell-toolbar">'
                f'<div class="cell-meta"><span class="cell-lang">R</span><span class="exercise-status" id="status-{key}"></span></div>'
                f'<div class="cell-actions">'
                f'<button class="btn-ghost btn-reset" data-target="{key}">Reset</button>'
                f'<button class="btn-ghost btn-load" data-target="{key}" title="Load solution into editor">Solution</button>'
                f'<button class="btn-run" data-target="{key}" disabled title="Run (Ctrl+Enter)">Run &amp; check</button>'
                f'</div></div>'
                f'<textarea class="code-editor" id="code-{key}" spellcheck="false"></textarea>'
                f'<div class="test-output" id="output-{key}" hidden></div></div>'
            )
            exp_block = (
                f'<div class="expected-output"><p class="expected-label">Expected output</p>'
                f'<pre><code class="language-plain">{html.escape(expected)}</code></pre></div>'
            )
            ans_block = f'<details class="answer"><summary>Solution</summary><div class="answer-box"><p>{sol_note}</p></div></details>'
            blocks.append(f'<h3 class="ex-title">{h_t}</h3>\n{prompt_html}\n{toolbar}\n{exp_block}\n{ans_block}')
        return (f'<section class="extra" id="{slug}">\n<h2><span>{html.escape(title)}</span></h2>\n'
                + "\n".join(blocks) + "\n</section>")

    def convert(self, slug, title):
        if slug in CUSTOM_SLUGS:
            return self.convert_custom(slug, title)
        path = os.path.join(CACHE, slug + ".html")
        soup = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
        main = soup.find("main")
        page_url = BASE + slug + ".html"
        for t in main.select("header#title-block-header, nav, style, .code-copy-button, .callout-icon-container, "
                             ".screen-reader-only, .callout-btn-toggle, .quarto-title-meta, #quarto-margin-sidebar, "
                             ".exercise-loading-indicator"):
            t.decompose()
        for sc in main.find_all("script"):
            st_type = sc.get("type") or ""
            st_txt = sc.get_text()
            if st_type in ("webr-data", "ojs-module-contents", "vfs-file") or "toggle-all-answers" in st_txt or "collapse-section" in st_txt:
                sc.decompose()
        # Images and links: absolute URLs.
        for img in main.find_all("img"):
            if img.get("src"):
                img["src"] = urljoin(page_url, img["src"])
            img["loading"] = "lazy"
        for a in main.find_all("a", href=True):
            if a.get("aria-hidden") == "true":
                a.decompose()
                continue
            a["href"] = urljoin(page_url, a["href"])
            if not a["href"].startswith("#"):
                a["target"] = "_blank"
                a["rel"] = "noopener"

        # Exercise cells first (they need the raw scripts).
        n = 0
        for cell in list(main.select("div.cell")):
            ex = cell.find(class_="exercise-cell")
            script = cell.find("script", type=re.compile(r"^webr-\d+-contents$"))
            if script is None:
                continue
            data = decode_cell(script)
            attr = data.get("attr", {})
            envir = attr.get("envir", slug + ":global")
            if not attr.get("edit", True):
                code = data["code"]
                for bad, good in SETUP_FIXES.items():
                    code = code.replace(bad, good)
                self.setups.setdefault(envir, []).append(code)
                cell.decompose()
                continue
            starter = data["code"]
            in_answer = cell.find_parent("details", class_="answer") is not None
            if in_answer:
                cell.replace_with(new_tag(soup, f'<pre><code class="language-r">{html.escape(starter.strip())}</code></pre>'))
                continue
            n += 1
            key = f"{slug.replace('_', '-')}-{n}"
            self.prompts[key] = (title, page_url, prompt_text(cell))
            self.add_exercise(soup, cell, key, envir, starter, page_url)

        # Expected outputs: keep directly visible inline (USACO Guide flow, no expandable wrapper).
        for exp in list(main.select("div.expected-output")):
            self.keep_expected(soup, exp)

        # Code blocks.
        for sc in list(main.select("div.sourceCode")):
            pre = sc.find("pre")
            if pre is None:
                continue
            text = code_text(pre)
            sc.replace_with(new_tag(soup, f'<pre><code class="language-r">{html.escape(text)}</code></pre>'))
        for div in list(main.select("div.code-copy-outer-scaffold")):
            div.unwrap()
        for pre in main.find_all("pre"):
            if pre.find("code") is None:
                pre.string = pre.get_text()

        # Answers (only spoiler disclosures kept as <details>).
        for det in main.select("details.answer"):
            s = det.find("summary")
            if s:
                s.string = "Solution" if det.select_one("code.language-r") else "Answer"

        # Strip Quarto UI chrome, navigation helpers, and chatter.
        for t in main.select(".expand-all-wrap, button.collapse-section, button.btn-toggle-answers"):
            t.decompose()
        for h in main.find_all("h1"):
            h.decompose()
        for p in main.find_all(["p", "h2", "li"]):
            txt = p.get_text(" ", strip=True)
            if re.match(r"^(Click (a (group|case study)|to expand)|Collapse section|A good rule of thumb|"
                        r"Write your code in the editor|You do(?:n’t|'t| not) have to do all of these|"
                        r"Skip around if you like|Try each problem before opening|"
                        r"(?:Reminder:\s*)?[Aa]ll libraries and datasets have already|"
                        r"Each (?:case study below walks|group below is a set)|I recommend looking at the concept)", txt):
                p.decompose()
        for ul in main.find_all("ul"):
            if not ul.get_text(strip=True):
                ul.decompose()
        for h in main.find_all(["h2", "h3", "h4", "h5"]):
            level = int(h.name[1])
            h.name = "h%d" % min(6, level + 1)
            for attr in ("id", "class", "data-anchor-id"):
                if attr in h.attrs and attr != "id":
                    del h[attr]
            if "id" in h.attrs:
                h["id"] = slug + "-" + h["id"]
        # Unwrap callouts and any non-answer <details> sections into directly visible topic groups.
        for co in list(main.select("div.callout")):
            ctitle = co.select_one(".callout-title-container")
            cbody = co.select_one(".callout-body-container") or co
            t = ctitle.get_text(" ", strip=True) if ctitle else ""
            grp = soup.new_tag("div", attrs={"class": "topic-group"})
            if t:
                h3 = soup.new_tag("h3")
                h3.string = t
                grp.append(h3)
            for child in list(cbody.children):
                grp.append(child.extract())
            co.replace_with(grp)
        for det in list(main.find_all("details")):
            if "answer" in (det.get("class") or []):
                continue
            attrs = {"class": "topic-group"}
            if det.get("id"):
                attrs["id"] = det["id"]
            grp = soup.new_tag("div", attrs=attrs)
            s = det.find("summary")
            if s is not None:
                st = s.get_text(" ", strip=True)
                s.decompose()
                if st:
                    h3 = soup.new_tag("h3")
                    h3.string = st
                    grp.append(h3)
            for child in list(det.children):
                grp.append(child.extract())
            det.replace_with(grp)
        # Normalize prose polish, upstream bugs, and long paragraphs into scannable USACO-sized blocks.
        if slug == "coding-basics":
            for tbl in main.select("table"):
                th_texts = [th.get_text(strip=True) for th in tbl.select("th")]
                if th_texts == ["name", "date", "age", "weight_pounds"]:
                    ths = tbl.select("th")
                    ths[2].string = "weight_pounds"
                    ths[3].string = "species"
                elif th_texts == ["name", "age", "species"]:
                    tds = tbl.select("td")
                    if len(tds) >= 2 and tds[0].get_text(strip=True) == "Milo" and tds[1].get_text(strip=True) == "5":
                        tds[1].string = "4"
            for det in main.select("details.answer"):
                txt_d = det.get_text(" ", strip=True)
                if "In which case the dataset may look like:" in txt_d:
                    box = det.find(class_="answer-box") or det
                    box.clear()
                    box.append(new_tag(soup, "<p>One unit of observation is <strong>one pet check-in</strong> (one pet measured on one date).</p>"))
            for ul in list(main.find_all("ul")):
                lis = ul.find_all("li", recursive=False)
                if len(lis) == 1 and ul.find_previous("section") is None:
                    p_new = soup.new_tag("p")
                    for ch in list(lis[0].children):
                        p_new.append(ch.extract())
                    ul.replace_with(p_new)

        for p in list(main.find_all(["p", "li"])):
            for tn in p.find_all(string=True):
                if isinstance(tn, NavigableString):
                    s = str(tn)
                    s2 = re.sub(r"\bclick\s+Run\s+Code\b", "click Run", s, flags=re.I)
                    s2 = s2.replace("As long as a line is does not complete a command", "As long as a line does not complete a command")
                    s2 = s2.replace("This may seem stupid/trivial here, but for every", "For every")
                    s2 = s2.replace("a blob of text", "a dense block of text")
                    if s2 != s:
                        tn.replace_with(s2)

        # Split any >420 char narrative <p> at a safe top-level sentence boundary.
        for p in list(main.find_all("p")):
            if p.find_parent(["td", "th", "pre"]) or p.find("img") or p.find("svg"):
                continue
            plain = p.get_text(" ", strip=True)
            if len(plain) <= 420 or plain.startswith("Exercise "):
                continue
            raw_html = p.decode_contents()
            if "$" in raw_html or "\\[" in raw_html or "\\(" in raw_html:
                continue
            depth = 0
            splits = []
            for idx, ch in enumerate(raw_html):
                if ch == "<":
                    depth += 1
                elif ch == ">":
                    depth = max(0, depth - 1)
                elif depth == 0 and ch == "." and idx + 1 < len(raw_html) and raw_html[idx + 1] == " ":
                    prefix_txt = re.sub(r"<[^>]+>", "", raw_html[:idx + 1])
                    if not re.search(r"\b(?:e\.g|i\.e|vs|Dr|Mr|Ms|Prof|Fig|Eq|etc)\.$", prefix_txt):
                        splits.append((idx, len(prefix_txt)))
            if splits:
                half = len(plain) / 2.0
                best_idx, _ = min(splits, key=lambda item: abs(item[1] - half))
                left_h = raw_html[:best_idx + 1].strip()
                right_h = raw_html[best_idx + 2:].strip()
                if len(re.sub(r"<[^>]+>", "", left_h)) >= 60 and len(re.sub(r"<[^>]+>", "", right_h)) >= 60:
                    p.replace_with(new_tag(soup, f"<p>{left_h}</p>\n<p>{right_h}</p>"))

        for t in main.find_all(True):
            for attr in list(t.attrs):
                if (attr.startswith("data-") and attr != "data-target") or attr in ("style", "tabindex", "aria-expanded", "aria-controls",
                                                         "aria-label", "role"):
                    del t[attr]
            if t.name in ("div", "span") and not t.attrs and t.name == "div" and not t.contents:
                t.decompose()
        body = main.decode_contents()
        body = body.replace('class="die-face"', 'class="die-face" style="fill: var(--die-bg, #fff); stroke: var(--die-border, #333); stroke-width: 1.6"')
        body = body.replace('class="die-pips"', 'class="die-pips" style="fill: var(--die-pip, #111)"')
        body = body.replace('<symbol id="die-', '<symbol id="die-').replace(' viewbox=', ' viewBox=')
        body = re.sub(r"\\class\{tkt-b\}\{\\fbox\{([^}]+)\}\}", r"\\fcolorbox{#2b4c7e}{#2b4c7e}{\\color{white}\1}", body)
        body = body.replace(r"\mbox{", r"\text{")
        body = re.sub(r"\n{3,}", "\n\n", body)
        body = re.sub(r"<p><strong>(Exercise \d+[^<]*)</strong></p>", r'<h3 class="ex-title">\1</h3>', body)
        return (f'<section class="extra" id="{slug}">\n<h2><span>{html.escape(title)}</span>'
                f'<span class="src"><a href="{page_url}" target="_blank" rel="noopener">Source &nearr;</a></span></h2>\n'
                f'{body}\n</section>')

    def keep_expected(self, soup, exp):
        for p in exp.find_all("p"):
            if p.find("strong") and p.get_text(" ", strip=True).lower().startswith("expected output"):
                p.decompose()
        lbl = soup.new_tag("p", attrs={"class": "expected-label"})
        lbl.string = "Expected output"
        exp.insert(0, lbl)

    def add_exercise(self, soup, cell, key, envir, starter, page_url):
        # The expected output and the answer follow the cell.
        expected, random, image = "", False, None
        sib = cell.find_next_sibling()
        if sib is not None and "expected-output" in (sib.get("class") or []):
            texts = [code_text(c) for c in sib.select("pre code")]
            note = " ".join(p.get_text(" ", strip=True) for p in sib.find_all("p"))
            random = bool(RANDOM_HINT.search(note))
            expected = "\n".join(texts)
            img = sib.find("img")
            if img is not None and img.get("src"):
                image = urljoin(page_url, img["src"])
        answer = None
        nxt = cell.find_next("details", class_="answer")
        if nxt is not None:
            answer = answer_code(nxt)
        if key in ANSWER_FIXES:
            answer = ANSWER_FIXES[key]
        lines = starter.rstrip("\n").split("\n")
        generic = {"# Write your code here", "# Write your code here.", "# Open the help page and inspect the data"}
        init_lines = list(lines)
        while init_lines and init_lines[-1].strip() in generic:
            init_lines.pop()
        while init_lines and not init_lines[-1].strip():
            init_lines.pop()
        initial = "\n".join(init_lines)
        part = answer.strip() if answer is not None else ""
        if key in ("coding-basics-12", "coding-basics-13", "coding-basics-14"):
            part = ""
        graded = bool(expected) and not random and image is None
        entry = {"lang": "r", "template": "{{1}}", "parts": [part], "envir": envir,
                 "expected": expected if graded else "", "graded": graded,
                 "starter": starter, "freeform": True, "initial": initial, "solution": part}
        _lock_scaffolded_r(key, entry)
        self.exercises[key] = entry
        self.order.append(key)
        load_btn = f'<button class="btn-ghost btn-load" data-target="{key}" title="Load solution into editor">Solution</button>' if part else ""
        block = (f'<div class="exercise-block r-exercise code-cell" id="{key}">'
                 f'<div class="cell-toolbar">'
                 f'<div class="cell-meta"><span class="cell-lang">R</span><span class="exercise-status" id="status-{key}"></span></div>'
                 f'<div class="cell-actions">'
                 f'<button class="btn-ghost btn-reset" data-target="{key}">Reset</button>'
                 f'{load_btn}'
                 f'<button class="btn-run" data-target="{key}" disabled title="Run (Ctrl+Enter)">Run{" &amp; check" if graded else ""}</button>'
                 f'</div></div>'
                 f'<textarea class="code-editor" id="code-{key}" spellcheck="false"></textarea>'
                 f'<div class="test-output" id="output-{key}" hidden></div></div>')
        cell.replace_with(new_tag(soup, block))


def _lock_scaffolded_r(key, entry):
    """Convert scaffolded R starters into readonly-outside-blanks BlankEditor templates."""
    ini = entry.get("initial", "")
    sol = entry.get("solution", "")
    if key == "coding-basics-6":
        entry["template"] = "pets <- data.frame(\n  name = {{1}},\n  age = {{2}},\n  species = {{3}}\n)"
        entry["parts"] = ['c("Milo", "Luna", "Nori")', "c(4, 2, 7)", 'c("cat", "dog", "cat")']
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "coding-basics-7":
        entry["template"] = "{{1}}"
        entry["parts"] = [sol]
        entry["freeform"] = True
        entry["initial"] = ""
        entry["solution"] = sol
    elif "______" in ini:
        tpl = re.sub(r"_{3,}", lambda m, _c=[0]: (lambda n: f"{{{{{n}}}}}")(_c.__setitem__(0, _c[0] + 1) or _c[0]), ini)
        if tpl.count("{{") == 1:
            prefix, suffix = tpl.split("{{1}}", 1)
            answer_part = sol[len(prefix): len(sol) - len(suffix) if suffix else len(sol)]
            entry["template"] = tpl
            entry["parts"] = [answer_part]
            entry["freeform"] = False
            entry.pop("initial", None)
    elif "YOUR CODE HERE" in ini:
        tpl = re.sub(r"[ \t]*#\s*(?:Just to confirm|Show the first).*$", "", ini, flags=re.M)
        tpl = tpl.replace("YOUR CODE HERE", "{{1}}")
        prefix, suffix = tpl.split("{{1}}", 1)
        clean_sol = re.sub(r"[ \t]*#\s*(?:Just to confirm|Show the first).*$", "", sol, flags=re.M)
        answer_part = clean_sol[len(prefix): len(clean_sol) - len(suffix) if suffix else len(clean_sol)]
        entry["template"] = tpl
        entry["parts"] = [answer_part]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "prediction-extra-practice-1":
        entry["template"] = "{{1}}\n\nhead(train)\nhead(test)"
        entry["parts"] = [re.sub(r"\n+head\(train\)\n+head\(test\)\s*$", "", sol)]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "prediction-extra-practice-10":
        entry["template"] = "{{1}}\n\nhead(train)"
        entry["parts"] = [re.sub(r"\n+head\(train\)\s*$", "", sol)]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key in ("data-wrangling-1", "data-wrangling-2"):
        entry["template"] = ini.rstrip() + "\n{{1}}"
        entry["parts"] = [sol]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "prediction-extra-practice-15":
        prefix = 'model_X_2 <- glm(Y ~ X_2, data = train, family = "binomial")\ntest_hat <- mutate(test, Y_hat = predict(model_X_2, newdata = test, type = "response"))\n'
        entry["template"] = prefix + "\n{{1}}"
        entry["parts"] = [sol[len(prefix):].lstrip("\n")]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif ini.strip() and all(line.strip().startswith("#") or not line.strip() for line in ini.splitlines()):
        entry["initial"] = ""


def page(sections, builder):
    engine = open(os.path.join(HERE, "exercise_page.js"), encoding="utf-8").read()
    graded = sum(1 for k in builder.order if builder.exercises[k]["graded"])
    browser_exercises = {k: {fk: fv for fk, fv in ev.items() if fk != "starter"} for k, ev in builder.exercises.items()}
    config = {"storagePrefix": STORAGE_PREFIX, "exercises": browser_exercises,
              "rSetup": builder.setups, "harness": ""}
    cfg = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")
    ans_counts = {}
    for m in re.finditer(r'<section class="extra" id="([^"]+)">([\s\S]*?)(?=<section class="extra" id="|\Z)', sections):
        ans_counts[m.group(1)] = len(re.findall(r'<details class="answer">', m.group(2)))
    nav_rows, opt_rows = [], []
    for label, group in (("R coding", R_EXTRAS), ("Concept & probability", CONCEPT_EXTRAS)):
        nav_rows.append(f'      <div class="sidebar-group">{html.escape(label)}</div>')
        opt_rows.append(f'        <optgroup label="{html.escape(label)}">')
        for slug, t in group:
            if slug in R_SLUGS:
                cnt = sum(1 for k in builder.order if k.startswith(slug.replace("_", "-") + "-") and k not in builder.answer_cells)
            else:
                cnt = ans_counts.get(slug, 0)
            nav_rows.append(f'      <a href="#{slug}"><span>{html.escape(t)}</span><span class="nav-count">{cnt}</span></a>')
            opt_rows.append(f'          <option value="{slug}">{html.escape(t)} ({cnt})</option>')
        opt_rows.append('        </optgroup>')
    nav_html = "\n".join(nav_rows)
    opt_html = "\n".join(opt_rows)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Final review exercises &mdash; STAT 20</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.css">
<link rel="stylesheet" media="(prefers-color-scheme: light)" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github.min.css">
<link rel="stylesheet" media="(prefers-color-scheme: dark)" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github-dark.min.css">
<link rel="stylesheet" href="../../../../../assets/exercises.css?v={ASSET_VERSION}">
<script src="../../../../../assets/exercise-blanks.js?v={ASSET_VERSION}"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/mode/r/r.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/edit/matchbrackets.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/edit/closebrackets.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/selection/active-line.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/highlight.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/languages/r.min.js"></script>
</head>
<body class="has-sidebar">

<header class="page-header">
  <p class="breadcrumb"><a href="../../../../../index.html">All courses</a> &rsaquo; <a href="../../index.html">STAT 20</a></p>
  <h1>Final review</h1>
  <p class="page-links"><a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/stat20/handouts/final-review/handout.pdf" target="_blank" rel="noopener">Handout</a> &middot; <a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/stat20/handouts/final-review/solutions.pdf" target="_blank" rel="noopener">Solutions</a> &middot; <a href="exercises.zip">exercises.zip</a> &middot; <a href="solutions/solutions.R" download>R answers</a> &middot; <a href="{BASE}" target="_blank" rel="noopener">Stat 20 extras</a> (CC BY 4.0)</p>
</header>

<div class="workbook">
  <aside class="sidebar" aria-label="Topics">
    <nav class="sidebar-nav">
{nav_html}
    </nav>
    <div class="sidebar-tools">
      <div class="sidebar-score" id="score">0 / {graded} passed</div>
      <div class="sidebar-status-row"><span class="status-dot is-loading" id="engine-dot"></span><span id="engine-status">Loading R&hellip;</span></div>
      <div class="sidebar-actions">
        <button class="btn-link" id="btn-run-all" disabled>Run all</button>
        <button class="btn-link" id="btn-restart-r" disabled>Restart R</button>
        <button class="btn-link" id="btn-reset-topic">Reset topic</button>
        <button class="btn-link" id="btn-show-all">Show all topics</button>
      </div>
    </div>
  </aside>

  <main class="workbook-main">
    <div class="mobile-topic-bar">
      <label for="topic-select">Topic</label>
      <select id="topic-select">
{opt_html}
      </select>
    </div>

{sections}

    <nav class="topic-pager" aria-label="Topic navigation"></nav>
  </main>
</div>

<script id="exercise-config" type="application/json">{cfg}</script>
<script>
{engine}
</script>
</body>
</html>
'''

def comment(text, width=78):
    """Text as R comment lines."""
    out = []
    for para in text.split("\n"):
        line = "#"
        for word in para.split():
            if len(line) + 1 + len(word) > width and line != "#":
                out.append(line)
                line = "#"
            line += " " + word
        out.append(line)
    return "\n".join(out)


def fill(template, parts):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: parts[int(m.group(1)) - 1], template)


def offline_script(b, answers):
    """practice.R (answers=False) or solutions.R (answers=True), in blocks that tests.R reads."""
    head = ["# STAT 20 Fall 2026 final review: R exercises.",
            "# Questions, starter code and answers come from the Stat 20 Fall 2026 extras",
            f"# ({BASE}), licensed CC BY 4.0.",
            "# Each exercise is one block. Check every block with:  Rscript tests.R "
            + ("../solutions/solutions.R" if answers else "practice.R"),
            "# Blocks that share a setup run in the same environment, as on the course page.", ""]
    out, seen, section = head, set(), None
    for key in b.order:
        if key in b.answer_cells:
            continue
        e = b.exercises[key]
        title, url, prompt = b.prompts[key]
        if title != section:
            out += ["", "#" * 78, f"# {title}  ({url})", "#" * 78]
            section = title
        env = e["envir"]
        if env not in seen and b.setups.get(env):
            seen.add(env)
            out += ["", f"# ---- setup {env} ----"]
            out += [c.rstrip() for c in b.setups[env]]
        out += ["", f"# ==== {key} [{env}] ===="]
        if prompt:
            out.append(comment(prompt))
        if answers:
            out.append(fill(e["template"], e["parts"]).rstrip())
        else:
            out.append(e["starter"].rstrip())
    return "\n".join(out) + "\n"


TESTS_R = r"""# Check the R exercises:  Rscript tests.R practice.R
# Every block runs in its setup's environment. A block whose expected output is
# fixed text is compared with the official output; the others only have to run.
invisible(tryCatch(Sys.setlocale("LC_CTYPE", "C.UTF-8"), warning = function(w) NULL))
suppressPackageStartupMessages({library(dplyr); library(ggplot2); library(broom); library(patchwork); library(tidyr)})
options(width = 80)
pdf(NULL)
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "practice.R"
lines <- readLines(path, warn = FALSE)
expected <- jsonlite::fromJSON(EXPECTED_JSON)
starters <- jsonlite::fromJSON(STARTERS_JSON)
norm <- function(s) {
  s <- gsub("×", "x", gsub("\r", "", s))
  s <- sub("[[:space:]]+$", "", strsplit(paste(s, collapse = "\n"), "\n")[[1]])
  paste(s[nzchar(s)], collapse = "\n")
}
marks <- grep("^# (====|----) ", lines)
envs <- list(global = globalenv())
counts <- c(pass = 0, fail = 0, error = 0, ran = 0, todo = 0)
for (i in seq_along(marks)) {
  start <- marks[i]
  stop_ <- if (i < length(marks)) marks[i + 1] - 1 else length(lines)
  hdr <- lines[start]
  body <- paste(lines[seq_len(stop_ - start) + start], collapse = "\n")
  if (startsWith(hdr, "# ---- setup ")) {
    name <- sub("^# ---- setup (.*) ----$", "\\1", hdr)
    if (is.null(envs[[name]])) envs[[name]] <- new.env(parent = globalenv())
    eval(parse(text = gsub("library\\(tidyverse\\)", "library(dplyr); library(ggplot2); library(tidyr)", body)), envir = envs[[name]])
    next
  }
  key <- sub("^# ==== (.*) \\[(.*)\\] ====$", "\\1", hdr)
  name <- sub("^# ==== (.*) \\[(.*)\\] ====$", "\\2", hdr)
  env <- if (is.null(envs[[name]])) envs$global else envs[[name]]
  code <- paste(grep("^#", strsplit(body, "\n")[[1]], value = TRUE, invert = TRUE), collapse = "\n")
  starter <- starters[[key]]
  unchanged <- !is.null(starter) && norm(code) == norm(paste(grep("^#", strsplit(starter, "\n")[[1]], value = TRUE, invert = TRUE), collapse = "\n"))
  if (!nzchar(norm(code)) || unchanged || grepl("YOUR CODE|_{3,}|\\.\\.\\.", code)) {
    counts["todo"] <- counts["todo"] + 1
    next
  }
  got <- tryCatch(paste(capture.output(source(textConnection(code), local = env, print.eval = TRUE, echo = FALSE)), collapse = "\n"),
                  error = function(e) structure(conditionMessage(e), class = "err"))
  if (inherits(got, "err")) {
    counts["error"] <- counts["error"] + 1
    cat(sprintf("ERROR  %s: %s\n", key, got))
  } else if (!is.null(expected[[key]])) {
    ok <- norm(got) == norm(expected[[key]])
    counts[if (ok) "pass" else "fail"] <- counts[if (ok) "pass" else "fail"] + 1
    if (!ok) cat(sprintf("WRONG  %s: the output differs from the official output\n", key))
  } else {
    counts["ran"] <- counts["ran"] + 1
  }
}
cat(sprintf("%d match the official output, %d differ, %d errors, %d ran (no fixed output to compare), %d not attempted\n",
            counts["pass"], counts["fail"], counts["error"], counts["ran"], counts["todo"]))
"""


def write_offline(b):
    ex_dir = os.path.join(OUT, "exercises")
    sol_dir = os.path.join(OUT, "solutions")
    os.makedirs(ex_dir, exist_ok=True)
    os.makedirs(sol_dir, exist_ok=True)
    expected = {k: b.exercises[k]["expected"] for k in b.order if b.exercises[k]["graded"]}
    starters = {k: b.exercises[k]["starter"] for k in b.order
                if fill(b.exercises[k]["template"], b.exercises[k]["parts"]).strip() != b.exercises[k]["starter"].strip()}
    def raw(obj):
        text = json.dumps(obj, ensure_ascii=True, indent=1)
        assert "]-----\"" not in text
        return 'r"-----[' + text + ']-----"'
    tests = TESTS_R.replace("EXPECTED_JSON", raw(expected)).replace("STARTERS_JSON", raw(starters))
    files = {
        os.path.join(ex_dir, "practice.R"): offline_script(b, False),
        os.path.join(sol_dir, "solutions.R"): offline_script(b, True),
        os.path.join(ex_dir, "tests.R"): tests,
    }
    prompts = ["# STAT 20 final review: questions for the R exercises", "",
               f"From the [Stat 20 Fall 2026 extras]({BASE}), licensed CC BY 4.0. "
               "The page `exercises.html` has the same questions with their answers.", ""]
    section = None
    for key in b.order:
        if key in b.answer_cells:
            continue
        title, url, prompt = b.prompts[key]
        if title != section:
            prompts += [f"## {title}", "", f"Source: {url}", ""]
            section = title
        prompts += [f"**{key}.** {prompt}" if prompt else f"**{key}.**", ""]
    files[os.path.join(ex_dir, "PROMPTS.md")] = "\n".join(prompts)
    files[os.path.join(ex_dir, "README.md")] = (
        "# STAT 20 final review: R exercises\n\n"
        f"The {len(b.order) - len(b.answer_cells)} R exercises from the [Stat 20 Fall 2026 extras]({BASE}) (CC BY 4.0), "
        "in course order. `PROMPTS.md` lists the questions; `practice.R` has the starter code, one block per exercise.\n\n"
        "Check your answers (needs dplyr, ggplot2, broom, patchwork, tidyr and jsonlite):\n\n"
        "    Rscript tests.R practice.R\n\n"
        "Blocks whose official output is fixed text are compared with it; the others only have to run. "
        "The official answers are in `../solutions/solutions.R`.\n")
    for path, text in files.items():
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    import zipfile
    with zipfile.ZipFile(os.path.join(OUT, "exercises.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for name in ("README.md", "PROMPTS.md", "practice.R", "tests.R"):
            z.write(os.path.join(ex_dir, name), "exercises/" + name)



def main():
    if "--fetch" in sys.argv or not os.path.isdir(CACHE):
        fetch()
    b = Builder()
    sections = "\n\n".join(b.convert(slug, title) for slug, title in EXTRAS)
    with open(os.path.join(OUT, "exercises.html"), "w", encoding="utf-8") as f:
        f.write(page(sections, b))
    with open(os.path.join(HERE, "stat20_final_exercises.json"), "w", encoding="utf-8") as f:
        json.dump({"setups": b.setups, "exercises": b.exercises, "order": b.order}, f, indent=1)
    write_offline(b)
    graded = sum(1 for k in b.order if b.exercises[k]["graded"])
    print(f"{len(b.order)} R exercises ({graded} checked against text output), "
          f"{len(b.setups)} environments")


if __name__ == "__main__":
    main()
