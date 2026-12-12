"""Tests for CS 61A Week 15 exercises: python tests.py [folder]"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, TARGET_DIR)
import week15  # noqa: E402


def check_e1_make_tracer():
    trace, log = week15.make_tracer()

    @trace
    def f(n):
        if n <= 1:
            return 1
        return n * f(n - 1)

    assert f(3) == 6
    expected = [
        ("enter", 0, "f", (3,)),
        ("enter", 1, "f", (2,)),
        ("enter", 2, "f", (1,)),
        ("exit", 2, "f", 1),
        ("exit", 1, "f", 2),
        ("exit", 0, "f", 6),
    ]
    assert log == expected, f"got log={log}"

    # Exception safety: depth must return to 0 after a raised error
    @trace
    def boom(x):
        if x == 0:
            raise ValueError("zero")
        return boom(x - 1)

    log.clear()
    try:
        boom(1)
        assert False, "expected ValueError"
    except ValueError:
        pass
    assert log == [("enter", 0, "boom", (1,)), ("enter", 1, "boom", (0,))]
    assert f(1) == 1
    assert log[-2:] == [("enter", 0, "f", (1,)), ("exit", 0, "f", 1)]


def check_e2_count_and_memo():
    def fib(n):
        if n <= 1:
            return n
        return fib(n - 1) + fib(n - 2)

    fib, stats = week15.count_and_memo(fib)
    assert fib(5) == 5
    assert stats == {"calls": 9, "misses": 6}, f"got stats={stats}"
    assert fib(5) == 5
    assert stats == {"calls": 10, "misses": 6}, f"got stats={stats}"


def check_e3_find_first_fault():
    # Buggy recursive sum where base case n == 0 returns 1 instead of 0:
    # bad_sum(2) -> bad_sum(1) -> bad_sum(0) returns 1, propagating 2 and 4 upward
    log = [
        ("enter", 0, "bad_sum", (2,)),
        ("enter", 1, "bad_sum", (1,)),
        ("enter", 2, "bad_sum", (0,)),
        ("exit", 2, "bad_sum", 1),
        ("exit", 1, "bad_sum", 2),
        ("exit", 0, "bad_sum", 4),
    ]
    oracle = lambda n: n * (n + 1) // 2
    fault = week15.find_first_fault(log, oracle)
    assert fault == ("bad_sum", (0,), 1, 0), f"got fault={fault}"

    # Clean log returns None
    clean_log = [
        ("enter", 0, "ok", (2,)),
        ("enter", 1, "ok", (1,)),
        ("exit", 1, "ok", 1),
        ("exit", 0, "ok", 3),
    ]
    assert week15.find_first_fault(clean_log, oracle) is None


def check_e4_k_anonymity_violations():
    rows = [
        {"zip": "94704", "age": 20, "grade": "A"},
        {"zip": "94704", "age": 20, "grade": "B"},
        {"zip": "94704", "age": 25, "grade": "A"},
        {"zip": "94110", "age": 31, "grade": "C"},
    ]
    snap = [dict(r) for r in rows]
    v2 = week15.k_anonymity_violations(rows, ("zip", "age"), 2)
    assert v2 == [(("94110", 31), 1), (("94704", 25), 1)], f"got {v2}"
    assert week15.k_anonymity_violations(rows, ("zip",), 2) == [(("94110",), 1)]
    assert week15.k_anonymity_violations([], ("zip",), 2) == []
    assert rows == snap

    for bad_args in [(rows, ("zip",), 0), (rows, ("zip",), True), (rows, (), 2)]:
        raised = False
        try:
            week15.k_anonymity_violations(*bad_args)
        except ValueError:
            raised = True
        assert raised, f"expected ValueError for {bad_args}"


def check_e5_fairness_audit():
    records = (
        [("A", 1, 1)] * 45
        + [("A", 0, 1)] * 15
        + [("A", 1, 0)] * 15
        + [("A", 0, 0)] * 25
        + [("B", 1, 1)] * 15
        + [("B", 0, 1)] * 5
        + [("B", 1, 0)] * 5
        + [("B", 0, 0)] * 75
    )
    audit = week15.fairness_audit(records)
    assert audit["A"]["n"] == 100
    assert math.isclose(audit["A"]["ppr"], 0.60, rel_tol=1e-9)
    assert math.isclose(audit["A"]["fpr"], 0.375, rel_tol=1e-9)
    assert math.isclose(audit["A"]["fnr"], 0.25, rel_tol=1e-9)
    assert math.isclose(audit["A"]["ppv"], 0.75, rel_tol=1e-9)

    assert audit["B"]["n"] == 100
    assert math.isclose(audit["B"]["ppr"], 0.20, rel_tol=1e-9)
    assert math.isclose(audit["B"]["fpr"], 0.0625, rel_tol=1e-9)
    assert math.isclose(audit["B"]["fnr"], 0.25, rel_tol=1e-9)
    assert math.isclose(audit["B"]["ppv"], 0.75, rel_tol=1e-9)

    # Zero-denominator safety
    edge = week15.fairness_audit([("C", 1, 0), ("C", 1, 0)])
    assert edge["C"]["fpr"] is None and edge["C"]["ppv"] is None
    assert math.isclose(edge["C"]["fnr"], 1.0)
    assert math.isclose(edge["C"]["ppr"], 0.0)
    assert week15.fairness_audit([]) == {}


def check_e6_disparate_impact_ratio():
    def g(ppr):
        return {"n": 100, "ppr": ppr, "fpr": None, "fnr": None, "ppv": None}
    dir_ = week15.disparate_impact_ratio
    di = dir_({"A": g(0.60), "B": g(0.20)})
    assert math.isclose(di, 1 / 3, rel_tol=1e-9), f"got di={di}"
    di3 = dir_({"A": g(0.5), "B": g(0.4), "C": g(0.25)})
    assert math.isclose(di3, 0.5, rel_tol=1e-9), f"got di={di3} for three groups"
    assert dir_({"A": g(0.5)}) is None, "one group: expected None"
    assert dir_({"A": g(0.0), "B": g(0.0)}) is None, "max ppr 0: expected None"
    assert dir_({"A": g(None), "B": g(0.3)}) is None, "ppr None: expected None"
    assert dir_({"A": g(0.0), "B": g(0.4)}) == 0, "min ppr 0: expected 0"


def check_e7_anonymize_records():
    rows = [
        {"zip": "94704", "age": 21, "grade": "A"},
        {"zip": "94709", "age": 28, "grade": "B"},
        {"zip": "94110", "age": 31, "grade": "A"},
        {"zip": "94114", "age": 39, "grade": "C"},
    ]
    snap = [dict(r) for r in rows]
    lvl, anon = week15.anonymize_records(rows, 2)
    assert lvl == 1, f"expected level 1, got {lvl}"
    assert anon == [
        {"zip": "947**", "age": "20-29", "grade": "A"},
        {"zip": "947**", "age": "20-29", "grade": "B"},
        {"zip": "941**", "age": "30-39", "grade": "A"},
        {"zip": "941**", "age": "30-39", "grade": "C"},
    ]
    assert rows == snap and anon[0] is not rows[0]

    # Already 2-anonymous at level 0
    rows0 = [
        {"zip": "94704", "age": 21, "grade": "A"},
        {"zip": "94704", "age": 21, "grade": "B"},
    ]
    lvl0, anon0 = week15.anonymize_records(rows0, 2)
    assert lvl0 == 0 and anon0 == rows0 and anon0[0] is not rows0[0]

    # Requires level 2
    rows2 = [
        {"zip": "94704", "age": 21, "grade": "A"},
        {"zip": "94110", "age": 35, "grade": "B"},
    ]
    lvl2, anon2 = week15.anonymize_records(rows2, 2)
    assert lvl2 == 2
    assert anon2 == [
        {"zip": "94***", "age": "20-39", "grade": "A"},
        {"zip": "94***", "age": "20-39", "grade": "B"},
    ]

    # Impossible k raises ValueError
    raised = False
    try:
        week15.anonymize_records(rows2, 3)
    except ValueError:
        raised = True
    assert raised, "expected ValueError when k=3 exceeds row count"


def main():
    checks = [
        ("E1 make_tracer", check_e1_make_tracer),
        ("E2 count_and_memo", check_e2_count_and_memo),
        ("E3 find_first_fault", check_e3_find_first_fault),
        ("E4 k_anonymity_violations", check_e4_k_anonymity_violations),
        ("E5 fairness_audit", check_e5_fairness_audit),
        ("E6 disparate_impact_ratio", check_e6_disparate_impact_ratio),
        ("E7 anonymize_records", check_e7_anonymize_records),
    ]
    failed = 0
    for name, fn in checks:
        try:
            fn()
            print(f"{name}: ok")
        except Exception as e:
            failed += 1
            print(f"{name}: FAIL ({type(e).__name__}: {e})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
