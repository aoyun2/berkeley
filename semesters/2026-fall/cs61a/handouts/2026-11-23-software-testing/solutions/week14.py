"""Reference solutions for CS 61A Week 14 exercises."""


def binary_search_left(nums, target):
    """Return the leftmost index where target can be inserted in sorted nums."""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def test_clamp_range_suite(fn):
    """Spec-driven test suite for clamp_range(values, low, high)."""
    # Ordinary and boundary interior values
    original = [-5, 0, 3, 10, 15]
    snapshot = list(original)
    res = fn(original, 0, 10)
    assert res == [0, 0, 3, 10, 10], f"unexpected clamp result: {res}"
    assert original == snapshot, "clamp_range mutated caller's list"
    assert res is not original, "clamp_range must return a new list"

    # Empty list and singleton equal-bound window (low == high)
    assert fn([], -2, 2) == []
    assert fn([-3, 4, 9], 4, 4) == [4, 4, 4]

    # Negative bounds
    assert fn([-10, -5, 0], -8, -2) == [-8, -5, -2]

    # Invalid bounds must raise ValueError
    raised = False
    try:
        fn([1, 2], 5, 4)
    except ValueError:
        raised = True
    assert raised, "expected ValueError when low > high"


class SlidingLimiter:
    """Rate limiter allowing at most `limit` requests in (now - window, now]."""

    def __init__(self, limit, window, clock):
        if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
            raise ValueError("limit must be a positive integer")
        if window <= 0:
            raise ValueError("window must be positive")
        self.limit = limit
        self.window = window
        self.clock = clock
        self._timestamps = []

    def allow(self):
        now = self.clock()
        cutoff = now - self.window
        self._timestamps = [t for t in self._timestamps if t > cutoff]
        if len(self._timestamps) < self.limit:
            self._timestamps.append(now)
            return True
        return False


def test_merge_intervals_suite(fn):
    """Spec-driven test suite for merge_intervals(intervals)."""
    # Empty and singleton
    assert fn([]) == []
    assert fn([(2, 5)]) == [(2, 5)]

    # Unsorted input + touching endpoints + nested interval + non-mutation
    raw = [(8, 10), (1, 4), (4, 6), (2, 3)]
    snap = list(raw)
    merged = fn(raw)
    assert merged == [(1, 6), (8, 10)], f"unexpected merge: {merged}"
    assert raw == snap, "merge_intervals mutated input list"

    # Negative coordinates and zero-length point interval
    assert fn([(-5, -2), (-3, -1), (0, 0)]) == [(-5, -1), (0, 0)]


def evaluate_mutants(test_fn, mutants):
    """Classify each (name, mutant_fn) pair as caught or uncaught by test_fn."""
    caught = []
    uncaught = []
    for name, mutant_fn in mutants:
        try:
            test_fn(mutant_fn)
        except Exception:
            caught.append(name)
        else:
            uncaught.append(name)
    return sorted(caught), sorted(uncaught)


def apply_transactions(balances, txs):
    """Apply (op, account, amount) transactions cleanly without mutating balances."""
    updated = dict(balances)
    for op, acct, amt in txs:
        if acct not in updated:
            raise ValueError(f"unknown account: {acct}")
        if amt <= 0:
            raise ValueError(f"amount must be positive: {amt}")
        if op == "deposit":
            updated[acct] += amt
        elif op == "withdraw":
            if amt > updated[acct]:
                raise ValueError(f"overdraft on {acct}")
            updated[acct] -= amt
        else:
            raise ValueError(f"unknown op: {op}")
    return updated


def test_apply_transactions_suite(fn):
    """Spec-driven test suite for apply_transactions(balances, txs)."""
    base = {"ana": 100, "ben": 25}
    snap = dict(base)

    # Empty transaction list returns equal copy without aliasing
    empty_res = fn(base, [])
    assert empty_res == {"ana": 100, "ben": 25}
    assert empty_res is not base, "must return a new dictionary"

    # Deposit and exact-zero boundary withdrawal
    res = fn(base, [("deposit", "ana", 50), ("withdraw", "ben", 25)])
    assert res == {"ana": 150, "ben": 0}
    assert base == snap, "must not mutate caller balances"

    # Invalid cases must raise ValueError
    bad_cases = [
        [("withdraw", "ben", 26)],       # overdraft by 1
        [("deposit", "ana", 0)],         # zero amount
        [("withdraw", "ana", -5)],       # negative amount
        [("deposit", "zoe", 10)],        # unknown account
        [("transfer", "ana", 10)],       # unknown operation
    ]
    for bad_txs in bad_cases:
        raised = False
        try:
            fn(base, bad_txs)
        except ValueError:
            raised = True
        assert raised, f"expected ValueError for {bad_txs}"
        assert base == snap, "input mutated during failed transaction"
