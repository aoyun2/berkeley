# Course Profile: CS 61A (Fall 2026)

- **Term:** Fall 2026
- **Course:** COMPSCI 61A — Structure and Interpretation of Computer Programs
- **Text / Reference:** *Composing Programs* (3rd ed.); original instructional packets and original coding exercises only (official homework, lab, and project questions are excluded per `handout-standard.md` Section 5b).
- **Runtimes & Permitted Libraries:**
  - Python packets (Weeks 1--4, 14--15): Python 3 standard library only (`io`, `contextlib`, `math` in test suites; browser Pyodide `v0.26.4` CDN for Weeks 14--15).
  - SQL packet (Week 13): SQLite 3 (offline Python `sqlite3`; browser `sql.js 1.12.0` CDN).
- **Topic Sequence in Repo:**
  - Week 1 (`2026-08-24-functions`): expressions, names, functions, `return` vs `print`
  - Week 2 (`2026-08-31-control-higher-order`): boolean control, `while` digit loops, higher-order closures
  - Week 3 (`2026-09-07-lambda-midterm1-review`): lambda expressions, currying, timed Midterm 1 practice
  - Week 4 (`2026-09-14-recursion`): recursion, helper recursion, tree recursion
  - Week 13 (`2026-11-16-tables-sql-aggregation`): SQL tables, joins, `GROUP BY`, `HAVING`, subqueries
  - Week 14 (`2026-11-23-software-testing`): specification vs. implementation testing, equivalence partitions, test doubles, regression & mutation testing
  - Week 15 (`2026-11-30-software-tracing-ethics`): execution tracing decorators, memoization profiling, $k$-anonymity, confusion-matrix fairness auditing, synthesis
  - Weeks 5--12: not authored in this checkout (`index.html` lists them as `not yet posted`).

## Publication Settings
`publish_solutions: false`

- **Default rule:** Do not expose new solution files or add solution links automatically.
- **Observed existing state:** `semesters/2026-fall/cs61a/index.html` links Weeks 13, 14, and 15 (`handout.pdf`, `solutions.pdf`, `exercises.html`, `exercises.zip` for original non-homework practice only per explicit task scope); `index.html` marks Weeks 1--12 as `not yet posted`. Weeks 1--4 `solutions.pdf` and `exercises.zip` exist on disk for local review only.
