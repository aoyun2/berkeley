"""Tests for the CS 61A Week 2 exercises. Usage: python3 tests.py [folder]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, TARGET_DIR)
import week02  # noqa: E402


def check_longest_run_digit():
    f = week02.longest_run_digit
    for n, want in [(1122213, 2), (1122, 1), (5, 5), (0, 0), (1000, 0), (9988, 9),
                    (12333211, 3), (7774441, 7), (1213, 1), (900, 0)]:
        got = f(n)
        assert got == want, f"longest_run_digit({n}) should be {want}, got {got!r}"


def check_max_split_product():
    f = week02.max_split_product
    for n, want in [(1234, 492), (1203, 360), (10, 0), (99, 81), (90009, 81000),
                    (123456, 74070), (1000, 0), (55, 25)]:
        got = f(n)
        assert got == want, f"max_split_product({n}) should be {want}, got {got!r}"


def _within(seconds, fn, *args):
    # Stop fn(*args) after the given number of seconds. A trace function
    # checks the clock on every line, so this also works in the browser.
    import sys
    import time
    deadline = time.time() + seconds
    def tracer(frame, event, arg):
        if time.time() > deadline:
            raise TimeoutError
        return tracer
    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        return fn(*args)
    except TimeoutError:
        raise AssertionError(f"still running after {seconds} seconds; find a faster method") from None
    finally:
        sys.settrace(old)


def check_smallest_with_digit_sum():
    f = week02.smallest_with_digit_sum
    for s, want in [(1, 1), (9, 9), (10, 19), (18, 99), (19, 199), (20, 299), (27, 999),
                    (28, 1999), (100, 199999999999)]:
        got = _within(2, f, s)
        assert got == want, f"smallest_with_digit_sum({s}) should be {want}, got {got!r}"


def check_digit_map():
    f = week02.digit_map
    cases = [(123, lambda d: d * d, 149), (234, lambda d: 5 * d, 101520),
             (105, lambda d: d + 10, 111015), (0, lambda d: 7, 7), (99, lambda d: 0, 0),
             (908, lambda d: d * 100, 9000800), (19, lambda d: 0 if d == 9 else d, 10),
             (5, lambda d: d, 5)]
    for n, fn, want in cases:
        got = f(n, fn)
        assert got == want, f"digit_map({n}, ...) should be {want}, got {got!r}"


def check_keep_digits():
    f = week02.keep_digits
    even = lambda d: d % 2 == 0
    assert f(1234567, even) == 246, "keep_digits(1234567, even) should be 246"
    assert f(1020, lambda d: d != 2) == 100, "kept zeros in the middle and at the end must stay"
    assert f(102, lambda d: d != 1) == 2, "a kept leading 0 disappears: 02 is 2"
    assert f(13579, even) == 0, "no digit kept gives 0"
    assert f(0, lambda d: True) == 0, "n = 0 gives 0"
    assert f(8, even) == 8, "a single kept digit"
    assert f(907050, lambda d: d > 4) == 975, "digits keep their order (not reversed)"


def _cycle_facts(f, x):
    seen, i, v = {}, 0, x
    while v not in seen:
        seen[v] = i
        i, v = i + 1, f(v)
    return seen[v], i - seen[v]   # (s, c)


def _counted(f):
    calls = [0]
    def g(v):
        calls[0] += 1
        return f(v)
    return g, calls


def check_cycle_length():
    cases = [
        (lambda n: 2 * n % 7, 1),
        (lambda n: n // 2 + 5, 100),
        (lambda n: 0, 0),
        (lambda n: (n * n + 7) % 541, 5),
        (lambda n: (n * n + 1) % 1009, 3),
        (lambda n: (n * n + 1) % 100003, 2),
        (lambda n: (n + 1) % 50, 0),
    ]
    for fn, x in cases:
        s, c = _cycle_facts(fn, x)
        g, calls = _counted(fn)
        got = week02.cycle_length(g, x)
        assert got == c, f"start {x}: expected cycle length {c}, got {got}"
        budget = 4 * (s + c) + 2
        assert calls[0] <= budget, (f"start {x}: f was called {calls[0]} times; "
                                    f"the limit is {budget} (s = {s}, c = {c})")


def check_smallest_true():
    cases = [
        (lambda k: k * k >= 50, 0, 100, 8),
        (lambda k: k >= 3, 3, 3, 3),
        (lambda k: True, -5, 5, -5),
        (lambda k: k >= 5, -5, 5, 5),
        (lambda k: k ** 3 >= 10 ** 15, 0, 10 ** 6, 10 ** 5),
        (lambda k: 7 * k >= 1000000, -10 ** 6, 10 ** 6, 142858),
    ]
    for pred, lo, hi, want in cases:
        calls = [0]
        def counted(k, pred=pred):
            calls[0] += 1
            return pred(k)
        got = week02.smallest_true(counted, lo, hi)
        assert got == want, f"range [{lo}, {hi}]: expected {want}, got {got}"
        budget = (hi - lo + 1).bit_length() + 1
        assert calls[0] <= budget, f"range [{lo}, {hi}]: {calls[0]} calls to pred, limit {budget}"


def main():
    checks = [
        ("longest_run_digit", check_longest_run_digit),
        ("max_split_product", check_max_split_product),
        ("smallest_with_digit_sum", check_smallest_with_digit_sum),
        ("digit_map", check_digit_map),
        ("keep_digits", check_keep_digits),
        ("cycle_length", check_cycle_length),
        ("smallest_true", check_smallest_true),
    ]
    failed = 0
    for name, fn in checks:
        try:
            fn()
            print(f"{name}: ok")
        except NotImplementedError:
            failed += 1
            print(f"{name}: not implemented yet")
        except AssertionError as e:
            failed += 1
            print(f"{name}: wrong result ({e})")
        except Exception as e:
            failed += 1
            print(f"{name}: error while running ({type(e).__name__}: {e})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
