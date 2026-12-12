"""CS 61A Week 1 exercises: expressions, functions, and composition."""


def ceil_div(a, b):
    """Return the ceiling of a / b: the smallest integer that is at least a / b.

    a and b are integers and b is not 0; either may be negative. Use only the
    operators // and - (no /, no if, no round, no math module). Remember that
    // rounds down, toward negative infinity, even for negative numbers.

    >>> ceil_div(7, 2)
    4
    >>> ceil_div(-7, 2)
    -3
    """
    raise NotImplementedError


def round_to_multiple(x, m):
    """Return the multiple of m nearest to the integer x. When x is exactly
    halfway between two multiples, return the larger one.

    m is a positive integer and x may be negative. Write the body as one return
    statement using //, * and + (no if, no round).

    >>> round_to_multiple(17, 5)
    15
    >>> round_to_multiple(-6, 4)
    -4
    """
    raise NotImplementedError


def circle_distance(a, b, n):
    """Return the number of steps between positions a and b on a circle of
    n positions, going whichever way around is shorter.

    The positions are 0, 1, ..., n - 1, and one step moves to a neighbor
    (n - 1 and 0 are neighbors). a and b are in that range. Write the body as
    one return statement.

    >>> circle_distance(1, 9, 10)
    2
    >>> circle_distance(2, 5, 10)
    3
    """
    raise NotImplementedError


def second_largest(a, b, c, d):
    """Return the second largest of the four numbers a, b, c and d.

    If the largest value appears twice, it is also the second largest:
    second_largest(5, 9, 9, 1) is 9. Write the body as one return statement
    that uses only min and max (no sorting, no if, no arithmetic).

    >>> second_largest(3, 8, 1, 5)
    5
    """
    raise NotImplementedError


def overlap_length(a, b, c, d):
    """Return the length of the overlap of the intervals [a, b] and [c, d].

    Assume a <= b and c <= d. The overlap of two intervals is the set of
    numbers in both. When the intervals do not meet, or meet in a single
    point, the overlap has length 0. Write the body as one return statement
    that uses min, max and arithmetic, with no if statement and no
    conditional expression.

    >>> overlap_length(1, 5, 3, 9)
    2
    >>> overlap_length(1, 2, 4, 6)
    0
    """
    raise NotImplementedError


def swap_last_two(n):
    """Return n with its last two digits swapped.

    Assume n >= 10. The digits before the last two stay where they are. If
    the swap puts a 0 in front, it disappears as a leading zero would: the
    last two digits of 50 are 5 and 0, and swapping them gives 05, which is 5.
    Write the body as one return statement using //, % and arithmetic.

    >>> swap_last_two(1234)
    1243
    >>> swap_last_two(50)
    5
    """
    raise NotImplementedError


def clock_after(hhmm, minutes):
    """Return the time on a 24-hour clock that is minutes after the time hhmm.

    A time is written as one integer: hours times 100 plus minutes, so 930 is
    9:30, 2359 is 23:59 and 5 is 0:05. The argument minutes may be negative
    (a time earlier in the day) and may be larger than a whole day. The
    answer is written the same way and lies between 0 and 2359. Use //, % and
    arithmetic only, without if statements.

    >>> clock_after(2350, 20)
    10
    >>> clock_after(15, -30)
    2345
    """
    raise NotImplementedError
