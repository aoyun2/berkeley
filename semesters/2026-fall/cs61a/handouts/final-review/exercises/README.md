# CS 61A Fall 2026 Final Review — Hands-On Implementation Practice

Offline implementation exercises covering Python (`E1`–`E8`), SQL (`S1`–`S4`), and Gleam (`G1`–`G6`) — 18 tasks total.

## Directory Contents

- `final_py.py` — Starter stubs for Python tasks `E1`–`E8` (`Link` and `Tree` classes included)
- `test_final_py.py` — Standard-library `unittest` suite for `E1`–`E8`
- `schema.sql` — SQLite schema and sample dataset (`students`, `assignments`, `submissions`)
- `queries.sql` — Starter stubs for SQL tasks `S1`–`S4`
- `test_final_sql.py` — Standard-library `unittest` + `sqlite3` suite for `S1`–`S4`
- `gleam_practice/` — Gleam project `cs61a_gleam_practice` (`src/cs61a_gleam_practice.gleam`, `test/cs61a_gleam_practice_test.gleam`) for `G1`–`G6`

## Offline Run Commands

Extract `exercises.zip` into a clean directory, `cd exercises`, and run:

### Python (`E1`–`E8`)
```bash
python -m unittest test_final_py.py -v
```

### SQL (`S1`–`S4`)
```bash
python -m unittest test_final_sql.py -v
```

### Gleam (`G1`–`G6`, requires Gleam 1.x + Node.js)
```bash
cd gleam_practice
gleam test --target javascript
```

## Runtime & Policy Notes

- Python tasks (`E1`–`E8`) use Python 3 standard library only and also run live in the browser via Pyodide `v0.26.4` on `exercises.html`.
- SQL tasks (`S1`–`S4`) use SQLite 3 and also run live in the browser via `sql.js 1.12.0` on `exercises.html`.
- Gleam tasks (`G1`–`G6`) edit in-browser with syntax highlighting and Copy/Download `.gleam`; their type-checker and `gleeunit` suite run locally via `gleam test --target javascript`.
- All exercises are original final-review problems (no Fall 2026 graded homework, lab, or project items).
