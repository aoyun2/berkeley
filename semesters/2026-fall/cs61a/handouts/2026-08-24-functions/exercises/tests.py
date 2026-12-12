"""Tests for the CS 61A Week 1 exercises. Usage: python3 tests.py [folder]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, TARGET_DIR)
import week01  # noqa: E402


def check_ceil_div():
    f = week01.ceil_div
    for a, b, want in [(7, 2, 4), (8, 2, 4), (-7, 2, -3), (7, -2, -3), (-7, -2, 4),
                       (0, 5, 0), (1, 100, 1), (-1, 100, 0), (99, 1, 99)]:
        got = f(a, b)
        assert got == want, f"ceil_div({a}, {b}) should be {want}, got {got!r}"
        assert isinstance(got, int), f"ceil_div({a}, {b}) should be an int, not {type(got).__name__}"


def check_round_to_multiple():
    f = week01.round_to_multiple
    for x, m, want in [(17, 5, 15), (18, 5, 20), (20, 5, 20), (6, 4, 8), (-6, 4, -4),
                       (-7, 4, -8), (-2, 4, 0), (0, 7, 0), (3, 7, 0), (4, 7, 7), (-4, 7, -7),
                       (123, 1, 123), (10, 3, 9), (11, 3, 12)]:
        got = f(x, m)
        assert got == want, f"round_to_multiple({x}, {m}) should be {want}, got {got!r}"


def check_circle_distance():
    f = week01.circle_distance
    for a, b, n, want in [(1, 9, 10, 2), (9, 1, 10, 2), (2, 5, 10, 3), (0, 5, 10, 5),
                          (4, 4, 10, 0), (0, 6, 7, 1), (0, 1, 2, 1), (0, 0, 1, 0), (11, 3, 12, 4)]:
        got = f(a, b, n)
        assert got == want, f"circle_distance({a}, {b}, {n}) should be {want}, got {got!r}"


def check_second_largest():
    from itertools import permutations
    f = week01.second_largest
    for values in [(3, 8, 1, 5), (5, 9, 9, 1), (1, 2, 3, 4), (7, 7, 7, 7), (-1, -5, -3, -2), (10, 0, 10, 0)]:
        want = sorted(values)[-2]
        for p in permutations(values):
            got = f(*p)
            assert got == want, f"second_largest{p} should be {want}, got {got!r}"


def check_overlap_length():
    f = week01.overlap_length
    assert f(1, 5, 3, 9) == 2, "overlap_length(1, 5, 3, 9) should be 2"
    assert f(3, 9, 1, 5) == 2, "the order of the two intervals must not matter"
    assert f(0, 10, 2, 3) == 1, "one interval inside the other: the overlap is the inner interval"
    assert f(1, 2, 4, 6) == 0, "disjoint intervals have overlap 0, not a negative number"
    assert f(4, 6, 1, 2) == 0, "disjoint intervals (second one first) have overlap 0"
    assert f(1, 4, 4, 7) == 0, "intervals that touch at one point have overlap 0"
    assert f(-5, -1, -3, 8) == 2, "negative endpoints"


def check_swap_last_two():
    f = week01.swap_last_two
    assert f(1234) == 1243, "swap_last_two(1234) should be 1243"
    assert f(21) == 12, "a two-digit number: both digits move"
    assert f(50) == 5, "50 swaps to 05, which is 5"
    assert f(907) == 970, "907: the tens digit 0 becomes the last digit"
    assert f(100) == 100, "two zeros swap to two zeros"
    assert f(98765) == 98756, "the leading digits must be kept"


def check_clock_after():
    f = week01.clock_after
    assert f(930, 45) == 1015, "9:30 plus 45 minutes is 10:15, written 1015 (not 975)"
    assert f(2350, 20) == 10, "23:50 plus 20 minutes is 0:10, written 10"
    assert f(15, -30) == 2345, "0:15 minus 30 minutes is 23:45 the day before"
    assert f(930, 3 * 1440 + 1) == 931, "whole days do not change the time"
    assert f(0, -1) == 2359, "one minute before midnight"
    assert f(1200, -1440 * 2 - 61) == 1059, "a large negative change"
    assert f(1759, 1) == 1800, "minutes roll over into the next hour"


def main():
    checks = [
        ("ceil_div", check_ceil_div),
        ("round_to_multiple", check_round_to_multiple),
        ("circle_distance", check_circle_distance),
        ("second_largest", check_second_largest),
        ("overlap_length", check_overlap_length),
        ("swap_last_two", check_swap_last_two),
        ("clock_after", check_clock_after),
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
