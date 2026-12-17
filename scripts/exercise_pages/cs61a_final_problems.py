"""Problems on the CS 61A Fall 2026 final-review exercise page.

Problems with "src": None are written for this page. The others follow
Fall 2026 discussion problems (src gives which one, for the audit; the page
does not link to it). Homework and lab problems are not used: the handout
standard (section 5b) forbids publishing solutions to them, so each was
replaced by an original problem on the same technique.

Template syntax: ``{{n}}`` marks blank n. ``parts[n - 1]`` is the reference
text for blank n, written with its full indentation.
"""

BASE = "https://cs61a.org/fa26/"


def src(kind, num, q):
    names = {"hw": ("Homework", "hw/hw%02d/"), "lab": ("Lab", "labs/lab%02d/"),
             "disc": ("Discussion", "discussions/disc%02d/")}
    label, path = names[kind]
    return {"label": f"{label} {num}, Q{q}", "url": BASE + path % num}


# ---------------------------------------------------------------- Python ---

PYTHON = [
    {
        "key": "count_divisors", "title": "Count Divisors", "src": None,
        "prompt": "Write a function <code>count_divisors</code> that takes a positive integer <code>n</code> and returns how many positive integers evenly divide it.",
        "template": '''def count_divisors(n):
    """Return how many positive integers evenly divide n, for n >= 1.

    >>> count_divisors(1)
    1
    >>> count_divisors(12)   # 1, 2, 3, 4, 6, 12
    6
    >>> count_divisors(13)   # 1, 13
    2
    """
{{1}}''',
        "parts": ['''    k, total = 1, 0
    while k <= n:
        if n % k == 0:
            total += 1
        k += 1
    return total'''],
        "extra": '''>>> [count_divisors(n) for n in [2, 16, 36, 97, 100]]
[2, 5, 9, 2, 9]''',
    },
    {
        "key": "apply_until", "title": "Apply Until", "src": None,
        "prompt": "Write a function <code>apply_until</code> that takes a one-argument function <code>f</code> and a predicate <code>done</code> and returns a function of <code>x</code> that applies <code>f</code> repeatedly until the value satisfies <code>done</code>.",
        "template": '''def apply_until(f, done):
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
{{1}}''',
        "parts": ['''    def g(x):
        while not done(x):
            x = f(x)
        return x
    return g'''],
        "extra": '''>>> apply_until(lambda x: x + 1, lambda x: x % 5 == 0)(11)
15
>>> h = apply_until(lambda x: x * 3, lambda x: x > 10)
>>> h(1), h(4), h(20)
(27, 12, 20)''',
    },
    {
        "key": "sum_cond", "title": "Sum Cond", "src": None,
        "prompt": "Write a function <code>sum_cond</code> that takes a two-argument predicate <code>condition</code> and returns a function of <code>n</code> that adds up the integers <code>i</code> from 1 to <code>n</code> for which <code>condition(n, i)</code> is true.",
        "template": '''def sum_cond(condition):
    """Return a function of n that adds up every integer i from 1 to n for
    which condition(n, i) is true.

    >>> sum_divisors = sum_cond(lambda n, i: n % i == 0)
    >>> sum_divisors(12)    # 1 + 2 + 3 + 4 + 6 + 12
    28
    >>> sum_odds = sum_cond(lambda n, i: i % 2 == 1)
    >>> sum_odds(7)         # 1 + 3 + 5 + 7
    16
    """
{{1}}''',
        "parts": ['''    def total(n):
        i, s = 1, 0
        while i <= n:
            if condition(n, i):
                s += i
            i += 1
        return s
    return total'''],
        "extra": '''>>> sum_cond(lambda n, i: False)(9)
0
>>> sum_cond(lambda n, i: i * i <= n)(30)   # 1 + 2 + 3 + 4 + 5
15''',
    },
    {
        "key": "match_k", "title": "Match Maker", "src": src("disc", 2, 5),
        "prompt": "Write a function <code>match_k</code> that takes a positive integer <code>k</code> and returns a function of <code>x</code> that returns whether every two digits of <code>x</code> that are <code>k</code> positions apart are equal, without using strings or indexing.",
        "template": '''def match_k(k):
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
{{1}}
            x //= 10
        return True
    return check''',
        "parts": ['''            if (x % 10) != (x // 10 ** k) % 10:
                return False'''],
        "extra": '''>>> match_k(1)(7777)
True
>>> match_k(4)(12341234), match_k(4)(12341235)
(True, False)''',
    },
    {
        "key": "sum_odd_digits", "title": "Sum Odd Digits", "src": None,
        "prompt": "Write a recursive function <code>sum_odd_digits</code> that takes a non-negative integer <code>n</code> and returns the sum of its odd digits, with no assignment statements and no loops.",
        "template": '''def sum_odd_digits(n):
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
{{1}}''',
        "parts": ['''    if n == 0:
        return 0
    if n % 10 % 2 == 1:
        return n % 10 + sum_odd_digits(n // 10)
    return sum_odd_digits(n // 10)'''],
        "extra": '''>>> sum_odd_digits(97531), sum_odd_digits(10101), sum_odd_digits(20)
(25, 3, 0)''',
    },
    {
        "key": "count_bills", "title": "Count Bills", "src": None,
        "prompt": "Write a function <code>count_bills</code> that takes a positive integer <code>total</code> and returns the number of ways to pay <code>total</code> dollars with 1, 2, 5 and 10 dollar bills.",
        "template": '''def next_smaller_bill(bill):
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
{{1}}''',
        "parts": ['''    def ways(total, largest):
        if total == 0:
            return 1
        if total < 0 or largest is None:
            return 0
        return ways(total - largest, largest) + ways(total, next_smaller_bill(largest))
    return ways(total, 10)'''],
        "extra": '''>>> [count_bills(n) for n in [2, 5, 7, 20]]
[2, 4, 6, 40]''',
    },
    {
        "key": "max_spaced_sum", "title": "Spaced Digit Sum", "src": None,
        "prompt": "Write a function <code>max_spaced_sum</code> that takes a non-negative integer <code>n</code> and returns the largest sum of digits of <code>n</code> in which no two chosen digits are next to each other.",
        "template": '''def max_spaced_sum(n):
    """Return the largest sum of digits of the non-negative integer n that can
    be formed by choosing digits no two of which are next to each other in n.

    >>> max_spaced_sum(5135)   # 5 and 5, the first and last digits
    10
    >>> max_spaced_sum(19)     # 1 and 9 are next to each other: 9 alone
    9
    >>> max_spaced_sum(0)
    0
    """
{{1}}''',
        "parts": ['''    if n < 10:
        return n
    with_last = n % 10 + max_spaced_sum(n // 100)
    without_last = max_spaced_sum(n // 10)
    return max(with_last, without_last)'''],
        "extra": '''>>> max_spaced_sum(91919), max_spaced_sum(1000), max_spaced_sum(2718281)
(27, 1, 23)''',
    },
    {
        "key": "max_product", "title": "Max Product", "src": src("disc", 4, 2),
        "prompt": "Write a function <code>max_product</code> that takes a list <code>s</code> of integers that are at least 1 and returns the largest product of elements of <code>s</code> in which no two chosen elements are next to each other.",
        "template": '''def max_product(s: list[int]) -> int:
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
{{1}}''',
        "parts": ['''    if s == []:
        return 1
    return max(s[0] * max_product(s[2:]), max_product(s[1:]))'''],
        "extra": '''>>> max_product([7]), max_product([2, 3]), max_product([3, 1, 1, 3])
(7, 3, 9)''',
    },
    {
        "key": "sums", "title": "Sum Fun", "src": src("disc", 4, 3),
        "prompt": "Write a function <code>sums</code> that takes positive integers <code>n</code> and <code>m</code> and returns a list of all lists of positive integers up to <code>m</code> that add up to <code>n</code> with no two adjacent numbers equal.",
        "template": '''def sums(n: int, m: int) -> list[list[int]]:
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
{{1}}
    return result''',
        "parts": ["        result.extend([[k] + rest for rest in sums(n - k, m) if rest == [] or rest[0] != k])"],
        "extra": '''>>> sums(1, 3), sums(2, 1), sums(3, 2)
([[1]], [], [[1, 2], [2, 1]])''',
    },
    {
        "key": "deep_reverse", "title": "Deep Reverse", "src": None,
        "prompt": "Write a function <code>deep_reverse</code> that takes a nested list <code>s</code> and returns a new nested list with every level reversed, without changing <code>s</code>.",
        "template": '''def deep_reverse(s):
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
{{1}}''',
        "parts": ['''    result = []
    for x in s:
        if type(x) == list:
            result = [deep_reverse(x)] + result
        else:
            result = [x] + result
    return result'''],
        "extra": '''>>> deep_reverse([[], [[1]], 2])
[2, [[1]], []]
>>> t = [[1, 2]]
>>> r = deep_reverse(t)
>>> r[0] is t[0], t
(False, [[1, 2]])''',
    },
    {
        "key": "remove_all", "title": "Remove All", "src": None,
        "prompt": "Write a function <code>remove_all</code> that takes a linked list <code>s</code> and a value and returns a new linked list of the elements of <code>s</code> not equal to that value, without changing <code>s</code>.",
        "template": '''def remove_all(s: LinkedList[int], value: int) -> LinkedList[int]:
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
{{1}}''',
        "parts": ['''    if s == ():
        return ()
    rest = remove_all(s.rest, value)
    if s.first == value:
        return rest
    return Link(s.first, rest)'''],
        "extra": '''>>> print(remove_all(Link(1, Link(2)), 9))
(1 2)
>>> print(remove_all(Link(4, Link(4, Link(5))), 4))
(5)''',
    },
    {
        "key": "link_to_number", "title": "Link to Number", "src": None,
        "prompt": "Write a function <code>link_to_number</code> that takes a non-empty linked list of digits and returns the number they spell from left to right, without using <code>str</code> or <code>int</code>.",
        "template": '''def link_to_number(s: LinkedList[int]) -> int:
    """Return the number whose digits, from left to right, are the elements of
    the non-empty linked list s.

    >>> link_to_number(Link(2, Link(0, Link(2, Link(6)))))
    2026
    >>> link_to_number(Link(0, Link(7)))
    7
    """
{{1}}''',
        "parts": ['''    total = 0
    while s != ():
        total = 10 * total + s.first
        s = s.rest
    return total'''],
        "extra": '''>>> link_to_number(Link(9)), link_to_number(Link(1, Link(0, Link(0))))
(9, 100)''',
    },
    {
        "key": "every_other", "title": "Every Other", "src": None,
        "prompt": "Write a function <code>every_other</code> that takes a linked list <code>s</code> and returns a new linked list of the elements at positions 0, 2, 4, ..., without changing <code>s</code>.",
        "template": '''def every_other[T](s: LinkedList[T]) -> LinkedList[T]:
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
{{1}}''',
        "parts": ['''    if s == ():
        return ()
    if s.rest == ():
        return Link(s.first)
    return Link(s.first, every_other(s.rest.rest))'''],
        "extra": '''>>> print(every_other(Link(6, Link(7))))
(6)
>>> print(every_other(Link(1, Link(2, Link(3, Link(4))))))
(1 3)''',
    },
    {
        "key": "min_leaf_path", "title": "Cheapest Path to a Leaf", "src": None,
        "prompt": "Write a function <code>min_leaf_path</code> that takes a tree <code>t</code> of numbers and returns the smallest sum of labels along a path from the root to a leaf.",
        "template": '''def min_leaf_path(t):
    """Return the smallest sum of labels along a path from the root of t to a leaf.

    >>> t = Tree(1, [Tree(5), Tree(2, [Tree(4), Tree(-3)])])
    >>> min_leaf_path(t)    # 1 + 2 + -3
    0
    >>> min_leaf_path(Tree(7))
    7
    """
{{1}}''',
        "parts": ['''    if t.is_leaf():
        return t.label
    return t.label + min([min_leaf_path(b) for b in t.branches])'''],
        "extra": '''>>> min_leaf_path(Tree(-1, [Tree(10, [Tree(-20)]), Tree(0)]))
-11
>>> min_leaf_path(Tree(3, [Tree(-1, [Tree(9)]), Tree(4)]))
7''',
    },
    {
        "key": "prune_below", "title": "Prune Below", "src": None,
        "prompt": "Write a function <code>prune_below</code> that takes a tree <code>t</code> and a number <code>k</code> and returns a new tree without the nodes whose label is less than <code>k</code> (and everything below them), or <code>None</code> if the root itself goes.",
        "template": '''def prune_below(t, k):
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
{{1}}''',
        "parts": ['''    if t.label < k:
        return None
    kept = [prune_below(b, k) for b in t.branches]
    return Tree(t.label, [b for b in kept if b is not None])'''],
        "extra": '''>>> print(prune_below(Tree(1, [Tree(0), Tree(3)]), 1))
1
  3
>>> prune_below(Tree(4), 4).is_leaf()
True''',
    },
    {
        "key": "only_paths", "title": "Only Paths", "src": src("disc", 5, 4),
        "prompt": "Write a function <code>only_paths</code> that takes a tree <code>t</code> of numbers and a number <code>n</code> and returns a tree of only the nodes of <code>t</code> on a root-to-leaf path whose labels add to <code>n</code>, or <code>None</code> if there is no such path.",
        "template": '''def only_paths(t: Tree[int], n: int) -> Tree[int] | None:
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
{{1}}''',
        "parts": ['''    if t.is_leaf() and t.label == n:
        return Tree(t.label)
    new_branches = [only_paths(b, n - t.label) for b in t.branches]
    if any(new_branches):
        return Tree(t.label, [b for b in new_branches if b is not None])'''],
        "extra": '''>>> print(only_paths(Tree(4), 4))
4
>>> leaf = Tree(4)
>>> only_paths(leaf, 4) is not leaf
True
>>> print(only_paths(Tree(4), 5))
None''',
    },
    {
        "key": "clamp_all", "title": "Clamp All", "src": None,
        "prompt": "Write a function <code>clamp_all</code> that moves every number inside a nested list <code>s</code> into the range from <code>lo</code> to <code>hi</code>, by mutation, creating no new lists and returning <code>None</code>.",
        "template": '''def clamp_all(s, lo, hi):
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
{{1}}''',
        "parts": ['''    for i in range(len(s)):
        if type(s[i]) == list:
            clamp_all(s[i], lo, hi)
        elif s[i] < lo:
            s[i] = lo
        elif s[i] > hi:
            s[i] = hi'''],
        "extra": '''>>> t = [[[-1]], 20]
>>> clamp_all(t, 1, 3) is None, t
(True, [[[1]], 3])''',
    },
    {
        "key": "add_one", "title": "Add One", "src": None,
        "prompt": "Write a function <code>add_one</code> that takes a list of the digits of a number and mutates it to hold the digits of that number plus 1, returning the same list.",
        "template": '''def add_one(x):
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
{{1}}''',
        "parts": ['''    i = len(x) - 1
    while i >= 0 and x[i] == 9:
        x[i] = 0
        i -= 1
    if i < 0:
        x.insert(0, 1)
    else:
        x[i] += 1
    return x'''],
        "extra": '''>>> b = [0]
>>> add_one(b) is b, b
(True, [1])
>>> add_one([4, 9, 9, 9])
[5, 0, 0, 0]''',
    },
    {
        "key": "remove_items", "title": "Remove Items", "src": None,
        "prompt": "Write a function <code>remove_items</code> that removes every element equal to <code>x</code> from the list <code>s</code> by mutation and returns <code>s</code>.",
        "template": '''def remove_items(s, x):
    """Remove every element equal to x from the list s (preserving order) and
    return s. Mutate s; create no new lists.

    >>> s = [1, 2, 2, 3, 2]
    >>> remove_items(s, 2) is s
    True
    >>> s
    [1, 3]
    """
{{1}}''',
        "parts": ['''    i = 0
    while i < len(s):
        if s[i] == x:
            s.pop(i)
        else:
            i += 1
    return s'''],
        "extra": '''>>> remove_items([5, 5, 5], 5), remove_items([], 1), remove_items([1, 2], 3)
([], [], [1, 2])''',
    },
    {
        "key": "smart_fridge", "title": "Smart Fridge", "src": src("disc", 6, 1),
        "prompt": "Write the methods <code>add_item</code> and <code>use_item</code> of the <code>SmartFridge</code> class so that each changes the stored quantity of an item and returns the message shown in the examples.",
        "template": '''class SmartFridge:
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
{{1}}

    def use_item(self, item: str, quantity: float) -> str:
{{2}}''',
        "parts": ['''        self.items[item] = self.items.get(item, 0) + quantity
        return f'I now have {self.items[item]} {item}\'''',
                  '''        self.items[item] = max(0, self.items[item] - quantity)
        if self.items[item] == 0:
            return f'Oh no, we need more {item}!'
        return f'I have {self.items[item]} {item} left\''''],
        "extra": '''>>> f = SmartFridge()
>>> f.add_item('Milk', 2), f.use_item('Milk', 1), f.use_item('Milk', 1)
('I now have 2 Milk', 'I have 1 Milk left', 'Oh no, we need more Milk!')''',
    },
    {
        "key": "ticket_machine", "title": "Ticket Machine", "src": None,
        "prompt": "Complete the <code>TicketMachine</code> class, which sells tickets at one price, keeps a balance of inserted money, and counts the tickets sold.",
        "template": '''class TicketMachine:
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
{{1}}

    def insert(self, amount):
{{2}}

    def buy(self, n):
{{3}}''',
        "parts": ['''        self.price = price
        self.balance = 0
        self.sold = 0''', '''        self.balance += amount
        return f"Balance: ${self.balance}."''', '''        cost = n * self.price
        if self.balance < cost:
            return f"Insert ${cost - self.balance} more."
        change = self.balance - cost
        self.balance = 0
        self.sold += n
        return f"Sold {n}, change ${change}."'''],
        "extra": '''>>> t = TicketMachine(4)
>>> t.insert(4), t.buy(1), t.balance, t.sold
('Balance: $4.', 'Sold 1, change $0.', 0, 1)
>>> u = TicketMachine(2)
>>> u.buy(3), u.insert(1), u.buy(3), u.sold
('Insert $6 more.', 'Balance: $1.', 'Insert $5 more.', 0)''',
    },
    {
        "key": "counter", "title": "Counter", "src": src("disc", 6, 4),
        "prompt": "Write the class <code>Counter</code> so that each counter's <code>count</code> is the number of times <code>inc</code> has been called on it or on any counter created from it by <code>spawn</code>, directly or through other spawned counters.",
        "template": '''class Counter:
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
{{1}}

    def inc(self):
        self.count += 1
{{2}}

    def spawn(self):
{{3}}''',
        "parts": ["        self.count = 0",
                  '''        if self.parent is not None:
            self.parent.inc()''',
                  "        return Counter(self)"],
        "extra": '''>>> a = Counter()
>>> b = a.spawn()
>>> b.inc()
>>> a.inc()
>>> a.count, b.count
(2, 1)''',
    },
    {
        "key": "first_drop", "title": "First Drop", "src": None,
        "prompt": "Write a function <code>first_drop</code> that takes an iterator <code>t</code> and returns the first value smaller than the value just before it, calling <code>next</code> on <code>t</code> only as many times as needed.",
        "template": '''def first_drop(t: Iterator[int]) -> int:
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
{{1}}''',
        "parts": ['''    last = next(t)
    while True:
        x = next(t)
        if x < last:
            return x
        last = x'''],
        "extra": '''>>> u = iter([5, 5, 1, 9])
>>> first_drop(u), next(u)
(1, 9)''',
    },
    {
        "key": "dedupe", "title": "Dedupe", "src": None,
        "prompt": "Write a generator function <code>dedupe</code> that takes an iterator <code>t</code>, possibly infinite, and yields its values, skipping each value equal to the one just before it.",
        "template": '''def dedupe(t):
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
{{1}}''',
        "parts": ['''    started = False
    for x in t:
        if not started or x != last:
            yield x
        started, last = True, x'''],
        "extra": '''>>> list(dedupe(iter([]))), list(dedupe(iter([None, None, 0])))
([], [None, 0])''',
    },
    {
        "key": "yield_paths", "title": "Yield Paths", "src": src("disc", 7, 3),
        "prompt": "Write a generator function <code>yield_paths</code> that takes a tree <code>t</code> and a value and yields, as a list of labels, every path from the root of <code>t</code> to a node labeled with that value.",
        "template": '''def yield_paths[T](t: Tree[T], value: T) -> Iterator[list[T]]:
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
{{1}}''',
        "parts": ['''    if t.label == value:
        yield [t.label]
    for b in t.branches:
        for path in yield_paths(b, value):
            yield [t.label] + path'''],
        "extra": '''>>> list(yield_paths(Tree(1), 1)), list(yield_paths(Tree(1), 2))
([[1]], [])''',
    },
    {
        "key": "stair_ways", "title": "Stair Ways", "src": src("disc", 7, 4),
        "prompt": "Write a generator function <code>stair_ways</code> that takes a non-negative integer <code>n</code> and yields every way to climb <code>n</code> stairs taking 1 or 2 steps at a time, each as a list of 1s and 2s.",
        "template": '''def stair_ways(n: int) -> Iterator[list[int]]:
    """Yield each way to climb n stairs, as a list of steps of size 1 or 2.

    >>> list(stair_ways(0))
    [[]]
    >>> s_w = stair_ways(4)
    >>> sorted([next(s_w) for _ in range(5)])
    [[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]
    >>> list(s_w) # Ensure you're not yielding extra
    []
    """
{{1}}''',
        "parts": ['''    if n == 0:
        yield []
    elif n == 1:
        yield [1]
    else:
        for way in stair_ways(n - 1):
            yield way + [1]
        for way in stair_ways(n - 2):
            yield way + [2]'''],
        "extra": '''>>> sorted(stair_ways(3)), len(list(stair_ways(10)))
([[1, 1, 1], [1, 2], [2, 1]], 89)''',
    },
]

# ------------------------------------------------------------------- SQL ---

RIDES = """CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;"""

PIZZAS = """CREATE TABLE pizzas AS
  SELECT 'Artichoke' AS name, 12 AS open, 15 AS close UNION
  SELECT 'La Val''s'        , 11        , 22          UNION
  SELECT 'Sliver'           , 11        , 20          UNION
  SELECT 'Cheeseboard'      , 16        , 23          UNION
  SELECT 'Emilia''s'        , 13        , 18;"""

MEALS = """CREATE TABLE meals AS
  SELECT 'breakfast' AS meal, 11 AS time UNION
  SELECT 'lunch'            , 13         UNION
  SELECT 'dinner'           , 19         UNION
  SELECT 'snack'            , 22;"""

FINALS = """CREATE TABLE finals AS
  SELECT 'RSF' AS hall, '61A' AS course UNION
  SELECT 'Wheeler'    , '61A'           UNION
  SELECT 'Pimentel'   , '61A'           UNION
  SELECT 'Li Ka Shing', '61A'           UNION
  SELECT 'Stanley'    , '61A'           UNION
  SELECT 'RSF'        , '61B'           UNION
  SELECT 'Wheeler'    , '61B'           UNION
  SELECT 'Morgan'     , '61B'           UNION
  SELECT 'Wheeler'    , '61C'           UNION
  SELECT 'Pimentel'   , '61C'           UNION
  SELECT 'Soda 310'   , '61C'           UNION
  SELECT 'Soda 306'   , '10'            UNION
  SELECT 'RSF'        , '70';"""

ROOMS = """CREATE TABLE sizes AS
  SELECT 'RSF' AS room, 900 AS seats UNION
  SELECT 'Wheeler'    , 700          UNION
  SELECT 'Pimentel'   , 500          UNION
  SELECT 'Li Ka Shing', 300          UNION
  SELECT 'Stanley'    , 300          UNION
  SELECT 'Morgan'     , 100          UNION
  SELECT 'Soda 306'   , 80           UNION
  SELECT 'Soda 310'   , 40           UNION
  SELECT 'Soda 320'   , 30;"""

# "order": "any" (rows in any order), "exact" (rows in this order), or
# "groups" (groups in this order, rows within a group in any order).
SQL = [
    {
        "key": 'long_trips', "title": 'Long Trips', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>long_trips</code> with columns <code>rider</code> and <code>minutes</code>: every trip longer than 20 minutes, longest first.',
        "template": 'CREATE TABLE long_trips AS\n{{1}};',
        "parts": ['  SELECT rider, minutes FROM trips WHERE minutes > 20 ORDER BY minutes DESC'],
        "result": 'long_trips', "columns": ['rider', 'minutes'], "order": 'exact',
        "rows": [['cy', 40], ['ben', 30], ['ana', 25], ['dee', 22]],
    },
    {
        "key": 'trip_zones', "title": 'Trip Zones', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>trip_zones</code> with columns <code>rider</code>, <code>start</code> and <code>zone</code>: one row per trip, with the fare zone of the station where it started.',
        "template": 'CREATE TABLE trip_zones AS\n{{1}};',
        "parts": ['  SELECT rider, start, zone FROM trips, stations WHERE start = station'],
        "result": 'trip_zones', "columns": ['rider', 'start', 'zone'], "order": 'any',
        "rows": [['ana', 'oak', 1], ['ana', 'bay', 2], ['ana', 'elm', 1], ['ben', 'oak', 1], ['ben', 'oak', 1], ['cy', 'elm', 1], ['cy', 'bay', 2], ['cy', 'oak', 1], ['dee', 'hill', 3]],
    },
    {
        "key": 'rider_totals', "title": 'Rider Totals', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>rider_totals</code> with columns <code>rider</code>, <code>trips</code> and <code>total</code>: for each rider with at least one trip, the number of trips and the total minutes.',
        "template": 'CREATE TABLE rider_totals AS\n{{1}};',
        "parts": ['  SELECT rider, COUNT(*) AS trips, SUM(minutes) AS total FROM trips GROUP BY rider'],
        "result": 'rider_totals', "columns": ['rider', 'trips', 'total'], "order": 'any',
        "rows": [['ana', 3, 46], ['ben', 2, 38], ['cy', 3, 60], ['dee', 1, 22]],
    },
    {
        "key": 'busy_starts', "title": 'Busy Starts', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>busy_starts</code> with columns <code>start</code> and <code>n</code>: each station where at least two trips started, with the number of trips.',
        "template": 'CREATE TABLE busy_starts AS\n{{1}};',
        "parts": ['  SELECT start, COUNT(*) AS n FROM trips GROUP BY start HAVING COUNT(*) >= 2'],
        "result": 'busy_starts', "columns": ['start', 'n'], "order": 'any',
        "rows": [['bay', 2], ['elm', 2], ['oak', 4]],
    },
    {
        "key": 'plan_minutes', "title": 'Minutes by Plan', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>plan_minutes</code> with columns <code>plan</code> and <code>avg_minutes</code>: the average trip length for each plan, rounded to one decimal place.',
        "template": 'CREATE TABLE plan_minutes AS\n{{1}};',
        "parts": ['  SELECT plan, ROUND(AVG(minutes), 1) AS avg_minutes\n    FROM trips, riders WHERE rider = name GROUP BY plan'],
        "result": 'plan_minutes', "columns": ['plan', 'avg_minutes'], "order": 'any',
        "rows": [['monthly', 17.7], ['single', 20.0]],
    },
    {
        "key": 'shared_start', "title": 'Shared Start', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>shared_start</code> with columns <code>first</code> and <code>second</code>: each pair of different riders who both started a trip at the same station, alphabetical within the pair, with no pair repeated.',
        "template": 'CREATE TABLE shared_start AS\n{{1}};',
        "parts": ['  SELECT DISTINCT a.rider AS first, b.rider AS second\n    FROM trips AS a, trips AS b\n    WHERE a.start = b.start AND a.rider < b.rider'],
        "result": 'shared_start', "columns": ['first', 'second'], "order": 'any',
        "rows": [['ana', 'ben'], ['ana', 'cy'], ['ben', 'cy']],
    },
    {
        "key": 'no_trips', "title": 'No Trips', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>no_trips</code> with one column <code>name</code>: the riders who never took a trip.',
        "template": 'CREATE TABLE no_trips AS\n{{1}};',
        "parts": ['  SELECT name FROM riders WHERE name NOT IN (SELECT rider FROM trips)'],
        "result": 'no_trips', "columns": ['name'], "order": 'any',
        "rows": [['eli']],
    },
    {
        "key": 'zone_trips', "title": 'Trips per Zone', "src": None,
        "tables": RIDES, "data": "rides",
        "prompt": 'Create the table <code>zone_trips</code> with columns <code>zone</code> and <code>trips</code>: the number of trips that started in each zone, in increasing order of zone.',
        "template": 'CREATE TABLE zone_trips AS\n{{1}};',
        "parts": ['  SELECT zone, COUNT(*) AS trips FROM trips, stations\n    WHERE start = station GROUP BY zone ORDER BY zone'],
        "result": 'zone_trips', "columns": ['zone', 'trips'], "order": 'exact',
        "rows": [[1, 6], [2, 2], [3, 1]],
    },
    {
        "key": "late", "title": "Late Night Snack", "src": src("disc", 11, 1),
        "tables": PIZZAS + "\n\n" + MEALS, "data": "pizzas_meals",
        "prompt": "Write a query that creates the table <code>late</code> with one column <code>status</code>, giving a sentence with the name and closing time of each pizza place that closes at or after snack time, without writing any numbers in the query.",
        "template": '''CREATE TABLE late AS
{{1}};''',
        "parts": ['''  SELECT name || ' closes at ' || close AS status
    FROM pizzas, meals WHERE meal = 'snack' AND close >= time'''],
        "result": "late", "columns": ["status"], "order": "any",
        "rows": [["Cheeseboard closes at 23"], ["La Val's closes at 22"]],
    },
    {
        "key": "double", "title": "Double Pizza", "src": src("disc", 11, 2),
        "tables": PIZZAS + "\n\n" + MEALS, "data": "pizzas_meals",
        "prompt": "Write a query that creates the table <code>double</code> with columns <code>first</code>, <code>second</code> and <code>name</code>, giving each pair of meals more than 6 hours apart (<code>first</code> earlier than <code>second</code>) together with each pizza place that is open for both meals.",
        "template": '''CREATE TABLE double AS
{{1}};''',
        "parts": ['''  SELECT a.meal AS first, b.meal AS second, name
    FROM meals AS a, meals AS b, pizzas
    WHERE b.time - a.time > 6 AND open <= a.time AND b.time <= close'''],
        "result": "double", "columns": ["first", "second", "name"], "order": "any",
        "rows": [["breakfast", "dinner", "La Val's"], ["breakfast", "dinner", "Sliver"],
                 ["breakfast", "snack", "La Val's"], ["lunch", "snack", "La Val's"]],
    },
    {
        "key": "sharing", "title": "Room Sharing", "src": src("disc", 11, 3),
        "tables": FINALS, "data": "finals",
        "prompt": "Write a query that creates the table <code>sharing</code> with columns <code>hall</code>, <code>first</code> and <code>second</code>, giving each pair of different courses that hold their finals in the same hall, with the alphabetically earlier course first.",
        "template": '''CREATE TABLE sharing AS
{{1}};''',
        "parts": ['''  SELECT a.hall, a.course AS first, b.course AS second
    FROM finals AS a, finals AS b
    WHERE a.hall = b.hall AND a.course < b.course'''],
        "result": "sharing", "columns": ["hall", "first", "second"], "order": "any",
        "rows": [["RSF", "61A", "61B"], ["RSF", "61A", "70"], ["RSF", "61B", "70"],
                 ["Wheeler", "61A", "61B"], ["Wheeler", "61A", "61C"], ["Wheeler", "61B", "61C"],
                 ["Pimentel", "61A", "61C"]],
    },
    {
        "key": "pairs", "title": "Two Rooms", "src": src("disc", 11, 4),
        "tables": ROOMS, "data": "rooms",
        "prompt": "Write a query that creates the table <code>pairs</code> with one column <code>rooms</code>, giving a sentence for each pair of different rooms with at least 1,000 seats together, with the room names in alphabetical order and the rows in decreasing order of total seats.",
        "template": '''CREATE TABLE pairs AS
{{1}};''',
        "parts": ['''  SELECT a.room || ' and ' || b.room || ' together have ' || (a.seats + b.seats) || ' seats' AS rooms
    FROM sizes AS a, sizes AS b
    WHERE a.room < b.room AND a.seats + b.seats >= 1000
    ORDER BY a.seats + b.seats DESC'''],
        "result": "pairs", "columns": ["rooms"], "order": "groups",
        "rows": [[["RSF and Wheeler together have 1600 seats"]],
                 [["Pimentel and RSF together have 1400 seats"]],
                 [["Li Ka Shing and RSF together have 1200 seats"], ["Pimentel and Wheeler together have 1200 seats"],
                  ["RSF and Stanley together have 1200 seats"]],
                 [["Li Ka Shing and Wheeler together have 1000 seats"], ["Morgan and RSF together have 1000 seats"],
                  ["Stanley and Wheeler together have 1000 seats"]]],
    },
]

# ----------------------------------------------------------------- Gleam ---

SHAPE = '''pub type Shape {
  Square(side: Int)
  Rect(width: Int, height: Int)
  Group(List(Shape))
}'''

GLEAM = [
    {
        "key": "repeat", "title": "Repeat", "src": src("disc", 8, 4),
        "prompt": "Write a function <code>repeat</code> that takes a function <code>f</code> and a non-negative integer <code>n</code> and returns a function of <code>x</code> that calls <code>f</code> on <code>x</code> a total of <code>n</code> times.",
        "template": '''// let square = fn(x) { x * x }
// repeat(square, 2)(5) == 625
// repeat(square, 3)(3) == 6561
// repeat(square, 1)(7) == 49
// repeat(square, 0)(7) == 7
pub fn repeat(f: fn(Int) -> Int, n: Int) -> fn(Int) -> Int {
{{1}}
}''',
        "parts": ['''  case n {
    0 -> fn(x) { x }
    _ -> fn(x) { repeat(f, n - 1)(f(x)) }
  }'''],
        "tests": ['let square = fn(x) { x * x }', 'repeat(square, 2)(5) == 625', 'repeat(square, 3)(3) == 6561',
                  'repeat(square, 1)(7) == 49', 'repeat(square, 0)(7) == 7', 'repeat(fn(x) { x + 3 }, 4)(1) == 13'],
    },
    {
        "key": "largest_digit", "title": "Largest Digit", "src": None,
        "prompt": "Write a function <code>largest_digit</code> that takes a non-negative integer <code>n</code> and returns its largest digit, with the recursion in a helper function defined outside it.",
        "template": '''// largest_digit(3820) == 8
// largest_digit(7) == 7
// largest_digit(0) == 0
pub fn largest_digit(n: Int) -> Int {
{{1}}
}
{{2}}''',
        "parts": ["  largest_from(n / 10, n % 10)",
                  '''
fn largest_from(n: Int, best: Int) -> Int {
  case n {
    0 -> best
    _ ->
      case n % 10 > best {
        True -> largest_from(n / 10, n % 10)
        False -> largest_from(n / 10, best)
      }
  }
}'''],
        "tests": ['largest_digit(3820) == 8', 'largest_digit(7) == 7', 'largest_digit(0) == 0',
                  'largest_digit(19) == 9', 'largest_digit(90001) == 9'],
    },
    {
        "key": "is_sorted", "title": "Is Sorted", "src": None,
        "prompt": "Write a function <code>is_sorted</code> that takes a list of integers and returns whether each element is at most the one after it.",
        "template": '''// is_sorted([1, 2, 2, 5]) == True
// is_sorted([3, 1]) == False
// is_sorted([]) == True
pub fn is_sorted(s: List(Int)) -> Bool {
{{1}}
}''',
        "parts": ['''  case s {
    [a, b, ..rest] -> a <= b && is_sorted([b, ..rest])
    _ -> True
  }'''],
        "tests": ['is_sorted([1, 2, 2, 5]) == True', 'is_sorted([3, 1]) == False', 'is_sorted([]) == True',
                  'is_sorted([4]) == True', 'is_sorted([1, 3, 2, 4]) == False'],
    },
    {
        "key": "longest_run", "title": "Longest Run", "src": None,
        "prompt": "Write a function <code>longest_run</code> that takes a list and returns the length of its longest run of equal adjacent elements (0 for an empty list).",
        "template": '''// longest_run([1, 1, 2, 2, 2, 1]) == 3
// longest_run([5]) == 1
// longest_run([]) == 0
pub fn longest_run(s: List(a)) -> Int {
  case s {
    [] -> 0
    [first, ..rest] -> run(rest, first, 1, 1)
  }
}

fn run(s: List(a), last: a, current: Int, best: Int) -> Int {
{{1}}
}''',
        "parts": ['''  case s {
    [] -> best
    [x, ..rest] if x == last -> {
      let current = current + 1
      case current > best {
        True -> run(rest, x, current, current)
        False -> run(rest, x, current, best)
      }
    }
    [x, ..rest] -> run(rest, x, 1, best)
  }'''],
        "tests": ['longest_run([1, 1, 2, 2, 2, 1]) == 3', 'longest_run([5]) == 1', 'longest_run([]) == 0',
                  'longest_run(["a", "b", "b"]) == 2', 'longest_run([4, 4, 4, 4]) == 4'],
    },
    {
        "key": "remove_first", "title": "Remove First", "src": None,
        "prompt": "Write a function <code>remove_first</code> that takes a list <code>s</code> and a value <code>x</code> and returns <code>s</code> without the first element equal to <code>x</code>; later copies stay.",
        "template": '''// remove_first([3, 4, 3, 4], 3) == [4, 3, 4]
// remove_first([1, 2], 9) == [1, 2]
pub fn remove_first(s: List(Int), x: Int) -> List(Int) {
  case s {
    [] -> []
{{1}}
  }
}''',
        "parts": ['''    [first, ..rest] if first == x -> rest
    [first, ..rest] -> [first, ..remove_first(rest, x)]'''],
        "tests": ['remove_first([3, 4, 3, 4], 3) == [4, 3, 4]', 'remove_first([1, 2], 9) == [1, 2]',
                  'remove_first([], 1) == []', 'remove_first([5, 5], 5) == [5]'],
    },
    {
        "key": "swap_pairs", "title": "Swap Pairs", "src": None,
        "prompt": "Write a function <code>swap_pairs</code> that takes a list and swaps the first and second elements, the third and fourth, and so on; a last element without a partner stays where it is.",
        "template": '''// swap_pairs([1, 2, 3, 4, 5]) == [2, 1, 4, 3, 5]
// swap_pairs([7]) == [7]
pub fn swap_pairs(s: List(a)) -> List(a) {
{{1}}
}''',
        "parts": ['''  case s {
    [a, b, ..rest] -> [b, a, ..swap_pairs(rest)]
    _ -> s
  }'''],
        "tests": ['swap_pairs([1, 2, 3, 4, 5]) == [2, 1, 4, 3, 5]', 'swap_pairs([7]) == [7]', 'swap_pairs([]) == []',
                  'swap_pairs(["x", "y"]) == ["y", "x"]'],
    },
    {
        "key": "no_repeats", "title": "No Repeats", "src": src("disc", 9, 2),
        "prompt": "Write a function <code>no_repeats</code> that takes a list <code>s</code> and returns the distinct elements of <code>s</code> in the order of their first appearance.",
        "template": '''import gleam/list

// no_repeats([5, 4, 5, 4, 2, 2]) == [5, 4, 2]
pub fn no_repeats(s: List(Int)) -> List(Int) {
{{1}}
}''',
        "parts": ['''  case s {
    [] -> []
    [first, ..rest] -> [first, ..no_repeats(list.filter(rest, fn(x) { x != first }))]
  }'''],
        "tests": ['no_repeats([5, 4, 5, 4, 2, 2]) == [5, 4, 2]', 'no_repeats([]) == []', 'no_repeats([1, 1, 1]) == [1]'],
    },
    {
        "key": "find_repeated", "title": "Find Repeated", "src": src("disc", 9, 3),
        "prompt": "Write a function <code>find_repeated</code> that takes a list <code>s</code> and a positive integer <code>n</code> and returns <code>Ok</code> of the first item to appear <code>n</code> times in <code>s</code>, or <code>Error(Nil)</code> if there is none. Then write the helper <code>finder</code>, which keeps the counts so far in a <code>Dict</code>.",
        "template": '''import gleam/dict.{type Dict}

// find_repeated([1, 2, 2, 1], 2) == Ok(2)
// find_repeated([1, 2, 3], 2) == Error(Nil)
pub fn find_repeated(s: List(a), n: Int) -> Result(a, Nil) {
{{1}}
}

pub fn finder(s: List(a), n: Int, counts: Dict(a, Int)) -> Result(a, Nil) {
{{2}}
}''',
        "parts": ["  finder(s, n, dict.new())",
                  '''  case s {
    [] -> Error(Nil)
    [first, ..rest] -> {
      let count = case dict.get(counts, first) {
        Ok(k) -> k + 1
        Error(Nil) -> 1
      }
      case count >= n {
        True -> Ok(first)
        False -> finder(rest, n, dict.insert(counts, first, count))
      }
    }
  }'''],
        "tests": ['find_repeated([1, 2, 2, 1], 2) == Ok(2)', 'find_repeated([1, 2, 3], 2) == Error(Nil)',
                  'find_repeated([7], 1) == Ok(7)', 'find_repeated([3, 1, 3, 1, 1], 3) == Ok(1)'],
    },
    {
        "key": "total_area", "title": "Total Area", "src": None,
        "prompt": "Write a function <code>total_area</code> that takes a <code>Shape</code> and returns its area, where a <code>Group</code>'s area is the sum of the areas of its shapes.",
        "template": "import gleam/list\n\n" + SHAPE + '''

// total_area(Square(3)) == 9
// total_area(Group([Rect(2, 5), Group([Square(1), Square(2)])])) == 15
pub fn total_area(shape: Shape) -> Int {
{{1}}
}''',
        "parts": ['''  case shape {
    Square(side) -> side * side
    Rect(width, height) -> width * height
    Group(shapes) -> list.fold(shapes, 0, fn(acc, s) { acc + total_area(s) })
  }'''],
        "tests": ['total_area(Square(3)) == 9', 'total_area(Group([Rect(2, 5), Group([Square(1), Square(2)])])) == 15',
                  'total_area(Group([])) == 0', 'total_area(Rect(4, 0)) == 0'],
    },
    {
        "key": "scale_shape", "title": "Scale a Shape", "src": None,
        "prompt": "Write a function <code>scale</code> that takes a <code>Shape</code> and a positive integer <code>k</code> and returns the same shape with every length multiplied by <code>k</code>.",
        "template": "import gleam/list\n\n" + SHAPE + '''

// scale(Square(3), 2) == Square(6)
// scale(Group([Rect(1, 2), Square(5)]), 3) == Group([Rect(3, 6), Square(15)])
pub fn scale(shape: Shape, k: Int) -> Shape {
{{1}}
}''',
        "parts": ['''  case shape {
    Square(side) -> Square(side * k)
    Rect(width, height) -> Rect(width * k, height * k)
    Group(shapes) -> Group(list.map(shapes, fn(s) { scale(s, k) }))
  }'''],
        "tests": ['scale(Square(3), 2) == Square(6)',
                  'scale(Group([Rect(1, 2), Square(5)]), 3) == Group([Rect(3, 6), Square(15)])',
                  'scale(Group([Group([Square(1)])]), 4) == Group([Group([Square(4)])])'],
    },
    {
        "key": "remove_lets", "title": "Remove Lets", "src": src("disc", 10, 4),
        "prompt": "Write a function <code>remove_lets</code> that takes an expression <code>e</code> and returns an expression with the same value that contains no <code>Let</code>, by turning each <code>Let(name, value, body)</code> into a call of a one-parameter <code>Lambda</code>.",
        "template": '''import gleam/list

pub type Expr {
  Var(String)
  LiteralInt(Int)
  Call(fn_expr: Expr, operands: List(Expr))
  Lambda(params: List(String), body: Expr)
  Let(name: String, value: Expr, body: Expr)
}

// remove_lets(Let("y", LiteralInt(3), Call(Var("*"), [Var("y"), Var("y")])))
//   == Call(Lambda(["y"], Call(Var("*"), [Var("y"), Var("y")])), [LiteralInt(3)])
pub fn remove_lets(e: Expr) -> Expr {
{{1}}
}''',
        "parts": ['''  case e {
    Var(_) | LiteralInt(_) -> e
    Call(f, operands) -> Call(remove_lets(f), list.map(operands, remove_lets))
    Lambda(params, body) -> Lambda(params, remove_lets(body))
    Let(name, value, body) -> Call(Lambda([name], remove_lets(body)), [remove_lets(value)])
  }'''],
        "tests": ['remove_lets(Let("y", LiteralInt(3), Call(Var("*"), [Var("y"), Var("y")]))) == Call(Lambda(["y"], Call(Var("*"), [Var("y"), Var("y")])), [LiteralInt(3)])',
                  'remove_lets(Var("x")) == Var("x")',
                  'remove_lets(Lambda(["a"], Let("b", Var("a"), Var("b")))) == Lambda(["a"], Call(Lambda(["b"], Var("b")), [Var("a")]))'],
    },
    {
        "key": "group", "title": "Group", "src": src("disc", 12, 2),
        "prompt": "Write a function <code>take</code> that takes a list <code>s</code> and a non-negative integer <code>n</code> and returns a pair of the first <code>n</code> items of <code>s</code> (or all of <code>s</code>, if it is shorter) and the remaining items. Then write <code>group</code>, which splits <code>s</code> into consecutive lists of <code>n</code> items, the last of which may be shorter.",
        "template": '''// take([1, 2, 3, 4, 5], 2) == #([1, 2], [3, 4, 5])
pub fn take(s: List(a), n: Int) -> #(List(a), List(a)) {
{{1}}
}

// group([1, 2, 3, 4, 5, 6, 7, 8], 3) == [[1, 2, 3], [4, 5, 6], [7, 8]]
// group([1, 2], 3) == [[1, 2]]
// group([], 3) == []
pub fn group(s: List(a), n: Int) -> List(List(a)) {
{{2}}
}''',
        "parts": ['''  case s, n {
    [], _ | _, 0 -> #([], s)
    [first, ..rest], _ -> {
      let #(front, back) = take(rest, n - 1)
      #([first, ..front], back)
    }
  }''',
                  '''  case s {
    [] -> []
    _ -> {
      let #(front, back) = take(s, n)
      [front, ..group(back, n)]
    }
  }'''],
        "tests": ['take([1, 2, 3, 4, 5], 2) == #([1, 2], [3, 4, 5])', 'take([1], 3) == #([1], [])',
                  'group([1, 2, 3, 4, 5, 6, 7, 8], 3) == [[1, 2, 3], [4, 5, 6], [7, 8]]',
                  'group([1, 2], 3) == [[1, 2]]', 'group([], 3) == []'],
    },
]

# ---------------------------------------------------- Questions to answer ---
# Each part asks one thing. "answer" is what Python displays; checked by
# running the code when the page is built.

PRACTICE = [
    {
        "key": "short_circuit", "title": "And, Or, Not", "src": None,
        "intro": "What does Python display for each expression? Write <code>Error</code> if evaluating it raises an error.",
        "setup": "",
        "parts": ["0 and 5", "3 and 5", "0 or ''", "'' or 'hi'", "not []", "False or 1 / 0", "0 and 1 / 0",
                  "[] or [0]", "print('a') and 4", "(2 > 1) or print('b')"],
    },
    {
        "key": "short_circuit_f", "title": "And, Or with Function Calls", "src": None,
        "intro": "With the function <code>g</code> below defined, what does Python display for each expression?",
        "setup": '''def g(x):
    print(x)
    return x > 1''',
        "parts": ["g(0) and g(2)", "g(2) or g(3)", "g(0) or g(2)"],
    },
    {
        "key": "lambda_wwpd", "title": "Lambda Expressions", "src": None,
        "intro": "After the lines below run, what does Python display for each expression?",
        "setup": '''add = lambda x: lambda y: x + y
add3 = add(3)
twice = lambda f: lambda x: f(f(x))
k = 10
get_k = lambda: k
k = 20''',
        "parts": ["add3(4)", "add(1)(2)", "twice(add3)(0)", "twice(twice(add(1)))(0)", "get_k()"],
    },
    {
        "key": "lists_ranges", "title": "Lists, Slices and Ranges", "src": None,
        "intro": "After the line below runs, what does Python display for each expression?",
        "setup": "t = [1, [2, 3], 4, [5]]",
        "parts": ["t[1]", "t[1][0]", "t[-1]", "len(t)", "3 in t", "3 in t[1]", "t[1:3]", "t[::2]",
                  "t[1] + t[3]", "list(range(2, 9, 3))", "range(5)[2:][0]"],
    },
    {
        "key": "comprehensions", "title": "List Comprehensions", "src": None,
        "intro": "What does Python display for each expression?",
        "setup": "",
        "parts": ["[x * x for x in range(5) if x % 2 == 1]", "[len(w) for w in ['ab', '', 'cde']]",
                  "[[x, y] for x in [1, 2] for y in [3, 4]]", "[s[0] for s in [[9], [8, 7]]]"],
    },
]
