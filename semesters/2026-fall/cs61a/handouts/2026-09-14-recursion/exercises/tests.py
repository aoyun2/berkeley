"""Tests for the CS 61A Week 4 exercises. Usage: python3 tests.py [folder]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, TARGET_DIR)
import week04  # noqa: E402


def check_decode_count():
    f = week04.decode_count
    for n, want in [(226, 3), (10, 1), (100, 0), (1234, 3), (27, 1), (101, 1), (111111, 13),
                    (2626, 4), (1020, 1), (12121212, 34), (30, 0), (7, 1)]:
        got = f(n)
        assert got == want, f"decode_count({n}) should be {want}, got {got!r}"


def check_alternating_stairs():
    f = week04.alternating_stairs
    expected = [1, 1, 1, 3, 3, 4, 8, 9, 12, 21, 27, 37, 58, 78, 109, 164]
    for n, want in enumerate(expected):
        got = f(n)
        assert got == want, f"alternating_stairs({n}) should be {want}, got {got!r}"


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


def check_fewest_squares():
    f = week04.fewest_squares
    for n, want in [(1, 1), (2, 2), (3, 3), (4, 1), (7, 4), (12, 3), (13, 2), (23, 4),
                    (48, 3), (50, 2), (63, 4), (79, 4)]:
        got = _within(5, f, n)
        assert got == want, f"fewest_squares({n}) should be {want}, got {got!r}"


def check_min_moves():
    f = week04.min_moves
    for args, want in [((3, 10, 10), 3), ((2, 3, 5), 2), ((5, 8, 10), 2), ((1, 1, 0), 0),
                       ((4, 1, 3), 3), ((4, 1, 2), None), ((3, 25, 10), 8), ((7, 100, 12), 6),
                       ((5, 4, 0), None), ((1, 1024, 10), 10), ((1, 1024, 9), None), ((10, 1, 8), None)]:
        got = f(*args)
        assert got == want, f"min_moves{args} should be {want}, got {got!r}"


def check_distinct_sums():
    f = week04.distinct_sums
    expected = {0: 1, 1: 1, 2: 1, 3: 2, 5: 3, 6: 4, 7: 5, 8: 6, 10: 10, 15: 27, 20: 64}
    for n, want in expected.items():
        got = f(n)
        assert got == want, f"distinct_sums({n}) should be {want}, got {got}"


def check_longest_increasing_digits():
    f = week04.longest_increasing_digits
    expected = {1324: 3, 54321: 1, 0: 1, 7: 1, 1213141: 4, 9081726354: 5,
                123456789: 9, 111: 1, 2024: 3, 31415926535: 4}
    for n, want in expected.items():
        got = f(n)
        assert got == want, f"longest_increasing_digits({n}) should be {want}, got {got}"


def check_interleaves():
    f = week04.interleaves
    cases = [((12, 34, 1324), True), ((12, 34, 1243), False), ((12, 21, 1221), True),
             ((12, 21, 2112), True), ((1, 1, 11), True), ((123, 4, 1243), True),
             ((12, 34, 123), False), ((12, 34, 13245), False), ((112, 121, 112121), True),
             ((112, 121, 121211), False), ((112, 121, 111221), True), ((19, 91, 1919), True),
             ((19, 91, 9119), True), ((19, 91, 1199), False)]
    for args, want in cases:
        got = f(*args)
        assert got is want, f"interleaves{args} should be {want}, got {got!r}"


def main():
    checks = [
        ("decode_count", check_decode_count),
        ("alternating_stairs", check_alternating_stairs),
        ("fewest_squares", check_fewest_squares),
        ("min_moves", check_min_moves),
        ("distinct_sums", check_distinct_sums),
        ("longest_increasing_digits", check_longest_increasing_digits),
        ("interleaves", check_interleaves),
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
