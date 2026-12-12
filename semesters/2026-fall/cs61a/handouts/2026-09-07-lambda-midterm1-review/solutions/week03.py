"""CS 61A Week 3 reference solutions."""


def compose_all(*fs):
    """Return f1(f2(...(fk(x)))) as a function of x.

    >>> compose_all(lambda x: x + 1, lambda x: 2 * x)(5)
    11
    """
    if len(fs) == 0:
        return lambda x: x
    rest = compose_all(*fs[1:])
    return lambda x: fs[0](rest(x))


def safe_pipeline(*fs):
    """Apply fs left to right, stopping at the first None.

    >>> safe_pipeline(lambda x: x + 1, lambda x: x * 3)(1)
    6
    """
    def p(x):
        i = 0
        while i < len(fs):
            x = fs[i](x)
            if x is None:
                return None
            i = i + 1
        return x
    return p


def reverse_curry(f, n):
    """Return f with its n curried arguments taken in reverse order.

    >>> reverse_curry(lambda a: lambda b: a - b, 2)(10)(3)
    -7
    """
    # rest(g) applies g to the arguments received so far, which are the last
    # arguments of f in their original order. A new argument x comes before
    # them, so it is applied first.
    def gather(k, rest):
        if k == 0:
            return rest(f)
        return lambda x: gather(k - 1, lambda g: rest(g(x)))
    return gather(n, lambda g: g)


def nth_difference(f, n):
    """Return the n-th forward difference of f.

    >>> nth_difference(lambda x: x ** 3, 3)(10)
    6
    """
    # Delta = S - 1, where S shifts x to x + 1, so Delta^n = sum over k of
    # C(n, k) (-1)^(n - k) S^k: the value at x needs f(x), ..., f(x + n) once each.
    def g(x):
        total, coeff, k = 0, 1, 0    # coeff is C(n, k)
        while k <= n:
            sign = 1 if (n - k) % 2 == 0 else -1
            total = total + sign * coeff * f(x + k)
            coeff = coeff * (n - k) // (k + 1)
            k = k + 1
        return total
    return g


def curry_n(f, n):
    """Return the curried version of the n-argument function f.

    >>> curry_n(lambda a, b, c: 100 * a + 10 * b + c, 3)(1)(2)(3)
    123
    """
    if n == 1:
        return f
    # Fix the first argument, and curry the function of the remaining n - 1.
    return lambda x: curry_n(lambda *rest: f(x, *rest), n - 1)


def longest_run(pred):
    """Return a take function that reports the longest run satisfying pred.

    >>> longest_run(lambda x: x > 0)(3)(1)(-2)(5)(6)(7)(0)(None)
    3
    """
    # The state (current run, best run so far) lives in the parameters of
    # the function that made each take, so every take is independent.
    def take_from(current, best):
        def take(x):
            if x is None:
                return best
            if pred(x):
                return take_from(current + 1, max(best, current + 1))
            return take_from(0, best)
        return take
    return take_from(0, 0)


def inverse(f, lo, hi):
    """Return the inverse of the increasing function f on [lo, hi].

    >>> inverse(lambda x: x ** 3, -100, 100)(-8)
    -2
    """
    def g(y):
        a, b = lo, hi
        # Find the smallest x in [a, b] with f(x) >= y, if there is one.
        while a < b:
            mid = (a + b) // 2
            if f(mid) >= y:
                b = mid
            else:
                a = mid + 1
        return a if f(a) == y else None
    return g
