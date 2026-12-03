"""Reference solutions for CS 61A Final Review Python exercises (E1-E6)."""


class Link:
    """A linked list with a first element and the rest."""

    empty = ()

    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({self.first!r})"
        return f"Link({self.first!r}, {self.rest!r})"


class Tree:
    """A tree with a label and a list of branches."""

    def __init__(self, label, branches=()):
        for b in branches:
            assert isinstance(b, Tree)
        self.label = label
        self.branches = list(branches)

    def is_leaf(self):
        return not self.branches

    def __repr__(self):
        if self.branches:
            return f"Tree({self.label!r}, {self.branches!r})"
        return f"Tree({self.label!r})"


# E1: Stateful HOF rate-window factory
def make_rate_limiter(limit, window):
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if not isinstance(window, int) or isinstance(window, bool) or window < 1:
        raise ValueError("window must be a positive integer")
    accepted = []

    def allow(timestamp):
        nonlocal accepted
        cutoff = timestamp - window
        accepted = [t for t in accepted if t > cutoff]
        if len(accepted) < limit:
            accepted.append(timestamp)
            return True
        return False

    return allow


# E2: Memoized tree recursion with path constraint
def count_constrained_ways(n, steps):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")
    step_list = list(steps)
    if not step_list or any(
        not isinstance(s, int) or isinstance(s, bool) or s <= 0 for s in step_list
    ):
        raise ValueError("steps must be non-empty positive integers")
    distinct_steps = tuple(dict.fromkeys(step_list))
    memo = {}

    def helper(rem, last_step):
        if rem == 0:
            return 1
        if rem < 0:
            return 0
        key = (rem, last_step)
        if key not in memo:
            total = 0
            for s in distinct_steps:
                if s != last_step:
                    total += helper(rem - s, s)
            memo[key] = total
        return memo[key]

    return helper(n, None)


# E3: In-place Link dedup/interleave mutation
def interleave_dedup(a, b):
    seen = set()
    head = Link.empty
    tail = Link.empty
    turn = 0  # 0 prefers a, 1 prefers b

    while a is not Link.empty or b is not Link.empty:
        if turn == 0 and a is not Link.empty:
            node = a
            a = a.rest
            if node.first not in seen:
                seen.add(node.first)
                node.rest = Link.empty
                if head is Link.empty:
                    head = tail = node
                else:
                    tail.rest = node
                    tail = node
                if b is not Link.empty:
                    turn = 1
        elif turn == 1 and b is not Link.empty:
            node = b
            b = b.rest
            if node.first not in seen:
                seen.add(node.first)
                node.rest = Link.empty
                if head is Link.empty:
                    head = tail = node
                else:
                    tail.rest = node
                    tail = node
                if a is not Link.empty:
                    turn = 0
        else:
            turn = 1 - turn

    return head


# E4: Tree root-to-leaf path pruning and folding
def prune_paths(t, min_sum):
    was_leaf = t.is_leaf()
    if was_leaf:
        return t.label >= min_sum
    rem = min_sum - t.label
    t.branches = [b for b in t.branches if prune_paths(b, rem)]
    return bool(t.branches)


def root_to_leaf_sums(t):
    if t.is_leaf():
        return [t.label]
    out = []
    for b in t.branches:
        for s in root_to_leaf_sums(b):
            out.append(t.label + s)
    return out


# E5: OOP hierarchy + lazy generator stream merge
class Stream:
    """Buffered lazy iterator supporting peek() and take(k)."""

    _EMPTY = object()

    def __init__(self, iterable):
        self._it = iter(iterable)
        self._buf = Stream._EMPTY

    def _fill(self):
        if self._buf is Stream._EMPTY:
            try:
                self._buf = next(self._it)
            except StopIteration:
                return False
        return True

    def has_next(self):
        return self._fill()

    def peek(self):
        if not self._fill():
            raise StopIteration
        return self._buf

    def __iter__(self):
        return self

    def __next__(self):
        if not self._fill():
            raise StopIteration
        val = self._buf
        self._buf = Stream._EMPTY
        return val

    def take(self, k):
        out = []
        for _ in range(k):
            try:
                out.append(next(self))
            except StopIteration:
                break
        return out


class FilteredStream(Stream):
    """Stream subclass that lazily yields only items satisfying pred."""

    def __init__(self, iterable, pred):
        super().__init__(iterable)
        self.pred = pred

    def _fill(self):
        while self._buf is Stream._EMPTY:
            try:
                candidate = next(self._it)
            except StopIteration:
                return False
            if self.pred(candidate):
                self._buf = candidate
                return True
        return True


def merge_unique_sorted(*iterables):
    streams = [Stream(it) for it in iterables]
    has_last = False
    last_val = None

    while True:
        active = [s for s in streams if s.has_next()]
        if not active:
            return
        smallest = min(s.peek() for s in active)
        for s in active:
            if s.peek() == smallest:
                next(s)
        if not has_last or smallest != last_val:
            has_last = True
            last_val = smallest
            yield smallest


# E6: Exception-safe tracing/profiling decorator + independent transfer
def make_profiler():
    stats = {"calls": 0, "errors": 0, "max_depth": 0, "events": []}
    depth = 0

    def profile(fn):
        def wrapped(*args):
            nonlocal depth
            my_depth = depth
            stats["calls"] += 1
            if my_depth + 1 > stats["max_depth"]:
                stats["max_depth"] = my_depth + 1
            stats["events"].append(("enter", my_depth, fn.__name__, args))
            depth += 1
            try:
                result = fn(*args)
            except Exception as exc:
                stats["errors"] += 1
                stats["events"].append(
                    ("error", my_depth, fn.__name__, type(exc).__name__)
                )
                raise
            else:
                stats["events"].append(("exit", my_depth, fn.__name__, result))
                return result
            finally:
                depth -= 1

        wrapped.__name__ = fn.__name__
        return wrapped

    return profile, stats


def deepest_error_call(events):
    best = None
    for event in events:
        if event[0] == "error":
            _, d, name, exc_name = event
            if best is None or d > best[0]:
                best = (d, name, exc_name)
    return best
