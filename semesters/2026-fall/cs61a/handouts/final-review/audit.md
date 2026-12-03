# Packet Audit: CS 61A Fall 2026 Final Review (`final-review`)

## 1. Scope and Deliverables
- **Scope:** Cumulative Fall 2026 CS 61A final exam review spanning Python (Weeks 1–9, 14–15), Gleam & ADTs & Interpreters (Fall 2026), SQL (Week 13), and Software Testing & Algorithmic Ethics (Weeks 14–15).
- **Files:**
  - `handout.tex` / `handout.pdf` (11 pp.): cumulative synthesis, 4 V4-inked figures, API breakdown tables, shortcuts/traps, 8 timed practice problems (`P1`–`P8`), and keyed hints (`H1`–`H8`).
  - `solutions.tex` / `solutions.pdf` (3 pp.): complete step-by-step solutions to `P1`–`P8`.
  - `exercises.html`: interactive browser practice page with Pyodide `v0.26.4` (`E1`–`E6`), `sql.js 1.12.0` (`E7`–`E8`), CodeMirror 5 Python/SQL/Gleam editors, Copy/Download `.py`/`.sql`/`.gleam`, and gated `<details>` self-review solutions.
  - `exercises/`: `README.md`, `final_py.py`, `test_final_py.py`, `schema.sql`, `queries.sql`, `test_final_sql.py`, `gleam_practice/` (`gleam.toml` with `name = "cs61a_gleam_practice"`, `manifest.toml`, `src/cs61a_gleam_practice.gleam`, `test/cs61a_gleam_practice_test.gleam`).
  - `solutions/`: `final_py.py`, `queries.sql`, `gleam_practice.gleam`.
  - `exercises.zip`: 11 starter/test/schema/README members under `exercises/` (excludes `solutions/`, `__pycache__/`, and `gleam_practice/build/`).

## 2. Curriculum & Objective Mapping

| Objective | Handout Section | Practice Problem | Hands-On Exercise |
|---|---|---|---|
| Env diagrams, HOF closures, `nonlocal` | §1.1, Fig. 1 | `P1` | `E1 make_rate_limiter` |
| Tree recursion + memoization with path state | §1.2 | — | `E2 count_constrained_ways` |
| `Link` in-place pointer rewiring & `Tree` pruning | §1.2, Fig. 2 | `P2` | `E3 interleave_dedup`, `E4 prune_paths`/`root_to_leaf_sums` |
| OOP inheritance, `super()`, lazy generators | §1.3 | `P3` | `E5 Stream`/`FilteredStream`/`merge_unique_sorted` |
| Exception-safe decorators & fault localization | §1.3 | — | `E6 make_profiler`/`deepest_error_call` (transfer) |
| Gleam lists, guards, `|>`, `use`, stdlib API | §2.1 | `P4` | `G1 longest_filtered_increasing` |
| `Expr`/`Operator` ADT, shadow-safe guards, `Let` | §2.3 | `P5` | `G2 count_matching`/`rename_var` |
| Interpreter `eval_env` with `Dict` & `Result` | §2.4, Fig. 3 | `P6` | `G3 eval_env` |
| Generic immutable `Tree(a)` HOF fold/flatten | §2.1, §2.3 | — | `G4 tree_fold`/`tree_flatten`/`tree_count` |
| SQL multi-joins, `GROUP BY`/`HAVING`, self-joins, `NULL` | §3.1–§3.2, Fig. 4 | `P7` | `E7`, `E8` |
| Testing & $k$-anonymity / fairness metrics | §4 | `P8` | Covered in Week 14–15 packets |

## 3. Provenance & Publication Policy
- Verified against `semesters/2026-fall/cs61a/course-profile.md` (`publish_solutions: true`, authorized 2026-12-03).
- All synthesis examples, `P1`–`P8`, `E1`–`E8`, and `G1`–`G4` are 100% original review items; zero Fall 2026 graded homework, lab, or project questions appear.
- `exercises.zip` excludes `solutions/` so downloaded archives contain only starter files, tests, schemas, and `README.md`.

## 4. Verification & Acceptance Record

| Check | Status | Details |
|---|---|---|
| Python reference (`Python 3.12.10`) | **pass** | `FINAL_PY_DIR=../solutions python -m unittest test_final_py.py -v` -> 6/6 OK (`0.000s`). |
| Python starter (`exercises/final_py.py`) | **pass** | `python -m unittest test_final_py.py -v` -> 6 controlled `NotImplementedError` errors (`rc=1`). |
| SQL reference (`sqlite3`) | **pass** | `FINAL_SQL_DIR=../solutions python -m unittest test_final_sql.py -v` -> 2/2 tests across all 3 fixtures (`example`, `ties-null-mentor-and-duplicates`, `empty-submissions`) OK (`0.006s`). |
| SQL starter (`exercises/queries.sql`) | **pass** | `python -m unittest test_final_sql.py -v` -> 6/6 fixture subtests fail cleanly on column mismatch (`['unfinished']`). |
| Gleam reference (`gleam 1.19.2`, `node v24.19.0`) | **pass** | `gleam test --target javascript` with `gleam_stdlib v1.3.0` & `gleeunit v1.11.0` -> 4/4 passed (`0.19s`). |
| Gleam starter (`cs61a_gleam_practice.gleam`) | **pass** | `gleam test --target javascript` -> 0 passed, 4 `todo` failures (`rc=1`). |
| Misconception negative suite (14 cases) | **pass** | All 6 Python (`E1`–`E6`), 3 SQL (`E7` `COUNT(*)` without `IS NOT NULL`, `E7` `GROUP BY name`, `E8` `COALESCE` NULL mentor), and 5 Gleam (`G1` `>=`, `G2` pattern shadow, `G2` `Let` shadow leak, `G3` unchecked `/ 0`, `G4` reversed branches) failed as expected (`rc=1`). |
| Fresh-ZIP extraction parity | **pass** | Extracted `exercises.zip` (11 files) into clean temp dir: starter Python/SQL/Gleam all exited `1`; copying `solutions/` overrides made Python, SQL, and `gleam test --target javascript` all exit `0`. |
| HTML / source parity & JS check | **pass** | Verified all Python & Gleam exported symbols match across `exercises/`, `solutions/`, and `exercises.html`; `HARNESS_PY` passed all 6 Python reference solutions; `node --check` on `exercises.html` inline JS exited `0`. |
| LaTeX & `check_handout.py` (`MiKTeX-pdfTeX 4.23`) | **pass** | Two-pass `pdflatex` on `handout.tex` and `solutions.tex` exited `0` with 0 overfull hboxes and 0 undefined references; `scripts/check_handout.py` exited `0` (`0 findings`). |
| Visual page & 240 DPI figure check | **pass** | Inspected 150–240 DPI renders of `handout.pdf` and `solutions.pdf`; confirmed V4 ink strokes, glyph halos, arrow clearances, `longtable` headers, and zero page-break cutoffs. |
| Live browser CDN run (`Pyodide` / `sql.js`) | **not tested** | Requires live browser over HTTP(S) against `cdn.jsdelivr.net` and `cdnjs.cloudflare.com` CDN bundles; verified offline via Python/SQLite/Node harnesses (`HARNESS_PY` and `SQL_FIXTURES`). |
