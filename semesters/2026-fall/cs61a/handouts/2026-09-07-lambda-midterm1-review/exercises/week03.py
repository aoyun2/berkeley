"""CS 61A Week 3 exercises: lambda expressions, currying, returned functions."""


def compose_all(*fs):
    """Return the composition of the functions in fs: compose_all(f, g, h)
    returns a function that maps x to f(g(h(x))).

    With no functions, the result is the identity function. In a def line, a
    parameter written *fs collects any number of arguments into a tuple fs;
    len(fs) is how many there are, fs[0] is the first and fs[1:] is a tuple
    of the rest. f(*rest) calls f with the elements of rest as separate
    arguments.

    >>> add1 = lambda x: x + 1
    >>> double = lambda x: 2 * x
    >>> compose_all(add1, double)(5)
    11
    >>> compose_all()(5)
    5
    """
    raise NotImplementedError


def safe_pipeline(*fs):
    """Return a function that applies the functions in fs from left to right,
    stopping early at None.

    The returned function p takes x, computes fs[0](x), passes that to fs[1],
    and so on, and returns the last value. If some function returns None, p
    returns None immediately and calls none of the later functions. With no
    functions, p returns x. (The *fs parameter works as in compose_all.)

    >>> half = lambda x: x // 2 if x % 2 == 0 else None
    >>> safe_pipeline(half, half)(12)
    3
    >>> safe_pipeline(half, half, half)(12) is None
    True
    """
    raise NotImplementedError


def reverse_curry(f, n):
    """Return a function that takes the n arguments of the curried function f
    one call at a time, in reverse order.

    f is curried: f(a1)(a2)...(an) is its value. reverse_curry(f, n) returns
    g with g(an)(an-1)...(a1) equal to f(a1)(a2)...(an). Assume n >= 1. Do
    not use *args, lists or tuples; partial applications of g must be
    reusable.

    >>> sub = lambda a: lambda b: a - b
    >>> reverse_curry(sub, 2)(10)(3)
    -7
    """
    raise NotImplementedError


def nth_difference(f, n):
    """Return the function x -> (Delta^n f)(x), where Delta f is the function
    x -> f(x + 1) - f(x) and Delta^n applies Delta n times.

    f takes integers to integers and n >= 0 (Delta^0 f is f). Applying Delta
    n times makes 2 ** n calls of f per value; each call of the returned
    function may call f at most n + 1 times. Do not import any module.

    >>> cube = lambda x: x ** 3
    >>> nth_difference(cube, 1)(2)
    19
    >>> nth_difference(cube, 3)(10)
    6
    """
    raise NotImplementedError


def curry_n(f, n):
    """Return a curried version of the n-argument function f.

    The curried version takes the arguments one call at a time:
    curry_n(f, 3)(a)(b)(c) has the same value as f(a, b, c). Assume n >= 1.
    Partial applications must be reusable: after g = curry_n(f, 3)(a), both
    g(b)(c) and g(d)(e) must work.

    Inside a def or lambda, a parameter written *args collects any number of
    arguments into a tuple, and the call f(*args) passes the tuple's elements
    as separate arguments. Use them here.

    >>> curry_n(lambda a, b, c: 100 * a + 10 * b + c, 3)(1)(2)(3)
    123
    """
    raise NotImplementedError


def longest_run(pred):
    """Return a function take that reads numbers one call at a time.

    take(x) returns another take function that has also seen x. Calling
    take(None) ends the input and returns the length of the longest run of
    consecutive inputs for which pred is true (0 if there is none).

    Restriction: no lists and no nonlocal statements. Each take function must
    be independent: continuing from a saved take must not change what another
    continuation of it returns.

    >>> longest_run(lambda x: x > 0)(3)(1)(-2)(5)(6)(7)(0)(None)
    3
    >>> longest_run(lambda x: x > 0)(None)
    0
    """
    raise NotImplementedError


def inverse(f, lo, hi):
    """Return a function g such that g(y) is the integer x in [lo, hi] with
    f(x) == y, or None if there is no such integer.

    f is strictly increasing on the integers lo, lo + 1, ..., hi. Each call
    of g may call f at most m + 2 times, where m is the number of binary
    digits of hi - lo + 1.

    >>> cube_root = inverse(lambda x: x ** 3, -100, 100)
    >>> cube_root(27)
    3
    >>> cube_root(10) is None
    True
    """
    raise NotImplementedError
