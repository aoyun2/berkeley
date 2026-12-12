"""CS 61A Week 15 exercises: software tracing, memoization profiling, k-anonymity, and fairness auditing."""


def make_tracer():
    """Return (trace, log) where `trace` is a decorator and `log` is a list.
    When a decorated function `fn(*args)` runs:
      - Append ("enter", depth, fn.__name__, args) to log (top-level depth is 0).
      - Call fn(*args) at depth + 1 for nested calls.
      - On normal return, append ("exit", depth, fn.__name__, result) to log and return result.
      - If fn(*args) raises an exception, restore depth via try/finally without appending an exit entry.
    """
    raise NotImplementedError("TODO: implement make_tracer")


def count_and_memo(fn):
    """Return (wrapped, stats) where stats = {"calls": 0, "misses": 0}.
    Each call to wrapped(*args) increments stats["calls"] by 1.
    If args is not yet cached, increment stats["misses"] by 1 and cache fn(*args).
    wrapped(*args) returns the cached value of fn(*args).
    """
    raise NotImplementedError("TODO: implement count_and_memo")


def find_first_fault(log, expected_fn):
    """Scan structured trace `log` of ("enter"|"exit", depth, name, payload) events,
    where an enter payload is the args tuple and an exit payload is the result.
    Return (name, args, result, expected) for the first "exit" event (in log order)
    where result != expected_fn(*args), or None if every exit matches expected_fn.
    """
    raise NotImplementedError("TODO: implement find_first_fault")


def k_anonymity_violations(rows, quasi_cols, k):
    """Group the dictionaries in rows by tuple(row[col] for col in quasi_cols) and return
    a sorted list of (key_tuple, count) pairs for the groups whose count is strictly less than k.
    Raise ValueError if k < 1 (or k is a bool) or if quasi_cols is empty.
    Must not mutate rows.
    """
    raise NotImplementedError("TODO: implement k_anonymity_violations")


def fairness_audit(records):
    """Given records of (group, actual, predicted) with actual, predicted in (0, 1),
    return {group: {"n": n, "ppr": ..., "fpr": ..., "fnr": ..., "ppv": ...}}.
    Set any metric whose denominator is 0 to None.
    """
    raise NotImplementedError("TODO: implement fairness_audit")


def disparate_impact_ratio(audit):
    """Given a dictionary {group: {"n": ..., "ppr": ..., ...}} as returned by fairness_audit,
    return min(ppr) / max(ppr) across the groups.
    Return None if fewer than 2 groups exist, any group has ppr None, or max(ppr) == 0.
    """
    raise NotImplementedError("TODO: implement disparate_impact_ratio")


def anonymize_records(rows, k):
    """Return (level, new_rows) for the smallest generalization level in {0, 1, 2}
    that achieves k-anonymity on ("zip", "age") without mutating rows or its dictionaries.
      - Level 0: exact zip and age.
      - Level 1: zip[:3] + "**" and 10-year age band such as "20-29" (start (age // 10) * 10).
      - Level 2: zip[:2] + "***" and 20-year age band such as "20-39" (start (age // 20) * 20).
    Preserve "grade". Raise ValueError if k < 1 (or k is a bool) or level 2 still fails k-anonymity.
    """
    raise NotImplementedError("TODO: implement anonymize_records")
