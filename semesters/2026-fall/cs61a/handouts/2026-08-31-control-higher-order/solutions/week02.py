"""CS 61A Week 2 reference solutions."""


def longest_run_digit(n):
    """Return the digit of the longest block of equal digits (leftmost on ties).

    >>> longest_run_digit(1122213)
    2
    """
    best_digit, best_len = n % 10, 0
    digit, length = n % 10, 0
    while True:
        if n % 10 == digit:
            length = length + 1
        else:
            digit, length = n % 10, 1
        # Blocks are seen from right to left, so >= lets a tie move left.
        if length >= best_len:
            best_digit, best_len = digit, length
        n = n // 10
        if n == 0:
            return best_digit


def max_split_product(n):
    """Return the best product of a split of the digits of n into two parts.

    >>> max_split_product(1234)
    492
    """
    best, p = 0, 10
    # n // p is the first part and n % p the second, for p = 10, 100, ...
    while p <= n:
        best = max(best, (n // p) * (n % p))
        p = p * 10
    return best


def smallest_with_digit_sum(s):
    """Return the smallest positive integer whose digit sum is s.

    >>> smallest_with_digit_sum(20)
    299
    """
    # Fewest digits first: use as many 9s as possible, and put the leftover
    # (s % 9) in front. That number is (s % 9 + 1) followed by 9s, minus 1.
    result = s % 9
    nines = s // 9
    while nines > 0:
        result = result * 10 + 9
        nines = nines - 1
    return result


def digit_map(n, f):
    """Return n with each digit d replaced by the digits of f(d).

    >>> digit_map(234, lambda d: 5 * d)
    101520
    """
    result, place = 0, 1
    while True:
        value = f(n % 10)
        result = result + value * place
        # Shift the place by the number of digits value takes up.
        width = 10
        while width <= value:
            width = width * 10
        place = place * width
        n = n // 10
        if n == 0:
            return result


def keep_digits(n, pred):
    """Return the number formed by the digits of n that satisfy pred.

    >>> keep_digits(1234567, lambda d: d % 2 == 0)
    246
    """
    result, place = 0, 1
    while n > 0:
        d = n % 10
        if pred(d):
            # A kept digit goes in front of the digits kept so far.
            result = result + d * place
            place = place * 10
        n = n // 10
    return result


def cycle_length(f, x):
    """Return the length of the cycle that x, f(x), f(f(x)), ... ends in.

    >>> cycle_length(lambda n: 2 * n % 7, 1)
    3
    """
    # Two walkers: slow takes one step, fast takes two. Once both are on the
    # cycle, fast gains one position per step, so they meet within s + c steps.
    slow, fast = f(x), f(f(x))
    while slow != fast:
        slow, fast = f(slow), f(f(fast))
    # slow is on the cycle: walk once around it.
    length, walker = 1, f(slow)
    while walker != slow:
        length, walker = length + 1, f(walker)
    return length


def smallest_true(pred, lo, hi):
    """Return the smallest k in [lo, hi] with pred(k) true (pred monotone).

    >>> smallest_true(lambda k: k * k >= 50, 0, 100)
    8
    """
    # The answer always lies in [lo, hi]; each call halves that range.
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
