"""Tests for CS 61A Week 14 exercises: python tests.py [folder]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, TARGET_DIR)
import week14  # noqa: E402


# ---- Reference & mutant definitions for E2, E4, E5, E6 ----

def _ref_clamp(values, low, high):
    if low > high:
        raise ValueError("low > high")
    return [low if v < low else (high if v > high else v) for v in values]


def _clamp_mutants():
    def mut_no_high_clamp(values, low, high):
        if low > high:
            raise ValueError("low > high")
        return [low if v < low else v for v in values]

    def mut_in_place(values, low, high):
        if low > high:
            raise ValueError("low > high")
        for i, v in enumerate(values):
            values[i] = low if v < low else (high if v > high else v)
        return values

    def mut_no_value_error(values, low, high):
        return [low if v < low else (high if v > high else v) for v in values]

    def mut_bad_negative_bound(values, low, high):
        if low > high:
            raise ValueError("low > high")
        return [0 if v < 0 else (high if v > high else v) for v in values]

    return [
        ("missing_high_clamp", mut_no_high_clamp),
        ("mutates_input_in_place", mut_in_place),
        ("ignores_low_gt_high", mut_no_value_error),
        ("clamps_negative_to_zero", mut_bad_negative_bound),
    ]


def _ref_merge(intervals):
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))
    return merged


def _merge_mutants():
    def mut_no_sort(intervals):
        if not intervals:
            return []
        merged = [intervals[0]]
        for start, end in intervals[1:]:
            ps, pe = merged[-1]
            if start <= pe:
                merged[-1] = (ps, max(pe, end))
            else:
                merged.append((start, end))
        return merged

    def mut_strict_overlap_only(intervals):
        if not intervals:
            return []
        ordered = sorted(intervals)
        merged = [ordered[0]]
        for start, end in ordered[1:]:
            ps, pe = merged[-1]
            if start < pe:
                merged[-1] = (ps, max(pe, end))
            else:
                merged.append((start, end))
        return merged

    def mut_overwrite_end(intervals):
        if not intervals:
            return []
        ordered = sorted(intervals)
        merged = [ordered[0]]
        for start, end in ordered[1:]:
            ps, pe = merged[-1]
            if start <= pe:
                merged[-1] = (ps, end)
            else:
                merged.append((start, end))
        return merged

    def mut_sorts_in_place(intervals):
        intervals.sort()
        return _ref_merge(intervals)

    return [
        ("assumes_presorted", mut_no_sort),
        ("misses_touching_endpoints", mut_strict_overlap_only),
        ("shrinks_nested_interval", mut_overwrite_end),
        ("mutates_input_list", mut_sorts_in_place),
    ]


def _ref_apply_tx(balances, txs):
    updated = dict(balances)
    for op, acct, amt in txs:
        if acct not in updated:
            raise ValueError("unknown account")
        if amt <= 0:
            raise ValueError("non-positive amount")
        if op == "deposit":
            updated[acct] += amt
        elif op == "withdraw":
            if amt > updated[acct]:
                raise ValueError("overdraft")
            updated[acct] -= amt
        else:
            raise ValueError("unknown op")
    return updated


def _tx_mutants():
    def mut_forbid_zero_balance(balances, txs):
        updated = dict(balances)
        for op, acct, amt in txs:
            if acct not in updated or amt <= 0:
                raise ValueError("bad input")
            if op == "deposit":
                updated[acct] += amt
            elif op == "withdraw":
                if amt >= updated[acct]:
                    raise ValueError("overdraft")
                updated[acct] -= amt
            else:
                raise ValueError("bad op")
        return updated

    def mut_allows_zero_amt(balances, txs):
        updated = dict(balances)
        for op, acct, amt in txs:
            if acct not in updated or amt < 0:
                raise ValueError("bad input")
            if op == "deposit":
                updated[acct] += amt
            elif op == "withdraw":
                if amt > updated[acct]:
                    raise ValueError("overdraft")
                updated[acct] -= amt
            else:
                raise ValueError("bad op")
        return updated

    def mut_mutates_input(balances, txs):
        for op, acct, amt in txs:
            if acct not in balances or amt <= 0:
                raise ValueError("bad input")
            if op == "deposit":
                balances[acct] += amt
            elif op == "withdraw":
                if amt > balances[acct]:
                    raise ValueError("overdraft")
                balances[acct] -= amt
            else:
                raise ValueError("bad op")
        return balances

    def mut_allows_overdraft(balances, txs):
        updated = dict(balances)
        for op, acct, amt in txs:
            if acct not in updated or amt <= 0:
                raise ValueError("bad input")
            if op == "deposit":
                updated[acct] += amt
            elif op == "withdraw":
                updated[acct] -= amt
            else:
                raise ValueError("bad op")
        return updated

    return [
        ("forbids_zero_remaining_balance", mut_forbid_zero_balance),
        ("allows_zero_amount", mut_allows_zero_amt),
        ("mutates_input_dict", mut_mutates_input),
        ("allows_overdraft", mut_allows_overdraft),
    ]


# ---- Exercise checks ----

def check_e1_binary_search_left():
    assert week14.binary_search_left([], 10) == 0
    assert week14.binary_search_left([5], 3) == 0
    assert week14.binary_search_left([5], 5) == 0
    assert week14.binary_search_left([5], 8) == 1
    data = [-10, -4, -4, 0, 7, 7, 7, 20]
    snap = list(data)
    assert week14.binary_search_left(data, -20) == 0
    assert week14.binary_search_left(data, -4) == 1
    assert week14.binary_search_left(data, 7) == 4
    assert week14.binary_search_left(data, 15) == 7
    assert week14.binary_search_left(data, 99) == 8
    assert data == snap, "binary_search_left mutated input"


def check_e2_clamp_suite():
    week14.test_clamp_range_suite(_ref_clamp)
    for name, mut in _clamp_mutants():
        caught = False
        try:
            week14.test_clamp_range_suite(mut)
        except NotImplementedError:
            raise
        except Exception:
            caught = True
        assert caught, f"test_clamp_range_suite missed mutant: {name}"


def check_e3_sliding_limiter():
    now = [100.0]
    clock = lambda: now[0]
    lim = week14.SlidingLimiter(2, 10.0, clock)
    assert lim.allow() is True
    now[0] = 104.0
    assert lim.allow() is True
    now[0] = 109.9
    assert lim.allow() is False, "3rd call inside window should be rejected"
    # Rejected call at 109.9 must not consume quota at 110.0 when t=100.0 expires
    now[0] = 110.0
    assert lim.allow() is True, "t=100.0 expired at t=110.0 (now - t >= window)"
    assert lim.allow() is False, "now 2 active calls (104.0 and 110.0)"
    now[0] = 120.0
    assert lim.allow() is True

    # Invalid config raises ValueError
    for bad in [(0, 5, clock), (2, 0, clock), (True, 5, clock)]:
        raised = False
        try:
            week14.SlidingLimiter(*bad)
        except ValueError:
            raised = True
        assert raised, f"expected ValueError for {bad}"


def check_e4_merge_suite():
    week14.test_merge_intervals_suite(_ref_merge)
    for name, mut in _merge_mutants():
        caught = False
        try:
            week14.test_merge_intervals_suite(mut)
        except NotImplementedError:
            raise
        except Exception:
            caught = True
        assert caught, f"test_merge_intervals_suite missed mutant: {name}"


def check_e5_evaluate_mutants():
    def suite(fn):
        assert fn(2, 3) == 5
        assert fn(0, 0) == 0

    mutants = [
        ("sub", lambda a, b: a - b),
        ("mul", lambda a, b: a * b),
        ("ok_copy", lambda a, b: a + b),
        ("crash", lambda a, b: 1 // 0),
    ]
    caught, uncaught = week14.evaluate_mutants(suite, mutants)
    assert caught == ["crash", "mul", "sub"], f"got caught={caught}"
    assert uncaught == ["ok_copy"], f"got uncaught={uncaught}"

    assert week14.evaluate_mutants(suite, []) == ([], [])


def check_e6_apply_transactions():
    start = {"alice": 50, "bob": 10}
    snap = dict(start)
    out = week14.apply_transactions(start, [("deposit", "alice", 25), ("withdraw", "bob", 10)])
    assert out == {"alice": 75, "bob": 0}
    assert start == snap, "apply_transactions mutated input"
    assert week14.apply_transactions(start, []) == {"alice": 50, "bob": 10}

    for bad in [
        [("withdraw", "bob", 11)],
        [("deposit", "alice", 0)],
        [("withdraw", "alice", -1)],
        [("deposit", "charlie", 5)],
        [("noop", "alice", 5)],
    ]:
        raised = False
        try:
            week14.apply_transactions(start, bad)
        except ValueError:
            raised = True
        assert raised, f"expected ValueError for {bad}"
        assert start == snap, "apply_transactions mutated input"


def check_e7_apply_transactions_suite():
    week14.test_apply_transactions_suite(_ref_apply_tx)
    for name, mut in _tx_mutants():
        caught = False
        try:
            week14.test_apply_transactions_suite(mut)
        except NotImplementedError:
            raise
        except Exception:
            caught = True
        assert caught, f"test_apply_transactions_suite missed mutant: {name}"


def main():
    checks = [
        ("E1 binary_search_left", check_e1_binary_search_left),
        ("E2 test_clamp_range_suite", check_e2_clamp_suite),
        ("E3 SlidingLimiter", check_e3_sliding_limiter),
        ("E4 test_merge_intervals_suite", check_e4_merge_suite),
        ("E5 evaluate_mutants", check_e5_evaluate_mutants),
        ("E6 apply_transactions", check_e6_apply_transactions),
        ("E7 test_apply_transactions_suite", check_e7_apply_transactions_suite),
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
