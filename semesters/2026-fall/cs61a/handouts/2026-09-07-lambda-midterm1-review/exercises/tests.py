"""Tests for the CS 61A Week 3 exercises. Usage: python3 tests.py [folder]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
sys.path.insert(0, TARGET_DIR)
import week03  # noqa: E402


def check_compose_all():
    f = week03.compose_all
    add1, double, square = (lambda x: x + 1), (lambda x: 2 * x), (lambda x: x * x)
    assert f(add1, double)(5) == 11, "add1 after double: 2 * 5 + 1"
    assert f(double, add1)(5) == 12, "double after add1: the order matters"
    assert f()(5) == 5, "no functions: the identity"
    assert f(square)(7) == 49, "one function"
    assert f(add1, square, double, add1)(1) == 17, "four functions: add1(square(double(add1(1))))"
    g = f(add1, double)
    assert g(0) == 1 and g(10) == 21, "the composition can be called many times"


def check_safe_pipeline():
    f = week03.safe_pipeline
    half = lambda x: x // 2 if x % 2 == 0 else None
    assert f(half, half)(12) == 3
    assert f(half, half, half)(12) is None, "6 -> 3 -> None"
    assert f()(4) == 4, "no functions: return x"
    assert f(lambda x: x + 1, lambda x: x * 3)(1) == 6, "left to right: (1 + 1) * 3"
    calls = []
    def spy(x):
        calls.append(x)
        return x
    assert f(half, spy)(3) is None
    assert calls == [], "a function after a None must not be called"
    assert f(half, spy, half)(8) == 2 and calls == [4], "later functions run when no None appears"
    assert f(lambda x: 0, lambda x: x + 5)(9) == 5, "0 is not None: keep going"


def check_reverse_curry():
    f = week03.reverse_curry
    sub = lambda a: lambda b: a - b
    assert f(sub, 2)(10)(3) == -7, "g(10)(3) is sub(3)(10)"
    digits = lambda a: lambda b: lambda c: lambda d: 1000 * a + 100 * b + 10 * c + d
    assert f(digits, 4)(4)(3)(2)(1) == 1234, "four arguments, reversed"
    g = f(digits, 4)(9)
    assert g(8)(7)(6) == 6789 and g(1)(2)(3) == 3219, "partial applications must be reusable"
    assert f(abs, 1)(-5) == 5, "n = 1"


def check_nth_difference():
    def slow(f, n, x):
        if n == 0:
            return f(x)
        return slow(f, n - 1, x + 1) - slow(f, n - 1, x)
    calls = [0]
    def counted(f):
        def g(x):
            calls[0] += 1
            return f(x)
        return g
    cube = lambda x: x ** 3
    poly = lambda x: 3 * x ** 5 - x ** 2 + 7
    for fn, n, x in [(cube, 0, 4), (cube, 1, 2), (cube, 3, 10), (cube, 4, -3), (poly, 2, -1),
                     (poly, 5, 100), (lambda x: 2 ** x, 6, 0), (lambda x: x % 7, 9, 3)]:
        want = slow(fn, n, x)
        calls[0] = 0
        got = week03.nth_difference(counted(fn), n)(x)
        assert got == want, f"Delta^{n} at {x}: expected {want}, got {got}"
        assert calls[0] <= n + 1, f"n = {n}: f was called {calls[0]} times, limit {n + 1}"
    calls[0] = 0
    big = week03.nth_difference(counted(lambda x: 2 ** x), 20)(0)
    assert big == 1 and calls[0] <= 21, "Delta^20 of 2 ** x at 0 is 1, within 21 calls"


def check_curry_n():
    f = week03.curry_n
    digits3 = lambda a, b, c: 100 * a + 10 * b + c
    assert f(digits3, 3)(1)(2)(3) == 123, "curry_n(digits3, 3)(1)(2)(3) should be 123"
    g = f(digits3, 3)(9)
    assert g(8)(7) == 987 and g(1)(2) == 912, "a partial application must be reusable"
    assert f(abs, 1)(-4) == 4, "n = 1: the curried function takes its one argument directly"
    five = lambda a, b, c, d, e: (a - b) * (c - d) + e
    assert f(five, 5)(10)(3)(4)(1)(6) == 27, "five arguments, in order"
    h = f(lambda a, b: a - b, 2)
    assert h(10)(3) == 7 and h(3)(10) == -7, "argument order must be preserved"


def check_longest_run():
    f = week03.longest_run
    pos = lambda x: x > 0
    assert f(pos)(3)(1)(-2)(5)(6)(7)(0)(None) == 3, "longest run of positives is 5, 6, 7"
    assert f(pos)(None) == 0, "no input gives 0"
    assert f(pos)(-1)(-2)(None) == 0, "no input satisfies pred"
    assert f(pos)(1)(2)(None) == 2, "a run at the end must count"
    assert f(lambda x: x % 2 == 0)(2)(4)(6)(1)(8)(None) == 3, "the first run can be the longest"
    t = f(pos)(1)(2)
    assert t(3)(None) == 3, "continue the saved take with 3"
    assert t(-1)(None) == 2, "a second continuation of the same take must not see the 3"
    assert t(4)(5)(None) == 4, "a third continuation must not see either"


def check_inverse():
    calls = [0]
    def cube(x):
        calls[0] += 1
        return x ** 3
    g = week03.inverse(cube, -100, 100)
    budget = (100 - -100 + 1).bit_length() + 2
    for y, want in [(27, 3), (-8, -2), (0, 0), (10, None), (10 ** 6, 100),
                    (-10 ** 6, -100), (10 ** 7, None), (-10 ** 7, None)]:
        calls[0] = 0
        got = g(y)
        assert got == want, f"cube root of {y}: expected {want}, got {got}"
        assert calls[0] <= budget, f"g({y}) called f {calls[0]} times; the limit is {budget}"
    odd = week03.inverse(lambda x: 2 * x + 1, 0, 10 ** 6)
    assert odd(2 * 777 + 1) == 777 and odd(10) is None, "a second inverse with a larger range"


def main():
    checks = [
        ("compose_all", check_compose_all),
        ("safe_pipeline", check_safe_pipeline),
        ("reverse_curry", check_reverse_curry),
        ("nth_difference", check_nth_difference),
        ("curry_n", check_curry_n),
        ("longest_run", check_longest_run),
        ("inverse", check_inverse),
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
