# CS 61A Fall 2026 Final Review — Hands-On Implementation Practice

Offline implementation exercises covering Python (`E1`–`E6`), SQL (`E7`–`E8`), and Gleam (`G1`–`G4`).

## Directory Contents

- `final_py.py` — Starter stubs for Python tasks `E1`–`E6` (`Link` and `Tree` classes included)
- `test_final_py.py` — Standard-library `unittest` suite for `E1`–`E6`
- `schema.sql` — SQLite schema and sample dataset (`students`, `assignments`, `submissions`)
- `queries.sql` — Starter stubs for SQL tasks `E7`–`E8`
- `test_final_sql.py` — Standard-library `unittest` + `sqlite3` suite for `E7`–`E8`
- `gleam_practice/` — Gleam project `cs61a_gleam_practice` (`src/cs61a_gleam_practice.gleam`, `test/cs61a_gleam_practice_test.gleam`) for `G1`–`G4`

## Offline Run Commands

Extract `exercises.zip` into a clean directory, `cd exercises`, and run:

### Python (`E1`–`E6`)
```bash
python -m unittest test_final_py.py -v
```

### SQL (`E7`–`E8`)
```bash
python -m unittest test_final_sql.py -v
```

### Gleam (`G1`–`G4`, requires Gleam 1.x + Node.js)
```bash
cd gleam_practice
gleam test --target javascript
```

## Runtime & Policy Notes

- Python tasks use Python 3 standard library only (`E1`–`E6` also run live in the browser via Pyodide `v0.26.4` on `exercises.html`).
- SQL tasks use SQLite 3 (`E7`–`E8` also run live in the browser via `sql.js 1.12.0` on `exercises.html`).
- Gleam tasks (`G1`–`G4`) edit in-browser with syntax highlighting and Copy/Download `.gleam`; their test suite runs locally via `gleam test --target javascript`.
- All exercises are original final-review problems (no Fall 2026 graded homework, lab, or project items).
