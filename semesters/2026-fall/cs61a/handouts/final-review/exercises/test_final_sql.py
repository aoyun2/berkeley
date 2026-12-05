"""Unit tests for CS 61A Final Review SQL exercises (S1-S4).

Run offline:
    python -m unittest test_final_sql.py -v
Test solutions:
    FINAL_SQL_DIR=../solutions python -m unittest test_final_sql.py -v
"""
import os
import sqlite3
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_PATH = os.path.join(HERE, "schema.sql")
QUERIES_DIR = os.path.abspath(os.environ.get("FINAL_SQL_DIR", HERE))
QUERIES_PATH = os.path.join(QUERIES_DIR, "queries.sql")


def canonical_key(row):
    return tuple(
        ("null" if v is None else type(v).__name__, "" if v is None else str(v))
        for v in row
    )


def load_base_sql():
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        return f.read()


def load_queries_sql():
    with open(QUERIES_PATH, encoding="utf-8") as f:
        return f.read()


FIXTURES = [
    {
        "name": "example",
        "patch_sql": "",
        "expected": {
            "s1": {
                "columns": ["name", "graded_count", "total_score"],
                "rows": [("Ada", 2, 175), ("Ben", 2, 175), ("Dia", 2, 166)],
                "ordered": True,
            },
            "s2": {
                "columns": ["mentee", "mentor", "mentee_max", "mentor_max"],
                "rows": [("Ben", "Ada", 95, 90), ("Cam", "Ada", 96, 90), ("Fay", "Dia", 86, 84)],
                "ordered": True,
            },
            "s3": {
                "columns": ["sid", "name", "track"],
                "rows": [(3, "Cam", "theory"), (5, "Eli", "systems"), (6, "Fay", "theory")],
                "ordered": True,
            },
            "s4": {
                "columns": ["track", "sid", "name", "total_graded"],
                "rows": [
                    ("systems", 2, "Ben", 263),
                    ("systems", 1, "Ada", 255),
                    ("theory", 3, "Cam", 166),
                    ("theory", 4, "Dia", 166),
                ],
                "ordered": True,
            },
        },
    },
    {
        "name": "ties-null-mentor-and-duplicates",
        "patch_sql": """
            DELETE FROM submissions;
            DELETE FROM assignments;
            DELETE FROM students;
            INSERT INTO students VALUES
              (1, 'Zoe', 'systems', NULL),
              (2, 'Amy', 'systems', 1),
              (3, 'Bob', 'theory', 2),
              (4, 'Bob', 'theory', 2);
            INSERT INTO assignments VALUES
              (1, 'Lab01', 'lab', 50),
              (2, 'Lab02', 'lab', 50),
              (3, 'Lab03', 'lab', 50),
              (4, 'H1', 'hw', 100);
            INSERT INTO submissions VALUES
              (1, 1, 1, NULL),
              (2, 2, 1, 40),
              (3, 2, 2, 40),
              (4, 2, 4, 99),
              (5, 3, 1, 50),
              (6, 3, 2, 30),
              (7, 3, 3, NULL),
              (8, 4, 1, 50),
              (9, 4, 4, 100);
        """,
        "expected": {
            "s1": {
                "columns": ["name", "graded_count", "total_score"],
                "rows": [("Amy", 2, 80), ("Bob", 2, 80)],
                "ordered": True,
            },
            "s2": {
                "columns": ["mentee", "mentor", "mentee_max", "mentor_max"],
                "rows": [("Bob", "Amy", 100, 99)],
                "ordered": True,
            },
            "s3": {
                "columns": ["sid", "name", "track"],
                "rows": [(3, "Bob", "theory"), (4, "Bob", "theory")],
                "ordered": True,
            },
            "s4": {
                "columns": ["track", "sid", "name", "total_graded"],
                "rows": [
                    ("systems", 2, "Amy", 179),
                    ("theory", 4, "Bob", 150),
                    ("theory", 3, "Bob", 80),
                ],
                "ordered": True,
            },
        },
    },
    {
        "name": "three-way-tie-and-null-only",
        "patch_sql": """
            DELETE FROM submissions;
            DELETE FROM assignments;
            DELETE FROM students;
            INSERT INTO students VALUES
              (1, 'Ion', 'theory', NULL),
              (2, 'Jax', 'theory', 1),
              (3, 'Kip', 'theory', 1),
              (4, 'Lea', 'theory', 2);
            INSERT INTO assignments VALUES
              (1, 'Lab01', 'lab', 100),
              (2, 'Lab02', 'lab', 100);
            INSERT INTO submissions VALUES
              (1, 1, 1, NULL),
              (2, 2, 1, 100),
              (3, 3, 1, 100),
              (4, 4, 1, 100);
        """,
        "expected": {
            "s1": {
                "columns": ["name", "graded_count", "total_score"],
                "rows": [],
                "ordered": True,
            },
            "s2": {
                "columns": ["mentee", "mentor", "mentee_max", "mentor_max"],
                "rows": [],
                "ordered": True,
            },
            "s3": {
                "columns": ["sid", "name", "track"],
                "rows": [(3, "Kip", "theory"), (4, "Lea", "theory")],
                "ordered": True,
            },
            "s4": {
                "columns": ["track", "sid", "name", "total_graded"],
                "rows": [
                    ("theory", 2, "Jax", 100),
                    ("theory", 3, "Kip", 100),
                ],
                "ordered": True,
            },
        },
    },
    {
        "name": "empty-submissions",
        "patch_sql": "DELETE FROM submissions;",
        "expected": {
            "s1": {
                "columns": ["name", "graded_count", "total_score"],
                "rows": [],
                "ordered": True,
            },
            "s2": {
                "columns": ["mentee", "mentor", "mentee_max", "mentor_max"],
                "rows": [],
                "ordered": True,
            },
            "s3": {
                "columns": ["sid", "name", "track"],
                "rows": [(3, "Cam", "theory"), (5, "Eli", "systems"), (6, "Fay", "theory")],
                "ordered": True,
            },
            "s4": {
                "columns": ["track", "sid", "name", "total_graded"],
                "rows": [],
                "ordered": True,
            },
        },
    },
]


class TestFinalSql(unittest.TestCase):
    def _run_fixture(self, fx, qname):
        base_sql = load_base_sql() + "\n" + fx["patch_sql"]
        queries_sql = load_queries_sql()

        ref = sqlite3.connect(":memory:")
        db = sqlite3.connect(":memory:")
        try:
            ref.executescript(base_sql)
            db.executescript(base_sql)
            db.executescript(queries_sql)

            for tbl in ("students", "assignments", "submissions"):
                ref_rows = sorted(ref.execute(f"SELECT * FROM {tbl}").fetchall(), key=canonical_key)
                got_rows = sorted(db.execute(f"SELECT * FROM {tbl}").fetchall(), key=canonical_key)
                self.assertEqual(ref_rows, got_rows, f"[{fx['name']}] source table {tbl} modified")

            spec = fx["expected"][qname]
            cur = db.execute(f"SELECT * FROM {qname}")
            got_cols = [d[0].lower() for d in cur.description] if cur.description else []
            got_rows = cur.fetchall()
            self.assertEqual(got_cols, spec["columns"], f"[{fx['name']}] {qname} column mismatch")
            if spec["ordered"]:
                self.assertEqual(got_rows, spec["rows"], f"[{fx['name']}] {qname} row/order mismatch")
            else:
                self.assertEqual(
                    sorted(got_rows, key=canonical_key),
                    sorted(spec["rows"], key=canonical_key),
                    f"[{fx['name']}] {qname} multiset mismatch",
                )
        finally:
            ref.close()
            db.close()

    def test_s1_multi_join_group_having(self):
        for fx in FIXTURES:
            with self.subTest(fixture=fx["name"]):
                self._run_fixture(fx, "s1")

    def test_s2_self_join_subquery_transfer(self):
        for fx in FIXTURES:
            with self.subTest(fixture=fx["name"]):
                self._run_fixture(fx, "s2")

    def test_s3_null_safe_anti_join(self):
        for fx in FIXTURES:
            with self.subTest(fixture=fx["name"]):
                self._run_fixture(fx, "s3")

    def test_s4_top_k_per_track_tiebreak(self):
        for fx in FIXTURES:
            with self.subTest(fixture=fx["name"]):
                self._run_fixture(fx, "s4")


if __name__ == "__main__":
    unittest.main()
