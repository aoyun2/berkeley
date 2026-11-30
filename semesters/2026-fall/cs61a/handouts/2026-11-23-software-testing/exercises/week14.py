"""CS 61A Week 14 exercises: software testing, test doubles, and mutation testing."""


def binary_search_left(nums, target):
    """Return the leftmost index i in sorted list nums where target can be inserted
    to keep nums sorted (all items before i are < target; all items at/after i are >= target).
    Must not mutate nums.

    >>> binary_search_left([10, 20, 20, 35], 20)
    1
    >>> binary_search_left([10, 20, 20, 35], 25)
    3
    >>> binary_search_left([], 5)
    0
    """
    raise NotImplementedError("TODO: implement binary_search_left")


def test_clamp_range_suite(fn):
    """Unit test suite for clamp_range(values, low, high).
    Specification:
      - If low > high, raise ValueError.
      - Otherwise return a NEW list where each v in values is clamped to [low, high].
      - Must not mutate the input list values.
    Raise AssertionError if fn violates any part of the specification.
    """
    raise NotImplementedError("TODO: implement test_clamp_range_suite")


class SlidingLimiter:
    """Rate limiter allowing at most `limit` requests in any half-open window (now - window, now].
    Requests made at timestamp t expire once now - t >= window.
    Rejected requests must NOT consume quota.
    """

    def __init__(self, limit, window, clock):
        """Initialize with positive int `limit`, positive `window`, and 0-arg callable `clock`."""
        raise NotImplementedError("TODO: implement SlidingLimiter.__init__")

    def allow(self):
        """Record request at current clock() and return True if allowed, else return False."""
        raise NotImplementedError("TODO: implement SlidingLimiter.allow")


def test_merge_intervals_suite(fn):
    """Unit test suite for merge_intervals(intervals).
    Specification:
      - intervals is a list of (start, end) tuples with start <= end.
      - Returns a new sorted list of merged disjoint (start, end) tuples.
      - Touching intervals (a, b) and (b, c) merge into (a, c).
      - Must not mutate the caller's list.
    Raise AssertionError if fn violates any part of the specification.
    """
    raise NotImplementedError("TODO: implement test_merge_intervals_suite")


def evaluate_mutants(test_fn, mutants):
    """Run test_fn(mutant_fn) for each (name, mutant_fn) in mutants.
    Return (caught, uncaught) where both are sorted lists of mutant names:
      - caught: names for which test_fn(mutant_fn) raised an exception.
      - uncaught: names for which test_fn(mutant_fn) returned without raising.
    """
    raise NotImplementedError("TODO: implement evaluate_mutants")


def apply_transactions(balances, txs):
    """Independent transfer: apply (op, account, amount) transactions to a copy of balances.
    - op must be 'deposit' or 'withdraw'; amount must be > 0; account must exist.
    - Withdrawals may reduce a balance to 0, but never below 0.
    - Raise ValueError on any invalid op, unknown account, non-positive amount, or overdraft.
    - Must not mutate the input balances dictionary.
    """
    raise NotImplementedError("TODO: implement apply_transactions")


def test_apply_transactions_suite(fn):
    """Independent transfer: unit test suite for apply_transactions(balances, txs).
    Raise AssertionError if fn violates any part of the apply_transactions specification.
    """
    raise NotImplementedError("TODO: implement test_apply_transactions_suite")
