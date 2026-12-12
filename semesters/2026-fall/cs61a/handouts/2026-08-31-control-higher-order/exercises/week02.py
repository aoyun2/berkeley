"""CS 61A Week 2 exercises: control, while loops, and higher-order functions."""


def longest_run_digit(n):
    """Return the digit that forms the longest block of equal neighboring
    digits in the nonnegative integer n.

    In 1122213 the blocks are 11, 222, 1 and 3, so the answer is 2. If two
    blocks tie for longest, return the digit of the block that comes first
    from the left: longest_run_digit(1122) is 1.

    >>> longest_run_digit(1122213)
    2
    >>> longest_run_digit(1122)
    1
    """
    raise NotImplementedError


def max_split_product(n):
    """Return the largest product a * b, where a is the number formed by the
    first few digits of n and b is the number formed by the remaining digits.

    n >= 10, and both parts must contain at least one digit. The second part
    may start with 0: splitting 1203 as 12 and 03 gives 12 * 3. For 1234 the
    products are 1 * 234, 12 * 34 and 123 * 4, so the answer is 492.

    >>> max_split_product(1234)
    492
    >>> max_split_product(1203)
    360
    """
    raise NotImplementedError


def smallest_with_digit_sum(s):
    """Return the smallest positive integer whose digits add up to s.

    s is a positive integer and can be large (the tests use s = 100), so
    checking 1, 2, 3, ... in turn takes far too long. Work out what the
    answer must look like first.

    >>> smallest_with_digit_sum(10)
    19
    >>> smallest_with_digit_sum(20)
    299
    """
    raise NotImplementedError


def digit_map(n, f):
    """Return the number formed by replacing each digit d of n with the digits
    of f(d), keeping the order.

    n is a nonnegative integer (0 has the one digit 0), and f returns a
    nonnegative integer for each digit; it may have several digits. A value
    f(d) of 0 contributes one digit 0. As usual, zeros in front disappear.

    >>> digit_map(123, lambda d: d * d)
    149
    >>> digit_map(234, lambda d: 5 * d)
    101520
    """
    raise NotImplementedError


def keep_digits(n, pred):
    """Return the number formed by the digits d of n for which pred(d) is true,
    in the order they appear in n.

    n is a nonnegative integer and pred is a function of one digit that
    returns True or False. If no digit is kept, return 0. A kept 0 that ends
    up in front disappears as a leading zero would: keeping the digits of 102
    that are not 1 gives 02, which is 2.

    >>> keep_digits(1234567, lambda d: d % 2 == 0)
    246
    >>> keep_digits(1020, lambda d: d != 2)
    100
    """
    raise NotImplementedError


def cycle_length(f, x):
    """Return the length of the cycle that the sequence x, f(x), f(f(x)), ...
    eventually repeats.

    f maps integers to integers, and the sequence is guaranteed to repeat a
    value at some point. From the first repeated value on, the sequence goes
    around the same cycle forever; return the number of values in that cycle.
    A fixed point (f(v) == v) is a cycle of length 1.

    Restriction: use only a fixed number of names bound to numbers (no lists,
    tuples, sets or dictionaries), and call f at most 4 * (s + c) + 2 times,
    where s is the number of values before the cycle starts and c is the
    cycle length. Recomputing the sequence from x for every new value uses
    far more calls than that.

    >>> cycle_length(lambda n: 2 * n % 7, 1)    # 1, 2, 4, 1, ...
    3
    >>> cycle_length(lambda n: n // 2 + 5, 100) # ..., 11, 10, 10, ...
    1
    """
    raise NotImplementedError


def smallest_true(pred, lo, hi):
    """Return the smallest integer k with lo <= k <= hi for which pred(k) is true.

    pred is monotone on [lo, hi]: once it is true it stays true, and pred(hi)
    is true. Call pred at most m + 1 times, where m is the number of binary
    digits of hi - lo + 1. (Checking lo, lo + 1, ... in turn can take a
    million calls when the range has a million integers.)

    >>> smallest_true(lambda k: k * k >= 50, 0, 100)
    8
    >>> smallest_true(lambda k: k >= 3, 3, 3)
    3
    """
    raise NotImplementedError
