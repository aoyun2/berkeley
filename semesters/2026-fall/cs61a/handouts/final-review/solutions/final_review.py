"""CS 61A Fall 2026 final review: Python exercises.

Run all the examples:   python3 -m doctest final_review.py
"""
from collections.abc import Iterator
from dataclasses import dataclass, field


@dataclass
class Link:
    empty = ()
    first: object
    rest: object = ()

    def __class_getitem__(cls, item):
        return cls

    def __str__(self):
        items, s = [], self
        while s != ():
            items.append(str(s.first))
            s = s.rest
        return "(" + " ".join(items) + ")"


@dataclass
class Tree:
    label: object
    branches: list = field(default_factory=list)

    def __class_getitem__(cls, item):
        return cls

    def __post_init__(self):
        self.branches = list(self.branches)

    def is_leaf(self):
        return not self.branches

    def __str__(self):
        def lines(t, indent):
            yield "  " * indent + str(t.label)
            for b in t.branches:
                yield from lines(b, indent + 1)
        return "\n".join(lines(self, 0))


def is_leaf(t):
    return t.is_leaf()


type LinkedList[T] = Link | tuple[()]


# Count Divisors
# Implement count_divisors, which takes a positive integer n and returns the
# number of positive integers that divide n with no remainder, including 1 and
# n itself.
# For example, 12 has the six divisors 1, 2, 3, 4, 6 and 12. A prime has
# exactly two.
def count_divisors(n):
    """Return how many positive integers evenly divide n, for n >= 1.

    >>> count_divisors(1)
    1
    >>> count_divisors(12)   # 1, 2, 3, 4, 6, 12
    6
    >>> count_divisors(13)   # 1, 13
    2
    """
    k, total = 1, 0
    while k <= n:
        if n % k == 0:
            total += 1
        k += 1
    return total


# Apply Until
# Implement apply_until, which takes a one-argument function f and a one-
# argument predicate done. It returns a function that, given x, checks
# done(x); while that is false it replaces x with f(x); it returns the first
# value for which done is true.
# For example, with f doubling and done testing x > 100, starting from 3 gives
# 3, 6, 12, ..., 96, 192, so the result is 192.
def apply_until(f, done):
    """Return a function of x that tests done(x) and repeatedly replaces x
    with f(x) while done(x) is false, returning the first value satisfying done.

    >>> double = lambda x: 2 * x
    >>> apply_until(double, lambda x: x > 100)(3)    # 3, 6, 12, 24, 48, 96, 192
    192
    >>> apply_until(double, lambda x: x > 100)(500)
    500
    >>> apply_until(lambda x: x - 7, lambda x: x < 0)(30)
    -5
    """
    def g(x):
        while not done(x):
            x = f(x)
        return x
    return g


# Sum Cond
# Implement sum_cond, which takes a two-argument predicate condition(n, i) and
# returns a one-argument function. That function takes n and returns the sum
# of the integers i from 1 to n for which condition(n, i) is true.
# For example, sum_cond(lambda n, i: n % i == 0) adds up the divisors of its
# argument, so applying it to 12 gives 28.
def sum_cond(condition):
    """Return a function of n that adds up every integer i from 1 to n for
    which condition(n, i) is true.

    >>> sum_divisors = sum_cond(lambda n, i: n % i == 0)
    >>> sum_divisors(12)    # 1 + 2 + 3 + 4 + 6 + 12
    28
    >>> sum_odds = sum_cond(lambda n, i: i % 2 == 1)
    >>> sum_odds(7)         # 1 + 3 + 5 + 7
    16
    """
    def total(n):
        i, s = 1, 0
        while i <= n:
            if condition(n, i):
                s += i
            i += 1
        return s
    return total


# Match Maker
# Implement match_k, which takes a positive integer k and returns a function
# check(x). That function takes a positive integer x and returns whether every
# pair of digits of x that are exactly k positions apart are equal.
# For example, match_k(2)(1010) is True: the digits two apart are 1 and 1, and
# 0 and 0. match_k(2)(2010) is False because 2 and 1 are two apart and differ.
# Strings and indexing may not be used. Floor-dividing by a power of 10
# removes digits from the right: x // 10 ** k drops the last k digits.
# Hint:
# On each pass of the loop, compare the last digit of x with the digit k
# places to its left, then remove the last digit.
def match_k(k):
    """Return a function of x that tests whether every two digits of x
    that are k positions apart are equal.

    >>> match_k(2)(1010)
    True
    >>> match_k(2)(2010)
    False
    >>> match_k(1)(1010)
    False
    >>> match_k(1)(1)
    True
    >>> match_k(1)(2111111111111111)
    False
    >>> match_k(3)(123123)
    True
    >>> match_k(2)(123123)
    False
    """
    def check(x):
        while x // 10 ** k > 0:
            if (x % 10) != (x // 10 ** k) % 10:
                return False
            x //= 10
        return True
    return check


# Sum Odd Digits
# Implement sum_odd_digits, which takes a non-negative integer n and returns
# the sum of its odd digits. The function must be recursive and use no
# assignment statements and no loops.
# For example, the odd digits of 123456 are 1, 3 and 5, so the answer is 9.
# Hint:
# The last digit is n % 10 and the rest of the number is n // 10. Decide
# whether the last digit counts, then let the recursive call handle the rest.
def sum_odd_digits(n):
    """Return the sum of the odd digits of the non-negative integer n.

    >>> sum_odd_digits(0)
    0
    >>> sum_odd_digits(7)
    7
    >>> sum_odd_digits(123456)   # 1 + 3 + 5
    9
    >>> sum_odd_digits(2468)
    0
    """
    if n == 0:
        return 0
    if n % 10 % 2 == 1:
        return n % 10 + sum_odd_digits(n // 10)
    return sum_odd_digits(n // 10)


# Count Bills
# Implement count_bills, which takes a positive integer total and returns the
# number of ways to pay total dollars with 1, 2, 5 and 10 dollar bills. Ways
# that use the same bills in a different order count once: 2 + 1 + 1 and 1 + 2
# + 1 are the same way.
# The function next_smaller_bill returns the next smaller bill value, or None
# after the 1 dollar bill.
# Hint:
# Count with a helper that also knows the largest bill still allowed. Either
# at least one bill of that size is used, or none is.
def next_smaller_bill(bill):
    """Return the next smaller bill value, or None after the $1 bill."""
    if bill == 10:
        return 5
    elif bill == 5:
        return 2
    elif bill == 2:
        return 1
    return None

def count_bills(total):
    """Return the number of ways to pay total dollars with $1, $2, $5 and $10
    bills. Two ways that use the same bills in a different order are the same.

    >>> count_bills(1)    # 1
    1
    >>> count_bills(4)    # 2+2, 2+1+1, 1+1+1+1
    3
    >>> count_bills(10)
    11
    """
    def ways(total, largest):
        if total == 0:
            return 1
        if total < 0 or largest is None:
            return 0
        return ways(total - largest, largest) + ways(total, next_smaller_bill(largest))
    return ways(total, 10)


# Spaced Digit Sum
# Implement max_spaced_sum, which takes a non-negative integer n and returns
# the largest sum of digits of n that can be formed by choosing digits no two
# of which are next to each other in n.
# For example, in 5135 we may choose the first and last digits, 5 + 5 = 10; in
# 19 the two digits are neighbors, so the best is 9.
# Hint:
# Split on the last digit of n: either it is chosen, and then its neighbor
# cannot be, or it is not chosen.
def max_spaced_sum(n):
    """Return the largest sum of digits of the non-negative integer n that can
    be formed by choosing digits no two of which are next to each other in n.

    >>> max_spaced_sum(5135)   # 5 and 5, the first and last digits
    10
    >>> max_spaced_sum(19)     # 1 and 9 are next to each other: 9 alone
    9
    >>> max_spaced_sum(0)
    0
    """
    if n < 10:
        return n
    with_last = n % 10 + max_spaced_sum(n // 100)
    without_last = max_spaced_sum(n // 10)
    return max(with_last, without_last)


# Max Product
# Implement max_product, which takes a list of integers s, each at least 1,
# and returns the largest product that can be formed by multiplying together
# elements of s no two of which are next to each other in s. The product of no
# elements is 1, so an empty list gives 1.
# For example, in [10, 3, 1, 9, 2] the best choice is 10 and 9, giving 90.
# Hint:
# Either the first element is used, and then the second cannot be, or the
# first element is not used. Compute both and return the larger.
def max_product(s: list[int]) -> int:
    """Return the largest product of elements of s, no two of which are
    next to each other in s.

    >>> max_product([10, 3, 1, 9, 2])   # 10 * 9
    90
    >>> max_product([5, 10, 5, 10, 5])  # 5 * 5 * 5
    125
    >>> max_product([5, 10, 5, 10, 5, 10])  # 10 * 10 * 10
    1000
    >>> max_product([])
    1
    """
    if s == []:
        return 1
    return max(s[0] * max_product(s[2:]), max_product(s[1:]))


# Sum Fun
# Implement sums, which takes positive integers n and m and returns a list of
# all lists of positive integers, each at most m, that sum to n and have no
# two equal adjacent elements. Order matters, so [1, 2] and [2, 1] are
# different lists. The lists may appear in any order.
# Hint:
# Pick a valid first term k from 1 to min(n, m). Handle the singleton case n
# == 0 as [[]], and combine k only with recursive suffixes for n - k that do
# not start with k.
def sums(n: int, m: int) -> list[list[int]]:
    """Return every list of positive integers, each at most m, that adds up
    to n and has no two equal neighbors.

    >>> sums(5, 1)
    []
    >>> sums(5, 2)
    [[2, 1, 2]]
    >>> sums(5, 3)
    [[1, 3, 1], [2, 1, 2], [2, 3], [3, 2]]
    >>> sums(5, 5)
    [[1, 3, 1], [1, 4], [2, 1, 2], [2, 3], [3, 2], [4, 1], [5]]
    >>> sums(6, 3)
    [[1, 2, 1, 2], [1, 2, 3], [1, 3, 2], [2, 1, 2, 1], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    if n < 0:
        return []
    if n == 0:
        return [[]]
    result = []
    for k in range(1, m + 1):
        result.extend([[k] + rest for rest in sums(n - k, m) if rest == [] or rest[0] != k])
    return result


# Deep Reverse
# A nested list is a list whose items are numbers or nested lists. Implement
# deep_reverse, which takes a nested list s and returns a new nested list
# whose items are in reverse order, with every list inside it reversed in the
# same way.
# The input must not change, and the result must not share any list with it.
def deep_reverse(s):
    """Return a new nested list with the items of s in reverse order and every
    list inside s reversed in the same way. s itself must not change.

    >>> s = [1, [2, 3], [4, [5, 6]]]
    >>> deep_reverse(s)
    [[[6, 5], 4], [3, 2], 1]
    >>> s
    [1, [2, 3], [4, [5, 6]]]
    >>> deep_reverse([])
    []
    """
    result = []
    for x in s:
        if type(x) == list:
            result = [deep_reverse(x)] + result
        else:
            result = [x] + result
    return result


# Remove All
# Implement remove_all, which takes a linked list s and a value value and
# returns a new linked list of the elements of s that are not equal to value,
# in order. The original s must not change.
def remove_all(s: LinkedList[int], value: int) -> LinkedList[int]:
    """Return a new linked list with the elements of s that are not equal to
    value, in the same order. s itself must not change.

    >>> s = Link(3, Link(1, Link(3, Link(2))))
    >>> print(remove_all(s, 3))
    (1 2)
    >>> print(s)
    (3 1 3 2)
    >>> remove_all(Link(5), 5)
    ()
    """
    if s == ():
        return ()
    rest = remove_all(s.rest, value)
    if s.first == value:
        return rest
    return Link(s.first, rest)


# Link to Number
# Implement link_to_number, which takes a non-empty linked list of digits and
# returns the number whose digits, from left to right, are those elements. str
# and int may not be used.
# For example, the list (2 0 2 6) gives 2026.
def link_to_number(s: LinkedList[int]) -> int:
    """Return the number whose digits, from left to right, are the elements of
    the non-empty linked list s.

    >>> link_to_number(Link(2, Link(0, Link(2, Link(6)))))
    2026
    >>> link_to_number(Link(0, Link(7)))
    7
    """
    total = 0
    while s != ():
        total = 10 * total + s.first
        s = s.rest
    return total


# Every Other
# Implement every_other, which takes a linked list s and returns a new linked
# list of the elements at positions 0, 2, 4, and so on. The original s must
# not change.
def every_other[T](s: LinkedList[T]) -> LinkedList[T]:
    """Return a new linked list of the elements of s at positions 0, 2, 4, ...
    s itself must not change.

    >>> s = Link(1, Link(2, Link(3, Link(4, Link(5)))))
    >>> print(every_other(s))
    (1 3 5)
    >>> print(s)
    (1 2 3 4 5)
    >>> every_other(())
    ()
    """
    if s == ():
        return ()
    if s.rest == ():
        return Link(s.first)
    return Link(s.first, every_other(s.rest.rest))


# Cheapest Path to a Leaf
# Implement min_leaf_path, which takes a tree t whose labels are numbers and
# returns the smallest sum of labels along a path from the root to a leaf. A
# path must end at a leaf.
# For example, in Tree(1, [Tree(5), Tree(2, [Tree(4), Tree(-3)])]) the
# cheapest path is 1, 2, -3, with sum 0.
def min_leaf_path(t):
    """Return the smallest sum of labels along a path from the root of t to a leaf.

    >>> t = Tree(1, [Tree(5), Tree(2, [Tree(4), Tree(-3)])])
    >>> min_leaf_path(t)    # 1 + 2 + -3
    0
    >>> min_leaf_path(Tree(7))
    7
    """
    if t.is_leaf():
        return t.label
    return t.label + min([min_leaf_path(b) for b in t.branches])


# Prune Below
# Implement prune_below, which takes a tree t and a number k. It returns a new
# tree in which every node whose label is less than k is gone, together with
# everything below it. If the root's label is less than k, it returns None.
# The original t must not change.
def prune_below(t, k):
    """Return a new tree with every node of t whose label is less than k
    removed, together with everything below it. If the root's label is less
    than k, return None. t itself must not change.

    >>> t = Tree(5, [Tree(2, [Tree(9)]), Tree(7, [Tree(1), Tree(8)])])
    >>> print(prune_below(t, 5))
    5
      7
        8
    >>> print(prune_below(t, 6))
    None
    >>> print(t)
    5
      2
        9
      7
        1
        8
    """
    if t.label < k:
        return None
    kept = [prune_below(b, k) for b in t.branches]
    return Tree(t.label, [b for b in kept if b is not None])


# Only Paths
# Implement only_paths, which takes a tree t of numbers and a number n. It
# returns a new tree containing only the nodes of t that lie on a path from
# the root to a leaf whose labels sum to n, or None if there is no such path.
# A path that stops before a leaf does not count.
# This was Question 5 of the Fall 2023 Midterm 2.
# Hint:
# Recurse on each branch with the target reduced by the root's label. A branch
# survives if its recursive result is not None; if none survive (and the root
# is not itself a matching leaf), the whole tree is None.
def only_paths(t: Tree[int], n: int) -> Tree[int] | None:
    """Return a new tree that keeps only the nodes of t lying on a path from
    the root to a leaf whose labels add up to n, or None if there is none.

    >>> print(only_paths(Tree(5, [Tree(2), Tree(1, [Tree(2)]), Tree(1, [Tree(1)])]), 7))
    5
      2
      1
        1
    >>> t = Tree(3, [Tree(4), Tree(1, [Tree(3, [Tree(2)]), Tree(2, [Tree(1)]), Tree(5), Tree(3)])])
    >>> print(only_paths(t, 7))
    3
      4
      1
        2
          1
        3
    >>> print(only_paths(t, 9))
    3
      1
        3
          2
        5
    >>> print(only_paths(t, 3))
    None
    """
    if t.is_leaf() and t.label == n:
        return Tree(t.label)
    new_branches = [only_paths(b, n - t.label) for b in t.branches]
    if any(new_branches):
        return Tree(t.label, [b for b in new_branches if b is not None])


# Clamp All
# Implement clamp_all, which takes a nested list of numbers s and two numbers
# lo <= hi. It replaces each number below lo with lo and each number above hi
# with hi. It mutates s and returns None; it creates no new lists (the doctest
# checks that an inner list is the same object afterward).
def clamp_all(s, lo, hi):
    """Replace every number x inside the nested list s with lo if x < lo and
    with hi if x > hi (lo <= hi). Mutate s and the lists inside it, create no
    new lists, and return None.

    >>> s = [5, [-3, 12], [[8]]]
    >>> inner = s[1]
    >>> clamp_all(s, 0, 10)
    >>> s
    [5, [0, 10], [[8]]]
    >>> s[1] is inner
    True
    """
    for i in range(len(s)):
        if type(s[i]) == list:
            clamp_all(s[i], lo, hi)
        elif s[i] < lo:
            s[i] = lo
        elif s[i] > hi:
            s[i] = hi


# Add One
# Implement add_one, which takes a list x of the digits of a non-negative
# number, most significant digit first, mutates it so that it holds the digits
# of that number plus 1, and returns x.
# For example, [1, 2, 9] becomes [1, 3, 0], and [9, 9] becomes [1, 0, 0]: the
# result can have one more digit.
def add_one(x):
    """x is a list of the digits of a non-negative number, most significant
    digit first. Mutate x so it holds the digits of that number plus 1, and
    return x.

    >>> a = [1, 2, 9]
    >>> add_one(a)
    [1, 3, 0]
    >>> a
    [1, 3, 0]
    >>> add_one([9, 9])
    [1, 0, 0]
    """
    i = len(x) - 1
    while i >= 0 and x[i] == 9:
        x[i] = 0
        i -= 1
    if i < 0:
        x.insert(0, 1)
    else:
        x[i] += 1
    return x


# Remove Items
# Implement remove_items, which removes every element equal to x from the list
# s (keeping the order of remaining elements) and returns s. It mutates s and
# creates no new lists.
# Hint:
# Walk an index i with a while loop: popping shifts later elements left, so
# only increment i when s[i] != x.
def remove_items(s, x):
    """Remove every element equal to x from the list s (preserving order) and
    return s. Mutate s; create no new lists.

    >>> s = [1, 2, 2, 3, 2]
    >>> remove_items(s, 2) is s
    True
    >>> s
    [1, 3]
    """
    i = 0
    while i < len(s):
        if s[i] == x:
            s.pop(i)
        else:
            i += 1
    return s


# Smart Fridge
# The SmartFridge class tracks the items in a fridge and warns when one runs
# out. It keeps a dictionary items from each item's name to its quantity.
# - add_item(item, quantity) adds quantity of item and returns a message with
#   the new amount.
# - use_item(item, quantity) uses quantity of an item already in the fridge.
#   If that would leave zero or less, it uses only what is left and returns a
#   reminder to buy more; otherwise it reports what is left.
# The doctest shows the exact messages.
# Hint:
# An f-string such as f'I now have {n} {item}' builds each message.
class SmartFridge:
    """Track item quantities in self.items. add_item(item, quantity) adds
    quantity to item; use_item(item, quantity) subtracts quantity (clamping at
    0 and returning a buy reminder when depleted).

    >>> fridgey = SmartFridge()
    >>> fridgey.add_item('Mayo', 1)
    'I now have 1 Mayo'
    >>> fridgey.add_item('Mayo', 2)
    'I now have 3 Mayo'
    >>> fridgey.use_item('Mayo', 2.5)
    'I have 0.5 Mayo left'
    >>> fridgey.use_item('Mayo', 0.5)
    'Oh no, we need more Mayo!'
    >>> fridgey.add_item('Eggs', 12)
    'I now have 12 Eggs'
    >>> fridgey.use_item('Eggs', 15)
    'Oh no, we need more Eggs!'
    >>> fridgey.add_item('Eggs', 1)
    'I now have 1 Eggs'
    """

    def __init__(self):
        self.items = {}

    def add_item(self, item: str, quantity: float) -> str:
        self.items[item] = self.items.get(item, 0) + quantity
        return f'I now have {self.items[item]} {item}'

    def use_item(self, item: str, quantity: float) -> str:
        self.items[item] = max(0, self.items[item] - quantity)
        if self.items[item] == 0:
            return f'Oh no, we need more {item}!'
        return f'I have {self.items[item]} {item} left'


# Ticket Machine
# Complete the TicketMachine class. A machine sells tickets at one price,
# starts with a balance of 0 dollars, and has sold no tickets.
# - insert(amount) adds amount to the balance and reports the new balance.
# - buy(n) sells n tickets if the balance covers them: it returns the change,
#   resets the balance to 0 and adds n to sold. Otherwise it asks for the
#   missing amount and changes nothing.
# Each method returns a string; the doctest shows them exactly.
class TicketMachine:
    """A machine that sells tickets at one price.

    >>> m = TicketMachine(3)
    >>> m.buy(1)
    'Insert $3 more.'
    >>> m.insert(5)
    'Balance: $5.'
    >>> m.buy(2)
    'Insert $1 more.'
    >>> m.insert(2)
    'Balance: $7.'
    >>> m.buy(2)
    'Sold 2, change $1.'
    >>> m.balance, m.sold
    (0, 2)
    """
    def __init__(self, price):
        self.price = price
        self.balance = 0
        self.sold = 0

    def insert(self, amount):
        self.balance += amount
        return f"Balance: ${self.balance}."

    def buy(self, n):
        cost = n * self.price
        if self.balance < cost:
            return f"Insert ${cost - self.balance} more."
        change = self.balance - cost
        self.balance = 0
        self.sold += n
        return f"Sold {n}, change ${change}."


# Counter
# A Counter has a count of how many times inc has been called on it or on any
# of its offspring. The offspring of a Counter are the Counters created by
# calling its spawn method, or by calling spawn on one of its offspring, and
# so on.
# In the doctest, total spawns odd and even, and odd spawns one and three.
# Every call to inc also counts for every ancestor, so total.count is 6.
# This was part of Question 4 on the Fall 2024 final.
# Hint:
# Each Counter remembers its parent. inc adds 1 to the counter and then to
# each ancestor, following the parents up to the top.
class Counter:
    """Count the calls to inc made on this counter or on any counter spawned
    from it, directly or through other spawned counters.

    >>> total = Counter()
    >>> odd, even = total.spawn(), total.spawn()
    >>> one, three = odd.spawn(), odd.spawn()
    >>> for c in [one, even, three, even, odd, even]:
    ...     c.inc()
    >>> [c.count for c in [one, three, even, odd, total]]
    [1, 1, 3, 3, 6]
    """
    def __init__(self, parent=None):
        self.parent = parent
        self.count = 0

    def inc(self):
        self.count += 1
        if self.parent is not None:
            self.parent.inc()

    def spawn(self):
        return Counter(self)


# First Drop
# Implement first_drop, which takes an iterator t and returns the first value
# that is smaller than the value just before it. Such a value is guaranteed to
# exist.
# Call next on t only as many times as needed: a later next(t) continues right
# after the value returned.
def first_drop(t: Iterator[int]) -> int:
    """Return the first value of the iterator t that is smaller than the value
    just before it (guaranteed to exist). Call next(t) only as many times as needed.

    >>> t = iter([1, 3, 5, 4, 7, 9, 2])
    >>> first_drop(t)
    4
    >>> next(t)    # the search stopped right after 4
    7
    >>> first_drop(t)
    2
    """
    last = next(t)
    while True:
        x = next(t)
        if x < last:
            return x
        last = x


# Dedupe
# Implement the generator function dedupe, which takes an iterator t and
# yields its values in order, skipping each value that equals the value just
# before it in t. The iterator may be infinite, so the generator must yield
# values as it goes rather than collect them first.
def dedupe(t):
    """Yield the values of the iterator t, skipping every value that equals
    the value just before it in t. t may be infinite.

    >>> list(dedupe(iter([1, 1, 2, 2, 2, 1, 3, 3])))
    [1, 2, 1, 3]
    >>> def thirds():
    ...     n = 0
    ...     while True:
    ...         yield n // 3
    ...         n += 1
    >>> d = dedupe(thirds())
    >>> [next(d) for _ in range(4)]
    [0, 1, 2, 3]
    """
    started = False
    for x in t:
        if not started or x != last:
            yield x
        started, last = True, x


# Yield Paths
# Implement the generator function yield_paths, which takes a tree t and a
# value value. It yields each path from the root of t to a node labeled value,
# as a list of the labels along the path. The paths may be yielded in any
# order.
# In the doctest, two nodes of t are labeled 5, so yield_paths(t, 5) yields
# two paths.
# Hint:
# If the root matches, the path is just [t.label]. Every path found in a
# branch becomes a path of t by putting t.label in front.
def yield_paths[T](t: Tree[T], value: T) -> Iterator[list[T]]:
    """Yield, as a list of labels, each path from the root of t to a node
    labeled value.

    >>> t = Tree(1, [Tree(2, [Tree(3), Tree(4, [Tree(6)]), Tree(5)]), Tree(5)])
    >>> next(yield_paths(t, 6))
    [1, 2, 4, 6]
    >>> path_to_5 = yield_paths(t, 5)
    >>> sorted(list(path_to_5))
    [[1, 2, 5], [1, 5]]

    >>> u = Tree(0, [Tree(2, [t])])
    >>> path_to_2 = yield_paths(u, 2)
    >>> sorted(list(path_to_2))
    [[0, 2], [0, 2, 1, 2]]
    """
    if t.label == value:
        yield [t.label]
    for b in t.branches:
        for path in yield_paths(b, value):
            yield [t.label] + path


# Stair Ways
# A staircase of n steps can be climbed one or two steps at a time. Implement
# the generator function stair_ways, which takes n and yields every way to
# climb the staircase, each as a list of 1s and 2s. For n = 3 the ways are [1,
# 1, 1], [2, 1] and [1, 2], in any order. There is one way to climb 0 steps:
# take no steps, [].
# Hint:
# The last move onto step n came from step n - 1 (a 1-step) or step n - 2 (a
# 2-step). Each way to reach that earlier step, followed by the last move, is
# a way to reach step n.
def stair_ways(n: int) -> Iterator[list[int]]:
    """Yield each way to climb n stairs, as a list of steps of size 1 or 2.

    >>> list(stair_ways(0))
    [[]]
    >>> s_w = stair_ways(4)
    >>> sorted([next(s_w) for _ in range(5)])
    [[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]
    >>> list(s_w) # Ensure you're not yielding extra
    []
    """
    if n == 0:
        yield []
    elif n == 1:
        yield [1]
    else:
        for way in stair_ways(n - 1):
            yield way + [1]
        for way in stair_ways(n - 2):
            yield way + [2]
