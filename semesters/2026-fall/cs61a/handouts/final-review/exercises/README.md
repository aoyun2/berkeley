# CS 61A final review

Python is `final_py.py` with `test_final_py.py`. SQL is `queries.sql` with `schema.sql` and `test_final_sql.py`. Gleam is the project in `gleam_practice/`.

## Run

From this directory:

```bash
python -m unittest test_final_py.py -v
python -m unittest test_final_sql.py -v
```

Reference answers:

```bash
FINAL_PY_DIR=../solutions python -m unittest test_final_py.py -v
FINAL_SQL_DIR=../solutions python -m unittest test_final_sql.py -v
```

Gleam, from `gleam_practice`:

```bash
gleam test --target javascript
```

The page runs the Python and SQL checks. Gleam is checked by the command above.
