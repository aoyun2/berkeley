"""CS 61A Week 4 reference solutions."""


def decode_count(n):
    """Return the number of ways to cut n into groups with values 1 to 26.

    >>> decode_count(226)
    3
    """
    # n is the prefix still to be cut. Its first digit is never 0, so 0 means
    # that nothing is left.
    if n == 0:
        return 1
    ways = 0
    if n % 10 != 0:                  # the last digit is a group by itself
        ways = ways + decode_count(n // 10)
    if 10 <= n % 100 <= 26 and n >= 10:   # the last two digits form a group
        ways = ways + decode_count(n // 100)
    return ways


def alternating_stairs(n):
    """Count climbs of n steps with sizes 1, 2, 3 and no size twice in a row.

    >>> alternating_stairs(6)
    8
    """
    def ways(n, last):
        # Climbs of n steps whose first step is not of size last.
        if n == 0:
            return 1
        if n < 0:
            return 0
        total = 0
        if last != 1:
            total = total + ways(n - 1, 1)
        if last != 2:
            total = total + ways(n - 2, 2)
        if last != 3:
            total = total + ways(n - 3, 3)
        return total
    return ways(n, 0)


def fewest_squares(n):
    """Return the fewest perfect squares that add up to n.

    >>> fewest_squares(12)
    3
    """
    def fewest(n, k):
        # Fewest squares adding to n, each at most k * k (None if impossible).
        if n == 0:
            return 0
        if k == 0:
            return None
        if k * k > n:
            return fewest(n, k - 1)
        use = fewest(n - k * k, k)
        skip = fewest(n, k - 1)
        if use is None:
            return skip
        if skip is None or use + 1 < skip:
            return use + 1
        return skip
    return fewest(n, n)


def min_moves(start, target, limit):
    """Return the fewest moves (x -> 2x or x -> x - 1) from start to target.

    >>> min_moves(3, 10, 10)
    3
    """
    if start == target:
        return 0
    if limit == 0:
        return None
    double = min_moves(2 * start, target, limit - 1)
    down = min_moves(start - 1, target, limit - 1)
    if double is None and down is None:
        return None
    if double is None or (down is not None and down < double):
        return down + 1
    return double + 1


def distinct_sums(n):
    """Return the number of ways to write n as a sum of distinct positive integers.

    >>> distinct_sums(6)
    4
    """
    def using_parts_up_to(n, m):
        # Ways to write n with distinct parts, each at most m.
        if n == 0:
            return 1
        if n < 0 or m == 0:
            return 0
        # Either m is a part (and then no part may equal m again) or it is not.
        return using_parts_up_to(n - m, m - 1) + using_parts_up_to(n, m - 1)
    return using_parts_up_to(n, n)


def longest_increasing_digits(n):
    """Return the length of the longest increasing digit subsequence of n.

    >>> longest_increasing_digits(1324)
    3
    """
    def best(n, bound):
        # Longest increasing sequence from the digits of n, all below bound.
        # Here n == 0 means no digits are left.
        if n == 0:
            return 0
        last = n % 10
        skip = best(n // 10, bound)
        if last < bound:
            # last ends the sequence, so the digits before it are below last.
            return max(skip, 1 + best(n // 10, last))
        return skip
    if n == 0:
        return 1
    return best(n, 10)


def interleaves(a, b, c):
    """Return whether c is an interleaving of the digits of a and b.

    >>> interleaves(12, 34, 1324)
    True
    """
    # 0 stands for "no digits left": the inputs have no 0 digits.
    if c == 0:
        return a == 0 and b == 0
    last = c % 10
    # The last digit of c is the last digit of a or the last digit of b.
    from_a = a > 0 and a % 10 == last and interleaves(a // 10, b, c // 10)
    from_b = b > 0 and b % 10 == last and interleaves(a, b // 10, c // 10)
    return from_a or from_b
