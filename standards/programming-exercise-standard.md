# Programming exercise standard

Applies to CS 61A, STAT 20, and future courses with programming. Read `course-standard.md` and the assignment restrictions in handout-standard section 5b. This standard defines acceptance criteria; it does not assert that existing packets already satisfy them.

## How to think about programming exercises (USACO Guide model)

Every rule here mirrors `writing-core.md` (`OTIS Excerpts` / *ACPS*) for interactive code modules—modelled directly on how [USACO Guide](https://usaco.guide/) teaches algorithms, data manipulation, and problem solving:

1. **Lead with the problem class and why the naive approach breaks.** Frame every section around what pattern solves a real obstacle (slow nested loop, wrong grouping granularity, leaky split, accidental mutation, off-by-one boundary)—never a dry list of functions or syntax trivia.
2. **Teach once via one crisp Focus Example, then test transfer.** Introduce each core mechanism through one worked example: plain-English intuition -> exact invariant or data shape -> short idiomatic implementation -> exact complexity or edge-case pitfall ($O(N)$ vs. $O(N^2)$, empty or singleton input, `NA`/`NULL`, ties, mutation). Later tasks refer back and test transfer instead of re-teaching.
3. **Write short solution editorials, never bare code dumps.** When authoring new exercises or solutions, state the key observation in 2–4 plain sentences (the invariant, grouping, or recurrence, why an obvious shortcut fails, and time/space or data-shape behavior where relevant) before the idiomatic code; keep hints and solutions collapsed behind spoilers.
4. **Order tasks strictly from core application to transfer (`Easy` $\to$ `Normal` $\to$ `Hard`)—never add problem-list tables or non-spoiler expandables.** Show all section headings, helper classes, SQL schemas, prompts, and expected outputs directly on the page in clean USACO Guide editorial flow (`<h2>` $\to$ `<h3>` $\to$ `<h4>`). Reserve `<details>` strictly for spoilered **Hint**, **Solution**, and **Answer** toggles.
5. **State contracts crisply with one hand-traceable example.** Specify inputs, outputs, types or shapes, and constraints in a few lines paired with one small example a reader can trace in 10 seconds; put pitfalls right where they bite.
6. **Wear the website's visual identity (`assets/site.css`).** Pair USACO Guide's clean, expandable-free topic flow (sidebar topic rail, direct section/case-study flow, direct expected outputs/schemas, spoilered hints/solutions, unified `.code-cell`) with the exact Palatino monochrome paper aesthetic of `assets/site.css`.
7. **Think exclusively in the course's native idioms, data tables, and standalone voice.** Before drafting any starter, reference solution, formula-sheet snippet, or case-study codebook, place yourself inside a student who has learned *only* the current course's toolkit: solve every task using the course's own idioms and natural return/plot values rather than importing external helpers or console formatting (`print`/`cat`/`paste`) to mimic output. When adapting case studies or data dictionaries from external course notes, strip instructor-blog banter (`"Like in the notes..."`, `"in this class"`) and use crisp domain labels (e.g., `Value` rather than vague prose headers like `Meaning` for variable codings and categories) so the workbook reads like a unified, self-contained course companion.

## 1. Exercise design and contract

Each exercise has a stable ID, learning objective, prerequisites, provenance, difficulty, and approximate time. A set progresses from a small guided task to independent implementation, debugging or explanation, and transfer to a changed input. Include method selection rather than only filling in a named recipe.

The prompt specifies inputs, outputs, data types and shapes, allowed tools, and relevant edge behavior. State ordering, ties, duplicate handling, missing values, numeric tolerance, randomness, and mutation only where they affect the answer. Show a small example without revealing the implementation. Ask for an interpretation when the computation alone does not demonstrate the objective.

Explain new syntax and execution behavior once in a problem-first worked example (USACO Guide style: state the problem class, show the general pattern, and pair it immediately with exact implementation pitfalls). Later tasks explain only new features and refer to the relevant guide. Keep any browser Code Anatomy Guide accurate, matched 1-to-1 to the page's actual tasks, and free of stale or gutted placeholder rows. Optional progressive hints appear separately from prompts. Starter comments must not accidentally solve an independent task.

## 2. Required artifacts and parity

Provide editable starter files, data or a reproducible data-loading script, tests, and a README with setup and exact run commands. Keep reference implementations separate and subject to the publication rules. Where a browser page or ZIP is provided, its tasks, IDs, data, contracts, and tests must agree with the editable source. Prefer generating these variants from one source; otherwise record an explicit parity check.

The ZIP must work after extraction into a fresh directory. Check its actual members, relative paths, dependencies, and commands. An archive is not a substitute for maintainable source files. Include a small manifest listing exercise IDs, objectives, files, runtime/dependency versions, data provenance, and the browser/download capabilities. Do not imply that a browser runner checks answers if only the downloaded test suite does.

## 3. Tests that assess behavior

Run the reference answer against every test. Also run the untouched starter and plausible incorrect answers. Record which misconception each negative case detects. A positive reference run alone does not validate a checker.

- Test ordinary inputs, a materially changed input, and relevant boundary cases. Avoid testing irrelevant edge cases simply to increase counts.
- Reject hard-coded answers with at least one different fixture. Accept equivalent correct implementations within the stated constraints; do not grade code by matching source text unless syntax itself is the objective.
- Check types, shapes, names and order when the contract requires them. Use numeric tolerances justified by the computation.
- Make failures actionable: identify the violated contract or case. Distinguish syntax/runtime errors from incorrect results and incomplete work.
- Keep starter failures controlled and informative. A placeholder must not count as a passing answer or prevent the rest of the test suite from being collected.

## 4. Course-specific requirements

### CS 61A: Python

Use course-appropriate function signatures, docstrings, and small examples or doctests. Check returned values separately from printed output, and test closure behavior, recursion, mutation, and evaluation order when those are the objective. State implementation restrictions explicitly. Pair tracing questions with implementation and explanation; a trace alone is not programming practice. Use original exercises under the restrictions in handout-standard section 5b.

### CS 61A: SQL

Provide schemas, sample rows, keys, and join cardinalities. Specify result columns and ordering, treatment of ties, duplicate rows and NULLs where applicable. Test joins with unmatched rows and multiple matches, aggregation at the intended grouping level, and DISTINCT only where relevant. Include fixtures that expose a missing join condition or incorrect grouping.

Execute each query against a fresh database. Compare ordered rows only when order is requested; otherwise compare multisets, preserving duplicates. Validate the selected column contract. Do not rely on insertion order or `SELECT *` from a materialized result to establish SQL ordering. A downloadable script must match its checkerâ€™s required table/query interface.

### STAT 20: R

Specify the observational unit, dataset provenance, variable meanings, missing-data policy, target population, and estimand or prediction target. Clearly identify simulated data. Distinguish descriptive, predictive, and causal conclusions. In inference tasks, state the null model, statistic, direction of the tail, and assumptions. In prediction tasks, prevent training/test leakage and name the evaluation measure.

**Course R only (strict).** Student-facing Stat 20 code — starters, solutions, prompts, handout code, and the formula sheet — may use only functions and pipeline shapes printed in the Fall 2026 notes and extra practice at `https://stat20.berkeley.edu/fall-2026/`. Take exercises and code from those pages. A function that exists in base R or the tidyverse is not allowed unless those pages use it. `scripts/check_handout.py` enforces this on student-facing R (`stat20-course-r`). Hidden graders (`tests.R`, browser `CHECKS`) and the browser prelude may use extra R to check numbers. They are not a pattern for student code.

When a note or extra-practice page shows a pipeline, use that pipeline:

- Fit with `lm()` or `glm(..., family = "binomial")`. Read a coefficient with `coef(model)` or `coef(model)["name"]`. Do not call `unname()`.
- Predictions use `predict(model)` on the fitting data and `predict(model, newdata = test)`. A logistic model adds `type = "response"`. Attach the column with `mutate`, then `summarize`. The extra practice writes `MSE = mean((Y - Y_hat)^2)`, `RMSE = sqrt(MSE)`, and `R2 = 1 - MSE / mean((Y - Y_bar)^2)`, with `Y_bar` the training mean. Training MSE may also be `mean(residuals(model)^2)`, as in the least-squares tutorial.
- A class label is `ifelse(p_hat > 0.5, 1, 0)`, as in the prediction extra practice. Counts are `sum(Y == 1 & decision == 1)` inside `summarize`, then `MCR = (FP + FN) / (TP + FP + TN + FN)`, `Precision = TP / (TP + FP)`, and `Recall = TP / (TP + FN)`. Do not coerce a comparison with `as.integer()` or `as.numeric()`.
- A polynomial is `poly(X, degree)` inside the model formula, as in `lm(Y ~ X_1 + poly(X_4, 5), data = train)`. Do not wrap the predictor in `I()`.
- A train/test split, when the notes build one, shuffles with `slice_sample(replace = FALSE, n = nrow(df))`, then `seq()` and `slice()`, including `slice(df, -train_rows)`. Do not use `row_number()` or `anti_join()` for the split. The extra-practice pages already provide `train` and `test`.
- Probability code uses `dbinom`, `pbinom`, `dhyper`, `sample`, `replicate`, and `sum` or `mean` of a logical vector, as in the probability tutorials. That vector form is for a box model or a pmf. It is not a two-group comparison.
- A paired bootstrap and a two-group test use `infer`, as in the hypothesis-test and bootstrap tutorials. The observed statistic is `specify` then `calculate`. A permutation null is `hypothesize(null = "independence")`, `generate(reps, type = "permute")`, `calculate`, then `get_p_value(obs_stat, direction)`. A percentile interval is `generate(reps, type = "bootstrap")`, `calculate`, then `get_ci(level, type = "percentile")`. `calculate(stat = "diff in means", order = c("B", "A"))` is mean of the first level minus mean of the second. Do not compute a group mean with `df$col[condition]`, and do not build the null by shuffling a column inside `replicate`.
- **Editor mode (`BlankEditor` vs. freeform):** Never place literal `___`, `______`, `YOUR CODE HERE`, `YOUR QUERY HERE`, or `"*** YOUR CODE HERE ***"` strings inside editable code cells whenever scaffolding exists. Always load `assets/exercise-blanks.js` (`BlankEditor`) with `{{1}}`, `{{2}}`, ... holes (block or inline) so every fixed line or token (Python function signatures and docstrings, `CREATE TABLE ... AS` headers, Gleam type definitions, R starter calls/arguments) is strictly **readonly** and only the blank regions are editable. Reserve `freeform: true` solely for genuinely empty-canvas exercises with zero scaffolding or debug/run-existing-code cells; never hide starter code inside a collapsed `<details>`.
- An experiment summary is `group_by(D) |> summarize(mean_Y = mean(Y))`, as in the causation extra practice. A numeric category label is `as.character` before `specify`, as in the hypothesis-test notes. Nearest-neighbor matching in the notes is `Match()` from the `Matching` package, with `with()` only where that tutorial uses it. Do not build a match with `for`, `seq_len`, `which.min`, `which.max`, or `match`.

A browser compatibility helper must document its supported subset and pass equivalence checks against the intended R operations; do not present a partial shim as full dplyr or infer. Supply deterministic small-data checks as well as justified tolerances for simulations. Fix seeds for reproducible examples without treating one simulated value as a universal answer. Test grouping, missing values, factor levels, and row/column shapes where relevant.

Require a short contextual interpretation and at least one limitation or assumption when it is part of the learning objective. Keep interpretation assessment separate from code execution; say explicitly when it requires self-review.

## 5. Browser layout, visual system, and code editor

All interactive `exercises.html` pages across CS 61A, STAT 20, and future courses share one unified stylesheet (`assets/exercises.css`) and one interaction layer (`scripts/exercise_pages/exercise_page.js`, plus `assets/exercise-blanks.js` where locked regions apply). Course pages must look like the same workbook, not unrelated templates.

### Typography, palette, and restrained chrome
- **Typography (matches `assets/site.css`):** Body prose, headings, sidebar links, tables, and UI buttons/controls all use the site's Palatino editorial serif stack (`"Palatino Linotype", Palatino, "Book Antiqua", "Iowan Old Style", Georgia, serif`, `17px`, line-height `1.6`, prose measure `74ch`)—never mixed system sans-serif UI chrome—with normal-weight `h1` (`1.9em`) and `h2` (`1.25em`, `1px solid var(--rule-strong)` bottom rule), italic muted `th` headers, italic muted `details > summary` and `.cell-lang` labels (upright semibold for top-level section accordions), bare monospace inline `<code>` (no pill boxes), and `Consolas, "Courier New", monospace` for code/counters.
- **Surfaces:** Match `assets/site.css` neutral monochrome tokens automatically via `prefers-color-scheme`: light (`#ffffff` background, `#f7f7f7` surface, `#fcfcfc` code block background, `#111111` ink, `#555555` muted, `#d4d4d4`/`#a8a8a8` rules, `#0000cc`/`#551a8b` prose links) and dark (`#161616` background, `#1d1d1d` surface, `#191919` code background, `#e8e8e8` ink, `#a0a0a0` muted, `#333333`/`#525252` rules, `#8ab4ff`/`#c9a6ff` prose links), paired with light and dark `highlight.js` stylesheets. Navigation and sidebar links stay neutral (`--muted`/`--fg`) without background pill highlights or purple `:visited` clashes. Never use rounded SaaS chrome, colored status dots, or solid black/blue SaaS action blocks; use sharp `0px` hairline borders (`--rule` / `--rule-strong`) and a transparent dark-ink hairline border (`1px solid var(--fg)`) for the primary `Run` button.
- **Zero decorative bloat, zero problem lists, and zero non-spoiler expandables:** Keep prompts, helper classes, schemas, case studies, expected outputs, and tasks directly visible in a quiet editorial flow under the page header. Never generate problem-list tables/accordions, and never wrap topics, groups, helper definitions, SQL tables, or expected outputs in `<details>` (use `<details>` strictly for **Hint**, **Solution**, and **Answer** spoilers). Omit boilerplate meta-paragraphs about WebR/Pyodide preloading or session persistence. Hide `.CodeMirror-vscrollbar`, `.CodeMirror-scrollbar-filler`, `.CodeMirror-gutter-filler`, and the `.sidebar` scrollbar track so native OS scrollbars never appear beside editors or navigation rails; keep only thin trackless hairline horizontal scrollbars (`scrollbar-width: thin`) on wide code/table/math containers when content overflows. Do not draw pill-button TOC grids, thick colored left-stripe callouts, nested bordered cards inside bordered accordions, badge pills around question numbers, or repeated keyboard-shortcut labels next to every cell (put `Run (Ctrl+Enter)` in native `title` tooltips). Separate conceptual questions and topic groups with clean `1px` hairline rules (`--rule`), and align section `Source` links quietly on the right edge of headings (`h2 .src` / `h3 .src`).

### Workbook shells (final-review vs. weekly)
- **Multi-section final-review pages (`.workbook`):** Both CS 61A and STAT 20 `final-review/exercises.html` use full-width `<body class="has-sidebar">` (`max-width: none; margin: 0; padding: 32px 32px 72px`) and a two-column grid (`230px` sticky `<aside class="sidebar">` topic rail + `minmax(0, 1fr)` `<main class="workbook-main">`) so code editors, outputs, and tables fill the viewport while prose stays capped at `74ch`. Display one active topic at a time (synced with `#hash`, `<nav class="topic-pager">` Previous/Next controls, and a `Show all topics` toggle), with quiet italic muted sidebar status (`0 / N passed`, runtime state, `Restart`, `Reset topic`, `Show all`). Below `920px`, collapse cleanly to a single column with a compact `<select id="topic-select">` switcher.
- **Weekly pages:** Use a wide single column (`78rem` max, `36px 28px 72px` padding): breadcrumb (`All courses › Course`), `<h1>` title, dot-separated PDF/ZIP links, a compact `.top-bar` (`Run all` / `Reset all` / download on the left; separated score and runtime status on the right), and a flat borderless `.toc-bar` strip.

### Unified code cell component (`.code-cell`)
Every interactive exercise across Python, SQL, Gleam, and R renders inside one unified sharp-edged `.code-cell` frame (`border: 1px solid var(--rule); border-radius: 0`) with neutral focus highlight (`border-color: var(--rule-strong)`):
1. **Header toolbar (`.cell-toolbar`):** A transparent `32px` hairline header containing italic muted language tag (`Python`, `SQL`, `Gleam`, `R`) + live status indicator on the left, and quiet text `Reset` / `Solution` (omitted if no solution exists) buttons plus an editorial hairline `Run` / `Run & check` button on the right.
2. **Borderless CodeMirror 5 editor:** `lineWrapping: true`, `styleActiveLine: true`, `matchBrackets: true`, `autoCloseBrackets: true`, language-appropriate indent (`4` spaces for Python; `2` for R, SQL, and Gleam), `Tab` = indent selection or insert spaces (within allowed regions when locked), `Shift-Tab` = dedent, `Ctrl/Cmd+Enter` = run, and automatic `cm.refresh()` on `<details>` toggle and topic change. Static answers inside `<details class="answer">` use highlighted `<pre><code>` blocks—never nested interactive editors.
3. **Attached output drawer (`.test-output`):** Rendered inside the bottom edge of `.code-cell` with a `1px` top divider for stdout, SQL tables, pass/fail diagnostics, and R canvases.

### State, isolation, and verification
Use distinct states: not run, running, executed without checking, checked correct, checked incorrect, and runtime error. Editing a previously checked answer invalidates its prior result and score. Runtime warnings are not automatically incorrect answers. Escape user-controlled output as text.

Define cell dependencies. Run independent tasks in clean environments; dependent tasks must clearly identify their prerequisites and support a reliable reset. Prevent concurrent runs or session restarts from corrupting state. Preserve edits across reloads, namespace saved work by packet and exercise version, and distinguish resetting code from restarting the runtime.

Test startup, a correct answer, a plausible wrong answer, a syntax error, edit-after-pass, reset, reload, runtime restart, and download. Check light and dark themes and keyboard interaction. Test the runtime over the same HTTP/HTTPS serving conditions expected in use, not only a local file URL. Record unavailable network dependencies and recovery behavior.

## 6. Acceptance record

Before marking a packet verified, record:

1. Objective coverage and independent-practice review.
2. Reference, starter, changed-fixture, and misconception-test results.
3. Actual runtime versions and commands; clean-session reproducibility.
4. Browser interaction results, separately from language-level tests.
5. Extracted-ZIP execution and browser/source/download parity.
6. Answer-publication check and known limitations.

Use pass, fail, not tested, or not applicable with a reason for each check. Browser and archive checks are not applicable only when those artifacts are neither provided nor promised. A missing runtime is not a pass. List defects by impact with file/exercise references and a reproducible example; distinguish proven defects from risks requiring live validation.
