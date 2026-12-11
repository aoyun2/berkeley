# Course Profile: CS 61A (Fall 2026)

- **Term:** Fall 2026
- **Course:** COMPSCI 61A — Structure and Interpretation of Computer Programs
- **Text / Reference:** *Composing Programs* (3rd ed.); original instructional packets and original coding exercises only (official homework, lab, and project questions are excluded per `handout-standard.md` Section 5b).
- **Runtimes & Permitted Libraries:**
  - Python packets (Weeks 1--4, 14--15, Final Review): Python 3 standard library only (`io`, `contextlib`, `math` in test suites; browser Pyodide `v0.26.4` CDN).
  - SQL packet (Week 13, Final Review): SQLite 3 (offline Python `sqlite3`; browser `sql.js 1.12.0` CDN).
  - Gleam packets (Fall 2026 Finals 1--6 & Final Review hands-on exercises): Gleam compiler (`gleam test --target javascript` with Node.js and `gleam_stdlib`), following Fall 2026 `gleam_subset.html` and `gleam_stdlib.html`.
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
`publish_solutions: true` (authorized by Aaron on 2026-12-03 for CS 61A finals prep, Gleam-converted past finals, Final Review packet, and hands-on implementation exercises on the course site).

- **Policy rule:** Only original instructional packets, non-homework exercises, and public CS 61A past-exam study conversions/solutions are published; official Fall 2026 homework/project questions remain excluded per `handout-standard.md` Section 5b.

## Final exam scope, December 4

Ed 1901 sets the cutoff at lecture 36. Lectures 32–33 cover browsers and applications. The final review includes exact call counts, memoization, non-mutating Link and Tree operations, Gleam, Animator Phase 1 concepts, and SQL aggregation. The later testing, ethics, database design, and search lessons remain in their weekly folders. Each past final identifies the parts to skip for a timed Fall 2026 run. Spring 2016 is the older challenge paper.

## Canonical Notation

| Concept | Canonical LaTeX / Code | Avoid |
| --- | --- | --- |
| Inline identifiers & literals | `\cd{...}` | raw `\texttt{...}` or unformatted names |
| Inline highlighted code | `\pycd@...@`, `\sqlcd@...@`, `\gleamcd@...@` | unhighlighted multi-token snippets |
| Environment frames | `Global frame`, `f1`, `f2`, `[parent=...]`, `Return value` | arbitrary frame names (`E1`, `frame A`) |
| Function objects in diagrams | `func name(params) [parent=...]` | omitting `[parent=...]` |
| Linked lists & trees | `Link(first, rest=())`, empty list `()`, `Tree(label, branches=())`, `is_leaf(t)` | `Node`, `val`/`children`, `t.is_leaf()` |
| Asymptotic growth | `\Theta(\cdot)`, `O(\cdot)` | bare `~ n^2` |
