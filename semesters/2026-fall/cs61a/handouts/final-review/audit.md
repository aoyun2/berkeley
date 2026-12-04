# Packet Audit: CS 61A Fall 2026 Final Review (`final-review`)

## 1. Scope and Deliverables
- **Scope:** Cumulative Fall 2026 CS 61A final exam review spanning Python (Weeks 1–9, 14–15), Gleam ADTs, `WaitList` streams, and closure interpreters (Fall 2026), SQL (Week 13), Software Testing & Algorithmic Ethics (Weeks 14–15), and DeNero-style Fill-in-the-Blank & Trace Strategy Guides.
- **Files:**
  - `handout.tex` / `handout.pdf` (21 pp.): cumulative synthesis, 6 V4-inked figures, API breakdown tables, shortcuts/traps, 6 DeNero Fill-in-the-Blank & Trace Strategy Guides (§5.1–§5.6), 16 timed practice problems (`P1`–`P16`, including A+ Boss challenges `P15`–`P16`), and keyed hints (`H1`–`H16`).
  - `solutions.tex` / `solutions.pdf` (8 pp.): complete step-by-step solutions and walkthrough traces for `P1`–`P16`.
  - `exercises.html`: interactive 18-task browser practice page with Pyodide `v0.26.4` (`E1`–`E8`), `sql.js 1.12.0` (`S1`–`S4`), `0 / 12 live ok` score counter, CodeMirror 5 Python/SQL/Gleam editors (`G1`–`G6` with honest offline-execution notice for `gleam test --target javascript`), Copy/Reset/Download `.py`/`.sql`/`.gleam`, and gated `<details>` self-review solutions.
  - `exercises/`: `README.md`, `final_py.py`, `test_final_py.py`, `schema.sql`, `queries.sql`, `test_final_sql.py`, `gleam_practice/` (`gleam.toml` with `name = "cs61a_gleam_practice"`, `manifest.toml`, `src/cs61a_gleam_practice.gleam`, `test/cs61a_gleam_practice_test.gleam`).
  - `solutions/`: `final_py.py`, `queries.sql`, `gleam_practice.gleam`.
  - `exercises.zip`: 11 starter/test/schema/README members under `exercises/` (excludes `solutions/`, `__pycache__/`, and `gleam_practice/build/`).

## 2. Curriculum & Objective Mapping

| Objective | Handout Section | Practice Problem | Hands-On Exercise |
|---|---|---|---|
| Env diagrams, HOF closures, `nonlocal`, mutable defaults | §1.1, §5.1, Fig. 1 | `P1`, `P9` | `E1 make_rate_limiter` |
| Tree recursion + constrained memoization & DAG caching | §1.2, §5.2 | `P10`, `P15(c)` | `E2 count_constrained_ways`, `E8 make_dag_counter` |
| `Link` in-place pointer rewiring & `Tree` pruning/paths | §1.2, §5.3, Fig. 2 | `P2`, `P15(a)-(b)` | `E3 interleave_dedup`, `E4`, `E8 tree_to_path_links`/`partition_link` |
| OOP inheritance, cooperative diamond `super()`, generators | §1.3, §5.4, Fig. 3 | `P3`, `P11` | `E5 Stream`/`FilteredStream`/`merge_unique_sorted`, `E7 Account`/`CheckingAccount`/`TransactionFilter` |
| Exception-safe decorators & fault localization | §1.3 | — | `E6 make_profiler`/`deepest_error_call` (transfer) |
| Gleam lists, guards, `|>`, `use`, stdlib API | §2.1, §2.2, §5.5 | `P4` | `G1 longest_filtered_increasing` |
| `Expr`/`Operator` ADT, shadow-safe guards, `Tree(a)` HOF | §2.3, §5.5 | `P5` | `G2 count_matching`/`rename_var`, `G4 tree_fold`/`tree_flatten`/`tree_count` |
| Expression & Animator closure evaluators (`eval_env`, `VClosure`) | §2.4, §5.5, Fig. 4 | `P6`, `P13`, `P16(b)` | `G3 eval_env`, `G5 eval_closure` |
| Lazy thunked streams (`WaitList`, `fn() -> WaitList`) | §2.5, §5.5, Fig. 5 | `P12`, `P16(a)` | `G6 take_stream`/`map_stream`/`zip_add`/`fib_stream` |
| SQL multi-joins, `GROUP BY`/`HAVING`, self-joins, `NOT EXISTS`, top-$k$ | §3.1–§3.2, §5.6, Fig. 6 | `P7`, `P14` | `S1`, `S2`, `S3`, `S4` |
| Testing & $k$-anonymity / fairness metrics | §4 | `P8` | Covered in Week 14–15 packets |

## 3. Provenance & Publication Policy
- Verified against `semesters/2026-fall/cs61a/course-profile.md` (`publish_solutions: true`, authorized 2026-12-03).
- All synthesis examples, `P1`–`P16`, `E1`–`E8`, `S1`–`S4`, and `G1`–`G6` are 100% original review items; zero Fall 2026 graded homework, lab, or project questions appear.
- `exercises.zip` excludes `solutions/` so downloaded archives contain only starter files, tests, schemas, and `README.md`.

## 4. Verification & Acceptance Record

| Check | Status | Details |
|---|---|---|
| Python reference (`Python 3.12.10`) | **pass** | `FINAL_PY_DIR=../solutions python -m unittest test_final_py.py -v` -> 8/8 OK (`0.001s`). |
| Python starter (`exercises/final_py.py`) | **pass** | `python -m unittest test_final_py.py -v` -> 8 controlled `NotImplementedError` errors (`rc=1`). |
| SQL reference (`sqlite3`) | **pass** | `FINAL_SQL_DIR=../solutions python -m unittest test_final_sql.py -v` -> 4/4 tests across all 4 fixtures (`example`, `ties-null-mentor-and-duplicates`, `three-way-tie-and-null-only`, `empty-submissions` = 16 subtests) OK (`0.019s`). |
| SQL starter (`exercises/queries.sql`) | **pass** | `python -m unittest test_final_sql.py -v` -> 16/16 fixture subtests fail cleanly on column mismatch (`['unfinished']`). |
| Gleam reference (`gleam 1.19.2`, `node v24.19.0`) | **pass** | `gleam test --target javascript` with `gleam_stdlib v1.3.0` & `gleeunit v1.11.0` -> 6/6 passed (`0.05s`). |
| Gleam starter (`cs61a_gleam_practice.gleam`) | **pass** | `gleam test --target javascript` -> 0 passed, 6 `todo` failures (`rc=1`). |
| Misconception negative suite (23 mutants) | **pass** | All 10 Python (`E1`–`E8`), 6 SQL (`S1`–`S4`, including `NOT IN` on `NULL` & missing tie-breaker on 3-way tie), and 7 Gleam (`G1`–`G6`, including dynamic-scope `App` & unguarded `take_stream`) mutants failed as expected (`rc != 0`). |
| Fresh-ZIP extraction parity | **pass** | Extracted `exercises.zip` (11 members) into clean temp dir: starter Python/SQL/Gleam all exited non-zero; copying `solutions/` overrides made Python (`8/8`), SQL (`4/4`), and `gleam test --target javascript` (`6/6`) all exit `0`. |
| HTML / source parity & JS check | **pass** | `HARNESS_PY` passed `8/8` Python reference solutions; `SQL_FIXTURES` passed all `4 x 4 = 16` SQLite fixture checks; `node --check` on `exercises.html` inline JS exited `0`. |
| LaTeX & `check_handout.py` (`MiKTeX-pdfTeX 4.23`) | **pass** | Two-pass `pdflatex` on `handout.tex` (21 pp.) and `solutions.tex` (8 pp.) exited `0` with 0 errors and 0 overfull hboxes; `scripts/check_handout.py` exited `0` (`0 findings`). |
| Visual page & 180 DPI figure check | **pass** | Inspected 120–180 DPI renders of `handout.pdf` (pp. 4, 10, 19, 21) and `solutions.pdf` (p. 6); confirmed V4 ink strokes, glyph halos, diamond MRO & `WaitList` thunk diagrams, and zero page-break cutoffs. |
| Live browser CDN run (`Pyodide` / `sql.js`) | **not tested** | Requires live browser over HTTP(S) against `cdn.jsdelivr.net` and `cdnjs.cloudflare.com` CDN bundles; verified offline via Python/SQLite/Node harnesses (`HARNESS_PY` and `SQL_FIXTURES`). |
