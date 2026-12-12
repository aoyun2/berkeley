"""CS 61A Week 1 reference solutions."""


def ceil_div(a, b):
    """Return the ceiling of a / b.

    >>> ceil_div(7, 2)
    4
    """
    # ceil(x) = -floor(-x), and -a // b is floor(-a / b).
    return -(-a // b)


def round_to_multiple(x, m):
    """Return the multiple of m nearest to x, ties to the larger.

    >>> round_to_multiple(17, 5)
    15
    """
    # Shifting x up by m // 2 moves every number that should round up past
    # the next multiple, so rounding down afterward gives the answer.
    return (x + m // 2) // m * m


def circle_distance(a, b, n):
    """Return the shorter distance from a to b on a circle of n positions.

    >>> circle_distance(1, 9, 10)
    2
    """
    # (b - a) % n counts steps going one way; (a - b) % n the other way.
    return min((b - a) % n, (a - b) % n)


def second_largest(a, b, c, d):
    """Return the second largest of four numbers.

    >>> second_largest(3, 8, 1, 5)
    5
    """
    # The second largest is the larger of: the loser of the final between the
    # two pair winners, and the better of the two pair losers.
    return max(min(max(a, b), max(c, d)), max(min(a, b), min(c, d)))


def overlap_length(a, b, c, d):
    """Return the length of the overlap of [a, b] and [c, d].

    >>> overlap_length(1, 5, 3, 9)
    2
    """
    # The overlap runs from the later start to the earlier end; a negative
    # length means the intervals are disjoint.
    return max(0, min(b, d) - max(a, c))


def swap_last_two(n):
    """Return n with its last two digits swapped.

    >>> swap_last_two(1234)
    1243
    """
    # n // 100 * 100 keeps everything before the last two digits.
    return n // 100 * 100 + n % 10 * 10 + n // 10 % 10


def clock_after(hhmm, minutes):
    """Return the time minutes after hhmm on a 24-hour clock.

    >>> clock_after(2350, 20)
    10
    """
    # Count minutes since midnight, wrap with % 1440 (Python's % is never
    # negative for a positive divisor), then convert back to hours and minutes.
    total = (hhmm // 100 * 60 + hhmm % 100 + minutes) % 1440
    return total // 60 * 100 + total % 60
