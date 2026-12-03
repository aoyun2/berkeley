"""Starter file for CS 61A Final Review Python exercises (E1-E6)."""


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


def make_rate_limiter(limit, window):
    """E1: Return allow(timestamp) enforcing at most `limit` accepted calls in (t - window, t]."""
    raise NotImplementedError("TODO: implement make_rate_limiter")


def count_constrained_ways(n, steps):
    """E2: Return number of ordered sequences from `steps` summing to `n` with no repeated adjacent step."""
    raise NotImplementedError("TODO: implement count_constrained_ways")


def interleave_dedup(a, b):
    """E3: Mutate Link chains `a` and `b` in place to interleave them without duplicate `.first` values."""
    raise NotImplementedError("TODO: implement interleave_dedup")


def prune_paths(t, min_sum):
    """E4a: Prune branches of `t` in place whose root-to-leaf sums are all < min_sum; return survival bool."""
    raise NotImplementedError("TODO: implement prune_paths")


def root_to_leaf_sums(t):
    """E4b: Return all root-to-leaf path sums of `t` in pre-order (left-to-right)."""
    raise NotImplementedError("TODO: implement root_to_leaf_sums")


class Stream:
    """E5a: Buffered lazy iterator supporting has_next(), peek(), __iter__(), __next__(), and take(k)."""

    def __init__(self, iterable):
        raise NotImplementedError("TODO: implement Stream")

    def has_next(self):
        raise NotImplementedError("TODO: implement Stream.has_next")

    def peek(self):
        raise NotImplementedError("TODO: implement Stream.peek")

    def __iter__(self):
        return self

    def __next__(self):
        raise NotImplementedError("TODO: implement Stream.__next__")

    def take(self, k):
        raise NotImplementedError("TODO: implement Stream.take")


class FilteredStream(Stream):
    """E5b: Stream subclass lazily yielding only items satisfying pred."""

    def __init__(self, iterable, pred):
        raise NotImplementedError("TODO: implement FilteredStream")


def merge_unique_sorted(*iterables):
    """E5c: Lazy generator merging sorted iterables in strictly increasing order."""
    raise NotImplementedError("TODO: implement merge_unique_sorted")


def make_profiler():
    """E6a: Independent transfer — return (profile, stats) tracking calls, errors, max_depth, events."""
    raise NotImplementedError("TODO: implement make_profiler")


def deepest_error_call(events):
    """E6b: Independent transfer — return (depth, name, exc_name) for the deepest error event, or None."""
    raise NotImplementedError("TODO: implement deepest_error_call")
