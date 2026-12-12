"""CS 61A Week 4 exercises: recursion and tree recursion."""


def decode_count(n):
    """Return the number of ways to cut the digits of n into groups of one or
    two neighboring digits so that every group is a number from 1 to 26.

    n is a positive integer. A group cannot start with 0 (so 0 alone and 05
    are not allowed). 226 can be cut as 2|2|6, 22|6 and 2|26, so
    decode_count(226) is 3. Use recursion and no loops.

    >>> decode_count(226)
    3
    >>> decode_count(100)
    0
    """
    raise NotImplementedError


def alternating_stairs(n):
    """Return the number of ways to climb exactly n steps taking steps of size
    1, 2 or 3, never taking two steps of the same size in a row.

    The order of the steps matters: for n = 3 the ways are 3, 1 + 2 and 2 + 1
    (1 + 1 + 1 repeats a size). For n = 0 there is one way: take no steps. Use
    recursion and no loops; a helper with an extra parameter is allowed.

    >>> alternating_stairs(3)
    3
    >>> alternating_stairs(6)
    8
    """
    raise NotImplementedError


def fewest_squares(n):
    """Return the fewest perfect squares (1, 4, 9, 16, ...) that add up to n.

    n is a positive integer, and a square may be used more than once:
    12 = 4 + 4 + 4 takes three squares, and no two squares add up to 12.
    Use recursion; a helper with a parameter for the largest square still
    allowed is a good idea, and the tests go up to n = 79.

    >>> fewest_squares(12)
    3
    >>> fewest_squares(13)
    2
    """
    raise NotImplementedError


def min_moves(start, target, limit):
    """Return the fewest moves that turn start into target, where one move
    replaces x by 2 * x or by x - 1, using at most limit moves. Return None
    if target cannot be reached within limit moves.

    start and target are integers and limit >= 0. 3 becomes 10 in three moves
    (3 -> 6 -> 5 -> 10). Use recursion; the tests use limits up to 12.

    >>> min_moves(3, 10, 10)
    3
    >>> min_moves(10, 1, 8) is None
    True
    """
    raise NotImplementedError


def distinct_sums(n):
    """Return the number of ways to write n as a sum of distinct positive
    integers, where the order of the parts does not matter.

    5 can be written as 5, 4 + 1 and 3 + 2, so distinct_sums(5) is 3 (1 + 1 + 3
    repeats a part, and 2 + 3 is the same sum as 3 + 2). For n = 0 the empty
    sum is the one way. Use recursion and no loops; a helper function with an
    extra parameter is allowed.

    >>> distinct_sums(5)
    3
    >>> distinct_sums(6)
    4
    """
    raise NotImplementedError


def longest_increasing_digits(n):
    """Return the length of the longest strictly increasing sequence of digits
    that can be read from n from left to right, possibly skipping digits.

    In 1324 the digits 1, 2, 4 (skipping 3) increase, and so do 1, 3, 4; no
    four digits do, so the answer is 3. n is a nonnegative integer; 0 has the
    one digit 0. Use recursion and no loops; a helper function with an extra
    parameter is allowed.

    >>> longest_increasing_digits(1324)
    3
    >>> longest_increasing_digits(54321)
    1
    """
    raise NotImplementedError


def interleaves(a, b, c):
    """Return whether the digits of c are the digits of a and the digits of b
    merged together, each keeping its own order.

    a, b and c are positive integers with no 0 digits. 1324 interleaves 12
    and 34 (1, 3, 2, 4 takes 1, 2 from 12 and 3, 4 from 34 in order), but
    1243 does not: 3 must come before 4. Every digit of a and of b must be
    used. Use recursion and no loops.

    >>> interleaves(12, 34, 1324)
    True
    >>> interleaves(12, 34, 1243)
    False
    """
    raise NotImplementedError
