"""Reference solutions for CS 61A Week 15 exercises."""


def make_tracer():
    """Return (trace, log) recording enter/exit events with call depth."""
    log = []
    depth = 0

    def trace(fn):
        def wrapped(*args):
            nonlocal depth
            my_depth = depth
            log.append(("enter", my_depth, fn.__name__, args))
            depth += 1
            try:
                result = fn(*args)
            finally:
                depth -= 1
            log.append(("exit", my_depth, fn.__name__, result))
            return result

        wrapped.__name__ = fn.__name__
        return wrapped

    return trace, log


def count_and_memo(fn):
    """Return (wrapped, stats) counting total calls and cache misses."""
    stats = {"calls": 0, "misses": 0}
    cache = {}

    def wrapped(*args):
        stats["calls"] += 1
        if args not in cache:
            stats["misses"] += 1
            cache[args] = fn(*args)
        return cache[args]

    wrapped.__name__ = getattr(fn, "__name__", "wrapped")
    return wrapped, stats


def find_first_fault(log, expected_fn):
    """Return (name, args, result, expected) for the first incorrect exit event."""
    enter_stack = []
    for kind, depth, name, payload in log:
        if kind == "enter":
            enter_stack.append((depth, name, payload))
        elif kind == "exit":
            _, _, args = enter_stack.pop()
            expected = expected_fn(*args)
            if payload != expected:
                return (name, args, payload, expected)
    return None


def k_anonymity_violations(rows, quasi_cols, k):
    """Return sorted [(key_tuple, count), ...] for equivalence classes with count < k."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer")
    if not quasi_cols:
        raise ValueError("quasi_cols must be non-empty")

    counts = {}
    for row in rows:
        key = tuple(row[col] for col in quasi_cols)
        counts[key] = counts.get(key, 0) + 1
    return sorted((key, cnt) for key, cnt in counts.items() if cnt < k)


def fairness_audit(records):
    """Compute per-group n, ppr, fpr, fnr, ppv from (group, actual, predicted) tuples."""
    buckets = {}
    for group, actual, predicted in records:
        if group not in buckets:
            buckets[group] = [0, 0, 0, 0]  # tp, fp, fn, tn
        if actual == 1 and predicted == 1:
            buckets[group][0] += 1
        elif actual == 0 and predicted == 1:
            buckets[group][1] += 1
        elif actual == 1 and predicted == 0:
            buckets[group][2] += 1
        else:
            buckets[group][3] += 1

    out = {}
    for group, (tp, fp, fn, tn) in buckets.items():
        n = tp + fp + fn + tn
        ppr = (tp + fp) / n if n > 0 else None
        fpr = fp / (fp + tn) if (fp + tn) > 0 else None
        fnr = fn / (tp + fn) if (tp + fn) > 0 else None
        ppv = tp / (tp + fp) if (tp + fp) > 0 else None
        out[group] = {"n": n, "ppr": ppr, "fpr": fpr, "fnr": fnr, "ppv": ppv}
    return out


def disparate_impact_ratio(audit):
    """Return min(ppr) / max(ppr) across groups, or None when undefined."""
    if len(audit) < 2:
        return None
    pprs = [metrics["ppr"] for metrics in audit.values()]
    if any(p is None for p in pprs):
        return None
    hi = max(pprs)
    if hi == 0:
        return None
    return min(pprs) / hi


def anonymize_records(rows, k):
    """Try generalization levels 0, 1, 2 to satisfy k-anonymity on (zip, age)."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer")
    if not rows:
        return 0, []

    def transform(row, level):
        z = row["zip"]
        a = row["age"]
        if level == 0:
            new_z, new_a = z, a
        elif level == 1:
            lo = (a // 10) * 10
            new_z, new_a = z[:3] + "**", f"{lo}-{lo + 9}"
        else:
            lo = (a // 20) * 20
            new_z, new_a = z[:2] + "***", f"{lo}-{lo + 19}"
        return {"zip": new_z, "age": new_a, "grade": row["grade"]}

    for level in (0, 1, 2):
        cand = [transform(r, level) for r in rows]
        if not k_anonymity_violations(cand, ("zip", "age"), k):
            return level, cand
    raise ValueError(f"cannot satisfy {k}-anonymity even at level 2")
