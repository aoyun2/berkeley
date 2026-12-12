"""Problems on the CS 61A Fall 2026 final-review exercise page.

Every problem is an official Fall 2026 homework, lab or discussion problem
(https://cs61a.org/fa26/). Each entry keeps the official name, signature and
examples; the prompt is one sentence describing the same task.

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
        "key": "largest_factor", "title": "Largest Factor", "src": src("hw", 1, 3),
        "prompt": "Write a function <code>largest_factor</code> that takes an integer <code>n</code> greater than 1 and returns the largest integer smaller than <code>n</code> that evenly divides <code>n</code>.",
        "template": '''def largest_factor(n):
    """Return the largest factor of n that is smaller than n.

    >>> largest_factor(15) # factors are 1, 3, 5
    5
    >>> largest_factor(80) # factors are 1, 2, 4, 5, 8, 10, 16, 20, 40
    40
    >>> largest_factor(13) # factors are 1, 13
    1
    """
{{1}}''',
        "parts": ['''    factor = n - 1
    while factor > 0:
        if n % factor == 0:
            return factor
        factor -= 1'''],
        "extra": '''>>> [largest_factor(n) for n in [2, 9, 49, 100, 97]]
[1, 3, 7, 50, 1]''',
    },
    {
        "key": "make_repeater", "title": "Make Repeater", "src": src("hw", 2, 3),
        "prompt": "Write a function <code>make_repeater</code> that takes a one-argument function <code>f</code> and a positive integer <code>n</code> and returns a function that applies <code>f</code> to its argument <code>n</code> times.",
        "template": '''def square(x):
    return x * x

def triple(x):
    return 3 * x

def increment(x):
    return x + 1

def make_repeater(f, n):
    """Return the function that computes the nth application of f.

    >>> add_three = make_repeater(increment, 3)
    >>> add_three(5)
    8
    >>> make_repeater(triple, 5)(1) # 3 * (3 * (3 * (3 * (3 * 1))))
    243
    >>> make_repeater(square, 2)(5) # square(square(5))
    625
    >>> make_repeater(square, 3)(5) # square(square(square(5)))
    390625
    """
{{1}}''',
        "parts": ['''    def repeated(x):
        for _ in range(n):
            x = f(x)
        return x
    return repeated'''],
        "extra": '''>>> make_repeater(increment, 1)(0)
1
>>> add_two = make_repeater(increment, 2)
>>> add_two(1), add_two(10)
(3, 12)''',
    },
    {
        "key": "count_cond", "title": "Count Cond", "src": src("lab", 2, 5),
        "prompt": "Write a function <code>count_cond</code> that takes a two-argument predicate <code>condition</code> and returns a function of <code>n</code> that counts the integers <code>i</code> from 1 to <code>n</code> for which <code>condition(n, i)</code> is true.",
        "template": '''def sum_digits(y):
    """Return the sum of the digits of non-negative integer y."""
    total = 0
    while y > 0:
        total, y = total + y % 10, y // 10
    return total

def is_prime(n):
    """Return whether positive integer n is prime."""
    if n == 1:
        return False
    k = 2
    while k < n:
        if n % k == 0:
            return False
        k += 1
    return True

def count_cond(condition):
    """Returns a function with one parameter N that counts all the numbers from
    1 to N that satisfy the two-argument predicate function Condition, where
    the first argument for Condition is N and the second argument is the
    number from 1 to N.

    >>> count_fives = count_cond(lambda n, i: sum_digits(n * i) == 5)
    >>> count_fives(10)   # 50 (10 * 5)
    1
    >>> count_fives(50)   # 50 (50 * 1), 500 (50 * 10), 1400 (50 * 28), 2300 (50 * 46)
    4

    >>> is_i_prime = lambda n, i: is_prime(i) # need to pass 2-argument function into count_cond
    >>> count_primes = count_cond(is_i_prime)
    >>> count_primes(2)    # 2
    1
    >>> count_primes(3)    # 2, 3
    2
    >>> count_primes(4)    # 2, 3
    2
    >>> count_primes(5)    # 2, 3, 5
    3
    >>> count_primes(20)   # 2, 3, 5, 7, 11, 13, 17, 19
    8
    """
{{1}}''',
        "parts": ['''    def count(n):
        i, total = 1, 0
        while i <= n:
            if condition(n, i):
                total += 1
            i += 1
        return total
    return count'''],
        "extra": '''>>> count_cond(lambda n, i: n % i == 0)(12)   # divisors of 12
6
>>> count_cond(lambda n, i: False)(5)
0''',
    },
    {
        "key": "match_k", "title": "Match Maker", "src": src("disc", 2, 5),
        "prompt": "Write a function <code>match_k</code> that takes a positive integer <code>k</code> and returns a function of <code>x</code> that returns whether every two digits of <code>x</code> that are <code>k</code> positions apart are equal, without using strings or indexing.",
        "template": '''def match_k(k):
    """Returns a function that checks if digits k apart match.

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
        "key": "num_eights", "title": "Num Eights", "src": src("hw", 3, 1),
        "prompt": "Write a function <code>num_eights</code> that takes a positive integer <code>n</code> and returns the number of times the digit 8 appears in <code>n</code>, using recursion and no assignment statements or loops.",
        "template": '''def num_eights(n):
    """Returns the number of times 8 appears as a digit of n.

    >>> num_eights(3)
    0
    >>> num_eights(8)
    1
    >>> num_eights(88888888)
    8
    >>> num_eights(2638)
    1
    >>> num_eights(86380)
    2
    >>> num_eights(12345)
    0
    >>> num_eights(8782089)
    3
    """
{{1}}''',
        "parts": ['''    if n % 10 == 8:
        return 1 + num_eights(n // 10)
    elif n < 10:
        return 0
    else:
        return num_eights(n // 10)'''],
        "extra": '''>>> num_eights(80808), num_eights(18), num_eights(81)
(3, 1, 1)''',
    },
    {
        "key": "count_coins", "title": "Count Coins", "src": src("hw", 3, 4),
        "prompt": "Write a function <code>count_coins</code> that takes a positive integer <code>total</code> and returns the number of ways to make change for <code>total</code> with coins worth 1, 5, 10 and 25 cents, using recursion and <code>next_smaller_coin</code>.",
        "template": '''def next_smaller_coin(coin):
    """Returns the next smaller coin in order."""
    if coin == 25:
        return 10
    elif coin == 10:
        return 5
    elif coin == 5:
        return 1

def count_coins(total):
    """Return the number of ways to make change using coins of value of 1, 5, 10, 25.

    >>> count_coins(15)
    6
    >>> count_coins(10)
    4
    >>> count_coins(20)
    9
    >>> count_coins(45)
    39
    >>> count_coins(100)
    242
    >>> count_coins(200)
    1463
    """
{{1}}''',
        "parts": ['''    def constrained_count(total, largest):
        if total == 0:
            return 1
        if total < 0 or largest is None:
            return 0
        with_largest = constrained_count(total - largest, largest)
        without_largest = constrained_count(total, next_smaller_coin(largest))
        return with_largest + without_largest
    return constrained_count(total, 25)'''],
        "extra": '''>>> [count_coins(n) for n in [1, 4, 5, 25]]
[1, 1, 2, 13]''',
    },
    {
        "key": "max_subseq", "title": "Maximum Subsequence", "src": src("hw", 3, 5),
        "prompt": "Write a function <code>max_subseq</code> that takes a non-negative integer <code>n</code> and a non-negative integer <code>t</code> and returns the largest number whose digits are at most <code>t</code> digits of <code>n</code> taken in their original order, using recursion and no loops.",
        "template": '''def max_subseq(n, t):
    """
    Return the maximum subsequence of length at most t that can be found in the given number n.
    For example, for n = 20125 and t = 3, we have that the subsequences are
        2
        0
        1
        2
        5
        20
        21
        22
        25
        01
        02
        05
        12
        15
        25
        201
        202
        205
        212
        215
        225
        012
        015
        025
        125
    and of these, the maximum number is 225, so our answer is 225.

    >>> max_subseq(20125, 3)
    225
    >>> max_subseq(20125, 5)
    20125
    >>> max_subseq(20125, 6) # note that 20125 == 020125
    20125
    >>> max_subseq(12345, 3)
    345
    >>> max_subseq(12345, 0) # 0 is of length 0
    0
    >>> max_subseq(12345, 1)
    5
    >>> max_subseq(2012, 2)
    22
    """
{{1}}''',
        "parts": ['''    if n == 0 or t == 0:
        return 0
    with_last = max_subseq(n // 10, t - 1) * 10 + n % 10
    without_last = max_subseq(n // 10, t)
    return max(with_last, without_last)'''],
        "extra": '''>>> max_subseq(9, 1), max_subseq(91827, 2), max_subseq(10, 1)
(9, 98, 1)''',
    },
    {
        "key": "max_product", "title": "Max Product", "src": src("disc", 4, 2),
        "prompt": "Write a function <code>max_product</code> that takes a list <code>s</code> of integers that are at least 1 and returns the largest product of elements of <code>s</code> in which no two chosen elements are next to each other.",
        "template": '''def max_product(s: list[int]) -> int:
    """Return the maximum product of non-consecutive elements of s.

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
    """Return lists that sum to n containing positive numbers up to m that
    have no adjacent repeats.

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
        "key": "flatten", "title": "Flatten", "src": src("lab", 3, 7),
        "prompt": "Write a function <code>flatten</code> that takes a nested list <code>s</code> of integers and returns a new flat list of the integers in <code>s</code> in order, without changing <code>s</code>.",
        "template": '''def flatten(s):
    """Returns a flattened version of list s.

    >>> flatten([1, 2, 3])
    [1, 2, 3]
    >>> deep = [1, [[2], 3], 4, [[[[5], 6]], 7]]
    >>> flatten(deep)
    [1, 2, 3, 4, 5, 6, 7]
    >>> flatten(deep[1])
    [2, 3]
    >>> deep                                # input list is unchanged
    [1, [[2], 3], 4, [[[[5], 6]], 7]]
    """
{{1}}''',
        "parts": ['''    result = []
    for x in s:
        if type(x) == list:
            result += flatten(x)
        else:
            result.append(x)
    return result'''],
        "extra": '''>>> flatten([]), flatten([[], [[]]]), flatten([[1], 2])
([], [], [1, 2])''',
    },
    {
        "key": "change", "title": "Change", "src": src("lab", 4, 2),
        "prompt": "Write a function <code>change</code> that takes a linked list <code>s</code> and values <code>old</code> and <code>new</code> and returns a new linked list like <code>s</code> with every <code>old</code> replaced by <code>new</code>, without changing <code>s</code>.",
        "template": '''def change[T](s: LinkedList[T], old: T, new: T) -> LinkedList[T]:
    """Return a linked list like s but with all old replaced by new.

    >>> s = Link(1, Link(2, Link(3)))
    >>> t = change(s, 3, 1)
    >>> print(t)
    (1 2 1)
    >>> u = change(t, 1, 2)
    >>> print(u)
    (2 2 2)
    >>> print(change(u, 5, 1))
    (2 2 2)
    >>> print(s)
    (1 2 3)
    """
{{1}}''',
        "parts": ['''    if s == ():
        return ()
    first = new if s.first == old else s.first
    return Link(first, change(s.rest, old, new))'''],
        "extra": '''>>> change((), 1, 2)
()
>>> s = Link(4)
>>> change(s, 4, 4) is s
False''',
    },
    {
        "key": "store_digits", "title": "Store Digits", "src": src("lab", 4, 5),
        "prompt": "Write a function <code>store_digits</code> that takes a non-negative integer <code>n</code> and returns a linked list of its digits from left to right, without using <code>str</code> or <code>reversed</code>.",
        "template": '''def store_digits(n: int) -> LinkedList[int]:
    """Stores the digits of a positive number n in a linked list.

    >>> s = store_digits(1)
    >>> s
    Link(first=1, rest=())
    >>> print(store_digits(2345))
    (2 3 4 5)
    >>> print(store_digits(876))
    (8 7 6)
    >>> print(store_digits(2450))
    (2 4 5 0)
    >>> print(store_digits(20105))
    (2 0 1 0 5)
    """
{{1}}''',
        "parts": ['''    result = ()
    while n >= 10:
        result = Link(n % 10, result)
        n //= 10
    return Link(n, result)'''],
        "extra": '''>>> print(store_digits(0))
(0)
>>> print(store_digits(10))
(1 0)''',
    },
    {
        "key": "interleave", "title": "Interleave", "src": src("hw", 4, 2),
        "prompt": "Write a function <code>interleave</code> that takes linked lists <code>s</code> and <code>t</code> and returns a new linked list that alternates elements of <code>s</code> and <code>t</code>, starting with <code>s</code>, followed by the rest of the longer list, without changing either input.",
        "template": '''def interleave[T](s: LinkedList[T], t: LinkedList[T]) -> LinkedList[T]:
    """Interleave linked lists s and t to produce a new linked list.

    >>> evens = Link(2, Link(4, Link(6, Link(8))))
    >>> odds = Link(1, Link(3))
    >>> print(interleave(odds, evens))
    (1 2 3 4 6 8)
    >>> print(interleave(evens, odds))
    (2 1 4 3 6 8)
    >>> print(interleave(odds, odds))
    (1 1 3 3)
    >>> print(interleave((), odds))
    (1 3)
    >>> print(Link(evens, Link(odds)))  # Make sure evens and odds haven't changed
    ((2 4 6 8) (1 3))
    """
{{1}}''',
        "parts": ['''    if s == ():
        return t
    return Link(s.first, interleave(t, s.rest))'''],
        "extra": '''>>> interleave((), ())
()
>>> print(interleave(Link(1), ()))
(1)''',
    },
    {
        "key": "max_path_sum", "title": "Maximum Path Sum", "src": src("hw", 4, 5),
        "prompt": "Write a function <code>max_path_sum</code> that takes a tree <code>t</code> of numbers and returns the largest sum of labels on a path that starts at the root and ends at any node.",
        "template": '''def max_path_sum(t: Tree[int]) -> int:
    """Return the maximum sum of labels along a path that starts at the root.

    >>> t = Tree(1, [Tree(5, [Tree(-1), Tree(-3)]), Tree(4)])
    >>> max_path_sum(t) # 1, 5
    6
    >>> t = Tree(5, [Tree(4, [Tree(1), Tree(3)]), Tree(-2, [Tree(10), Tree(-3)])])
    >>> max_path_sum(t) # 5, -2, 10
    13
    >>> t = Tree(-3, [Tree(-1), Tree(-2, [Tree(8)])])
    >>> max_path_sum(t) # -3, -2, 8
    3
    >>> t = Tree(-3, [Tree(-1), Tree(-2)])
    >>> max_path_sum(t) # -3
    -3
    """
{{1}}''',
        "parts": ['''    best_below = max([0] + [max_path_sum(b) for b in t.branches])
    return t.label + best_below'''],
        "extra": '''>>> max_path_sum(Tree(7)), max_path_sum(Tree(-7))
(7, -7)
>>> max_path_sum(Tree(1, [Tree(-5, [Tree(10)]), Tree(2)]))
6''',
    },
    {
        "key": "prune_leaves", "title": "Pruning Leaves", "src": src("lab", 5, 3),
        "prompt": "Write a function <code>prune_leaves</code> that takes a tree <code>t</code> and a tuple <code>vals</code> and returns a tree like <code>t</code> with every leaf whose label is in <code>vals</code> removed, or <code>None</code> if nothing is left.",
        "template": '''def prune_leaves[T](t: Tree[T], vals: tuple[T, ...]) -> Tree[T] | None:
    """Return a modified copy of t with all leaves that have a label
    that appears in vals removed.  Return None if the entire tree is
    pruned away.

    >>> t = Tree(2)
    >>> print(prune_leaves(t, (1, 2)))
    None
    >>> numbers = Tree(1, [Tree(2), Tree(3, [Tree(4), Tree(5)]), Tree(6, [Tree(7)])])
    >>> print(numbers)
    1
      2
      3
        4
        5
      6
        7
    >>> print(prune_leaves(numbers, (3, 4, 6, 7)))
    1
      2
      3
        5
      6
    """
{{1}}''',
        "parts": ['''    if t.is_leaf():
        if t.label in vals:
            return None
        return Tree(t.label)
    kept = [prune_leaves(b, vals) for b in t.branches]
    return Tree(t.label, [b for b in kept if b is not None])'''],
        "extra": '''>>> print(prune_leaves(Tree(1, [Tree(2)]), ()))
1
  2
>>> numbers = Tree(1, [Tree(2)])
>>> print(prune_leaves(numbers, (2,)))
1
>>> print(numbers)
1
  2''',
    },
    {
        "key": "only_paths", "title": "Only Paths", "src": src("disc", 5, 4),
        "prompt": "Write a function <code>only_paths</code> that takes a tree <code>t</code> of numbers and a number <code>n</code> and returns a tree of only the nodes of <code>t</code> on a root-to-leaf path whose labels add to <code>n</code>, or <code>None</code> if there is no such path.",
        "template": '''def only_paths(t: Tree[int], n: int) -> Tree[int] | None:
    """Return a tree with only the nodes of t along paths from the root to a leaf of t
    for which the node labels of the path sum to n. If no paths sum to n, return None.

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
        return t
    new_branches = [only_paths(b, n - t.label) for b in t.branches]
    if any(new_branches):
        return Tree(t.label, [b for b in new_branches if b is not None])'''],
        "extra": '''>>> print(only_paths(Tree(4), 4))
4
>>> print(only_paths(Tree(4), 5))
None''',
    },
    {
        "key": "deep_map", "title": "Deep Map", "src": src("hw", 5, 1),
        "prompt": "Write a function <code>deep_map</code> that takes a one-argument function <code>f</code> and a list <code>s</code> and replaces every element of <code>s</code> that is not a list, including those inside nested lists, with <code>f</code> applied to it, without creating any new lists.",
        "template": '''def deep_map(f, s: list) -> None:
    """Replace all non-list elements x with f(x) in the nested list s.

    >>> six = [1, 2, [3, [4], 5], 6]
    >>> deep_map(lambda x: x * x, six)
    >>> six
    [1, 4, [9, [16], 25], 36]
    >>> # Check that you're not making new lists
    >>> s = [3, [1, [4, [1]]]]
    >>> s1 = s[1]
    >>> s2 = s1[1]
    >>> s3 = s2[1]
    >>> deep_map(lambda x: x + 1, s)
    >>> s
    [4, [2, [5, [2]]]]
    >>> s1 is s[1]
    True
    >>> s2 is s1[1]
    True
    >>> s3 is s2[1]
    True
    """
{{1}}''',
        "parts": ['''    for i in range(len(s)):
        if type(s[i]) == list:
            deep_map(f, s[i])
        else:
            s[i] = f(s[i])'''],
        "extra": '''>>> s = [-1, [[-2]]]
>>> print(deep_map(abs, s))
None
>>> s
[1, [[2]]]''',
    },
    {
        "key": "adder", "title": "Adder", "src": src("hw", 5, 3),
        "prompt": "Write a function <code>adder</code> that takes lists <code>x</code> and <code>y</code> holding the digits of two positive numbers, changes <code>x</code> to hold the digits of their sum, and returns <code>x</code>, without changing <code>y</code>.",
        "template": '''def adder(x: list[int], y: list[int]) -> list[int]:
    """Adds two numbers represented as lists of digits, mutating x.

    >>> a = [3, 4, 5]
    >>> b = [9, 9, 9, 4, 5]
    >>> adder(a, [5, 5])
    [4, 0, 0]
    >>> adder(a, [8, 3, 4])
    [1, 2, 3, 4]
    >>> adder(a, [3, 3, 3, 3, 3])
    [3, 4, 5, 6, 7]
    >>> a
    [3, 4, 5, 6, 7]
    >>> adder(b, [5, 5])
    [1, 0, 0, 0, 0, 0]
    >>> adder([5, 5], b)
    [1, 0, 0, 0, 5, 5]
    >>> b
    [1, 0, 0, 0, 0, 0]
    """
    assert max(x + y) <= 9 and min(x + y) >= 0, 'x and y should contain only digits'
{{1}}''',
        "parts": ['''    while len(x) < len(y):
        x.insert(0, 0)
    carry = 0
    for i in range(1, len(x) + 1):
        digit = x[-i] + carry
        if i <= len(y):
            digit += y[-i]
        x[-i], carry = digit % 10, digit // 10
    if carry:
        x.insert(0, carry)
    return x'''],
        "extra": '''>>> a = [9]
>>> adder(a, [1]) is a
True
>>> a
[1, 0]''',
    },
    {
        "key": "insert_items", "title": "Insert Items", "src": src("lab", 6, 2),
        "prompt": "Write a function <code>insert_items</code> that takes a list <code>s</code> and values <code>before</code> and <code>after</code>, inserts <code>after</code> right after each element of <code>s</code> equal to <code>before</code>, and returns <code>s</code>, without creating a new list.",
        "template": '''def insert_items(s: list[int], before: int, after: int) -> list[int]:
    """Insert after into s after each occurrence of before and then return s.

    >>> test_s = [1, 5, 8, 5, 2, 3]
    >>> new_s = insert_items(test_s, 5, 7)
    >>> new_s
    [1, 5, 7, 8, 5, 7, 2, 3]
    >>> test_s
    [1, 5, 7, 8, 5, 7, 2, 3]
    >>> new_s is test_s
    True
    >>> double_s = [1, 2, 1, 2, 3, 3]
    >>> double_s = insert_items(double_s, 3, 4)
    >>> double_s
    [1, 2, 1, 2, 3, 4, 3, 4]
    >>> large_s = [1, 4, 8]
    >>> large_s2 = insert_items(large_s, 4, 4)
    >>> large_s2
    [1, 4, 4, 8]
    >>> large_s3 = insert_items(large_s2, 4, 6)
    >>> large_s3
    [1, 4, 6, 4, 6, 8]
    >>> large_s3 is large_s
    True
    """
{{1}}''',
        "parts": ['''    i = 0
    while i < len(s):
        if s[i] == before:
            s.insert(i + 1, after)
            i += 1
        i += 1
    return s'''],
        "extra": '''>>> insert_items([], 1, 2), insert_items([1, 1], 1, 1)
([], [1, 1, 1, 1])''',
    },
    {
        "key": "smart_fridge", "title": "Smart Fridge", "src": src("disc", 6, 1),
        "prompt": "Write the methods <code>add_item</code> and <code>use_item</code> of the <code>SmartFridge</code> class so that each changes the stored quantity of an item and returns the message shown in the examples.",
        "template": '''class SmartFridge:
    """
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
        "key": "vending_machine", "title": "Vending Machine", "src": src("lab", 6, 5),
        "prompt": "Write the class <code>VendingMachine</code>, which sells one product at a fixed price, so that <code>restock</code>, <code>add_funds</code> and <code>vend</code> change its stock and balance and return the messages shown in the examples.",
        "template": '''class VendingMachine:
    """A vending machine that vends some product for some price.

    >>> v = VendingMachine('candy', 10)
    >>> v.vend()
    'Nothing left to vend. Please restock.'
    >>> v.add_funds(15)
    'Nothing left to vend. Please restock. Here is your $15.'
    >>> v.restock(2)
    'Current candy stock: 2'
    >>> v.vend()
    'Please add $10 more funds.'
    >>> v.add_funds(7)
    'Current balance: $7'
    >>> v.vend()
    'Please add $3 more funds.'
    >>> v.add_funds(5)
    'Current balance: $12'
    >>> v.vend()
    'Here is your candy and $2 change.'
    >>> v.add_funds(10)
    'Current balance: $10'
    >>> v.vend()
    'Here is your candy.'
    >>> v.add_funds(15)
    'Nothing left to vend. Please restock. Here is your $15.'

    >>> w = VendingMachine('soda', 2)
    >>> w.restock(3)
    'Current soda stock: 3'
    >>> w.restock(3)
    'Current soda stock: 6'
    >>> w.add_funds(2)
    'Current balance: $2'
    >>> w.vend()
    'Here is your soda.'
    """
    def __init__(self, product, price):
        """Set the product and its price, as well as other instance attributes."""
{{1}}

    def restock(self, n):
        """Add n to the stock and return a message about the updated stock level.

        E.g., Current candy stock: 3
        """
{{2}}

    def add_funds(self, n):
        """If the machine is out of stock, return a message informing the user to restock
        (and return their n dollars).

        E.g., Nothing left to vend. Please restock. Here is your $4.

        Otherwise, add n to the balance and return a message about the updated balance.

        E.g., Current balance: $4
        """
{{3}}

    def vend(self):
        """Dispense the product if there is sufficient stock and funds and
        return a message. Update the stock and balance accordingly.

        E.g., Here is your candy and $2 change.

        If not, return a message suggesting how to correct the problem.

        E.g., Nothing left to vend. Please restock.
              Please add $3 more funds.
        """
{{4}}''',
        "parts": ['''        self.product = product
        self.price = price
        self.stock = 0
        self.balance = 0''',
                  '''        self.stock += n
        return f'Current {self.product} stock: {self.stock}\'''',
                  '''        if self.stock == 0:
            return f'Nothing left to vend. Please restock. Here is your ${n}.'
        self.balance += n
        return f'Current balance: ${self.balance}\'''',
                  '''        if self.stock == 0:
            return 'Nothing left to vend. Please restock.'
        difference = self.price - self.balance
        if difference > 0:
            return f'Please add ${difference} more funds.'
        message = f'Here is your {self.product}'
        if difference != 0:
            message += f' and ${-difference} change'
        self.balance = 0
        self.stock -= 1
        return message + '.\''''],
        "extra": '''>>> m = VendingMachine('gum', 1)
>>> m.restock(1), m.add_funds(1), m.vend(), m.vend()
('Current gum stock: 1', 'Current balance: $1', 'Here is your gum.', 'Nothing left to vend. Please restock.')''',
    },
    {
        "key": "counter", "title": "Counter", "src": src("disc", 6, 4),
        "prompt": "Write the class <code>Counter</code> so that each counter's <code>count</code> is the number of times <code>inc</code> has been called on it or on any counter created from it by <code>spawn</code>, directly or through other spawned counters.",
        "template": '''class Counter:
    """Counts how many times inc has been invoked on itself or any of its descendants.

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
        "key": "repeated", "title": "Repeated", "src": src("lab", 7, 3),
        "prompt": "Write a function <code>repeated</code> that takes an iterator <code>t</code> and an integer <code>k</code> greater than 1 and returns the first value in <code>t</code> that appears <code>k</code> times in a row, calling <code>next</code> on <code>t</code> as few times as possible.",
        "template": '''def repeated(t: Iterator[int], k: int) -> int:
    """Return the first value in iterator t that appears k times in a row,
    calling next on t as few times as possible.

    >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> repeated(s, 2)
    9
    >>> t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> repeated(t, 3)
    8
    >>> u = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
    >>> repeated(u, 3)
    2
    >>> repeated(u, 3)
    5
    >>> v = iter([4, 1, 6, 6, 7, 7, 8, 8, 2, 2, 2, 5])
    >>> repeated(v, 3)
    2
    """
    assert k > 1
{{1}}''',
        "parts": ['''    count, last = 0, None
    while True:
        x = next(t)
        if x == last:
            count += 1
        else:
            last, count = x, 1
        if count == k:
            return x'''],
        "extra": '''>>> w = iter([1, 1, 2, 3])
>>> repeated(w, 2), next(w)
(1, 2)''',
    },
    {
        "key": "merge", "title": "Merge", "src": src("lab", 7, 5),
        "prompt": "Write a generator function <code>merge</code> that takes two infinite iterators <code>a</code> and <code>b</code>, each strictly increasing, and yields every value that appears in either one, in increasing order and without repeats.",
        "template": '''def sequence(start, step):
    while True:
        yield start
        start += step

def merge(a, b):
    """Yield the elements of strictly increasing iterables a and b, removing
    repeats. Assume that a and b have no repeats within them.

    >>> a = sequence(2, 3) # 2, 5, 8, 11, 14, ...
    >>> b = sequence(3, 2) # 3, 5, 7, 9, 11, 13, 15, ...
    >>> result = merge(a, b) # 2, 3, 5, 7, 8, 9, 11, 13, 14, 15
    >>> [next(result) for _ in range(10)]
    [2, 3, 5, 7, 8, 9, 11, 13, 14, 15]
    """
    next_a, next_b = next(a), next(b)
    while True:
        if next_a == next_b:
{{1}}
        elif next_a < next_b:
{{2}}
        else:
{{3}}''',
        "parts": ['''            yield next_a
            next_a, next_b = next(a), next(b)''',
                  '''            yield next_a
            next_a = next(a)''',
                  '''            yield next_b
            next_b = next(b)'''],
        "extra": '''>>> m = merge(sequence(1, 1), sequence(1, 1))
>>> [next(m) for _ in range(4)]
[1, 2, 3, 4]
>>> type(merge(sequence(0, 1), sequence(0, 2))).__name__
'generator\'''',
    },
    {
        "key": "yield_paths", "title": "Yield Paths", "src": src("disc", 7, 3),
        "prompt": "Write a generator function <code>yield_paths</code> that takes a tree <code>t</code> and a value and yields, as a list of labels, every path from the root of <code>t</code> to a node labeled with that value.",
        "template": '''def yield_paths[T](t: Tree[T], value: T) -> Iterator[list[T]]:
    """Yields all possible paths from the root of t to a node with the label
    value as a list.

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
    """Yield all the ways to climb a set of n stairs taking
    1 or 2 steps at a time.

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

DOGS = """CREATE TABLE parents AS
  SELECT "ace" AS parent, "bella" AS child UNION
  SELECT "ace"          , "charlie"        UNION
  SELECT "daisy"        , "hank"           UNION
  SELECT "finn"         , "ace"            UNION
  SELECT "finn"         , "daisy"          UNION
  SELECT "finn"         , "ginger"         UNION
  SELECT "ellie"        , "finn";

CREATE TABLE dogs AS
  SELECT "ace" AS name, "long" AS fur, 26 AS height UNION
  SELECT "bella"      , "short"      , 52           UNION
  SELECT "charlie"    , "long"       , 47           UNION
  SELECT "daisy"      , "long"       , 46           UNION
  SELECT "ellie"      , "short"      , 35           UNION
  SELECT "finn"       , "curly"      , 32           UNION
  SELECT "ginger"     , "short"      , 28           UNION
  SELECT "hank"       , "curly"      , 31;

CREATE TABLE sizes AS
  SELECT "toy" AS size, 24 AS min, 28 AS max UNION
  SELECT "mini"       , 28       , 35        UNION
  SELECT "medium"     , 35       , 45        UNION
  SELECT "standard"   , 45       , 60;"""

PIZZAS = """CREATE TABLE pizzas AS
  SELECT "Artichoke" AS name, 12 AS open, 15 AS close UNION
  SELECT "La Val's"         , 11        , 22          UNION
  SELECT "Sliver"           , 11        , 20          UNION
  SELECT "Cheeseboard"      , 16        , 23          UNION
  SELECT "Emilia's"         , 13        , 18;"""

MEALS = """CREATE TABLE meals AS
  SELECT "breakfast" AS meal, 11 AS time UNION
  SELECT "lunch"            , 13         UNION
  SELECT "dinner"           , 19         UNION
  SELECT "snack"            , 22;"""

FINALS = """CREATE TABLE finals AS
  SELECT "RSF" AS hall, "61A" AS course UNION
  SELECT "Wheeler"    , "61A"           UNION
  SELECT "Pimentel"   , "61A"           UNION
  SELECT "Li Ka Shing", "61A"           UNION
  SELECT "Stanley"    , "61A"           UNION
  SELECT "RSF"        , "61B"           UNION
  SELECT "Wheeler"    , "61B"           UNION
  SELECT "Morgan"     , "61B"           UNION
  SELECT "Wheeler"    , "61C"           UNION
  SELECT "Pimentel"   , "61C"           UNION
  SELECT "Soda 310"   , "61C"           UNION
  SELECT "Soda 306"   , "10"            UNION
  SELECT "RSF"        , "70";"""

ROOMS = """CREATE TABLE sizes AS
  SELECT "RSF" AS room, 900 AS seats UNION
  SELECT "Wheeler"    , 700          UNION
  SELECT "Pimentel"   , 500          UNION
  SELECT "Li Ka Shing", 300          UNION
  SELECT "Stanley"    , 300          UNION
  SELECT "Morgan"     , 100          UNION
  SELECT "Soda 306"   , 80           UNION
  SELECT "Soda 310"   , 40           UNION
  SELECT "Soda 320"   , 30;"""

# "order": "any" (rows in any order), "exact" (rows in this order), or
# "groups" (groups in this order, rows within a group in any order).
SQL = [
    {
        "key": "by_parent_height", "title": "By Parent Height", "src": src("hw", 9, 1),
        "tables": DOGS, "data": "dogs",
        "prompt": "Write a query that creates the table <code>by_parent_height</code> with one column <code>child</code>, listing every dog that has a parent, ordered by the height of its parent from tallest to shortest.",
        "template": '''-- The size of each dog
CREATE TABLE by_parent_height AS
{{1}};''',
        "parts": ['''  SELECT child FROM parents, dogs WHERE name = parent ORDER BY height DESC'''],
        "result": "by_parent_height", "columns": ["child"], "order": "groups",
        "rows": [[["hank"]], [["finn"]], [["ace"], ["daisy"], ["ginger"]], [["bella"], ["charlie"]]],
    },
    {
        "key": "size_of_dogs", "title": "Size of Dogs", "src": src("hw", 9, 2),
        "tables": DOGS, "data": "dogs",
        "prompt": "Write a query that creates the table <code>size_of_dogs</code> with columns <code>name</code> and <code>size</code>, giving each dog the size whose <code>min</code> is less than the dog's height and whose <code>max</code> is at least the dog's height.",
        "template": '''CREATE TABLE size_of_dogs AS
{{1}};''',
        "parts": ['''  SELECT name, size FROM dogs, sizes WHERE height > min AND height <= max'''],
        "result": "size_of_dogs", "columns": ["name", "size"], "order": "any",
        "rows": [["ace", "toy"], ["bella", "standard"], ["charlie", "standard"], ["daisy", "standard"],
                 ["ellie", "mini"], ["finn", "mini"], ["ginger", "toy"], ["hank", "mini"]],
        "needs": ["size_of_dogs"],
    },
    {
        "key": "sentences", "title": "Sentences", "src": src("hw", 9, 3),
        "tables": DOGS, "data": "dogs",
        "prompt": "Write a query that creates the table <code>sentences</code> with one column of sentences, one for each pair of siblings of the same size, in the form shown in the comment.",
        "template": '''-- [The two siblings, X and Y, have the same size: SIZE]
-- Write a query for siblings first, with the two names of each pair in alphabetical order.
CREATE TABLE siblings AS
{{1}};

CREATE TABLE sentences AS
{{2}};''',
        "parts": ['''  SELECT a.child AS first, b.child AS second
    FROM parents AS a, parents AS b
    WHERE a.parent = b.parent AND a.child < b.child''',
                  '''  SELECT "The two siblings, " || first || " and " || second || ", have the same size: " || x.size
    FROM siblings, size_of_dogs AS x, size_of_dogs AS y
    WHERE first = x.name AND second = y.name AND x.size = y.size'''],
        "result": "sentences", "columns": None, "order": "any",
        "rows": [["The two siblings, bella and charlie, have the same size: standard"],
                 ["The two siblings, ace and ginger, have the same size: toy"]],
        "setup_extra": "CREATE TABLE size_of_dogs AS SELECT name, size FROM dogs, sizes WHERE height > min AND height <= max;",
    },
    {
        "key": "low_variance", "title": "Low Variance", "src": src("hw", 9, 4),
        "tables": DOGS, "data": "dogs",
        "prompt": "Write a query that creates the table <code>low_variance</code> with columns <code>fur</code> and <code>height_range</code>, giving the tallest height minus the shortest height for each fur type in which every dog's height is within 30% of that fur type's average height.",
        "template": '''CREATE TABLE low_variance AS
{{1}};''',
        "parts": ['''  SELECT fur, MAX(height) - MIN(height) FROM dogs GROUP BY fur
    HAVING MIN(height) >= 0.7 * AVG(height) AND MAX(height) <= 1.3 * AVG(height)'''],
        "result": "low_variance", "columns": None, "order": "any",
        "rows": [["curly", 1]],
    },
    {
        "key": "opening", "title": "Open Early", "src": src("lab", 10, 1),
        "tables": PIZZAS, "data": "pizzas",
        "prompt": "Write a query that creates the table <code>opening</code> with one column <code>name</code>, listing the pizza places that open before 13 o'clock in reverse alphabetical order.",
        "template": '''CREATE TABLE opening AS
{{1}};''',
        "parts": ['''  SELECT name FROM pizzas WHERE open < 13 ORDER BY name DESC'''],
        "result": "opening", "columns": ["name"], "order": "exact",
        "rows": [["Sliver"], ["La Val's"], ["Artichoke"]],
    },
    {
        "key": "study", "title": "Study Session", "src": src("lab", 10, 2),
        "tables": PIZZAS, "data": "pizzas",
        "prompt": "Write a query that creates the table <code>study</code> with columns <code>name</code> and <code>duration</code>, giving each pizza place that opens before 14 o'clock and the number of hours from its opening until 14 o'clock.",
        "template": '''CREATE TABLE study AS
{{1}};''',
        "parts": ['''  SELECT name, 14 - open AS duration FROM pizzas WHERE open < 14'''],
        "result": "study", "columns": ["name", "duration"], "order": "any",
        "rows": [["La Val's", 3], ["Sliver", 3], ["Artichoke", 2], ["Emilia's", 1]],
    },
    {
        "key": "late", "title": "Late Night Snack", "src": src("disc", 11, 1),
        "tables": PIZZAS + "\n\n" + MEALS, "data": "pizzas_meals",
        "prompt": "Write a query that creates the table <code>late</code> with one column <code>status</code>, giving a sentence with the name and closing time of each pizza place that closes at or after snack time, without writing any numbers in the query.",
        "template": '''CREATE TABLE late AS
{{1}};''',
        "parts": ['''  SELECT name || " closes at " || close AS status
    FROM pizzas, meals WHERE meal = "snack" AND close >= time'''],
        "result": "late", "columns": ["status"], "order": "any",
        "rows": [["Cheeseboard closes at 23"], ["La Val's closes at 22"]],
    },
    {
        "key": "double", "title": "Double Pizza", "src": src("disc", 11, 2),
        "tables": PIZZAS + "\n\n" + MEALS, "data": "pizzas_meals",
        "prompt": "Write a query that creates the table <code>double</code> with columns <code>first</code>, <code>second</code> and <code>name</code>, giving each pair of meals more than 6 hours apart together with each pizza place that is open for both meals.",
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
        "parts": ['''  SELECT a.room || " and " || b.room || " together have " || (a.seats + b.seats) || " seats" AS rooms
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
    {
        "key": "seats", "title": "Total Seats", "src": src("lab", 11, 4),
        "tables": FINALS + "\n\n" + ROOMS, "data": "finals_rooms",
        "prompt": "Write a query that creates the table <code>seats</code> with columns <code>course</code> and <code>total</code>, giving the total number of seats in the rooms of each course that holds its final in at least two rooms.",
        "template": '''CREATE TABLE seats AS
{{1}};''',
        "parts": ['''  SELECT course, SUM(seats) AS total FROM finals, sizes
    WHERE hall = room GROUP BY course HAVING COUNT(*) > 1'''],
        "result": "seats", "columns": ["course", "total"], "order": "any",
        "rows": [["61A", 2700], ["61B", 1700], ["61C", 1240]],
    },
    {
        "key": "shared", "title": "Shared Rooms", "src": src("lab", 11, 5),
        "tables": FINALS, "data": "finals",
        "prompt": "Write a query that creates the table <code>shared</code> with columns <code>course</code> and <code>shared</code>, giving for each course the number of its halls that some other course also uses.",
        "template": '''CREATE TABLE shared AS
{{1}};''',
        "parts": ['''  SELECT a.course, COUNT(DISTINCT a.hall) AS shared FROM finals AS a, finals AS b
    WHERE a.hall = b.hall AND a.course != b.course GROUP BY a.course'''],
        "result": "shared", "columns": ["course", "shared"], "order": "any",
        "rows": [["61A", 3], ["61B", 2], ["61C", 2], ["70", 1]],
    },
]

# ----------------------------------------------------------------- Gleam ---

HW8_TYPES = '''pub type Operator {
  Add
  Sub
  Mul
  Div
}

pub type Expr {
  Var(String)
  N(Int)
  Binary(Operator, Expr, Expr)
}

pub fn symbol(operator: Operator) -> String {
  case operator {
    Add -> "+"
    Sub -> "-"
    Mul -> "*"
    Div -> "/"
  }
}

pub fn calculate(operator: Operator, a: Int, b: Int) -> Int {
  case operator {
    Add -> a + b
    Sub -> a - b
    Mul -> a * b
    Div -> a / b
  }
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
        "key": "smallest_factor", "title": "Smallest Factor", "src": src("hw", 7, 2),
        "prompt": "Write a function <code>smallest_factor</code> that takes an integer <code>n</code> greater than 1 and returns the smallest factor of <code>n</code> greater than 1, with any helper function defined outside it.",
        "template": '''// smallest_factor(51) == 3
// smallest_factor(49) == 7
// smallest_factor(13) == 13
pub fn smallest_factor(n: Int) -> Int {
{{1}}
}
{{2}}''',
        "parts": ["  factor_from(n, 2)",
                  '''
fn factor_from(n: Int, k: Int) -> Int {
  case n % k == 0 {
    True -> k
    False -> factor_from(n, k + 1)
  }
}'''],
        "tests": ['smallest_factor(51) == 3', 'smallest_factor(49) == 7', 'smallest_factor(13) == 13',
                  'smallest_factor(2) == 2', 'smallest_factor(91) == 7'],
    },
    {
        "key": "pairs_gleam", "title": "Pairs", "src": src("hw", 7, 4),
        "prompt": "Write a function <code>pairs</code> that takes a list <code>s</code> and returns whether <code>s</code> has even length and each element at an even index equals the element after it.",
        "template": '''// pairs([1, 1, 5, 5, 3, 3]) == True
// pairs([5, 5, 5, 5]) == True
// pairs([1, 2, 1, 2]) == False
// pairs([1, 2, 2, 3, 3, 1]) == False
// pairs([1, 1, 2]) == False
// pairs([]) == True
pub fn pairs(s: List(a)) -> Bool {
{{1}}
}''',
        "parts": ['''  case s {
    [] -> True
    [_] -> False
    [a, b, ..tail] -> a == b && pairs(tail)
  }'''],
        "tests": ['pairs([1, 1, 5, 5, 3, 3]) == True', 'pairs([5, 5, 5, 5]) == True', 'pairs([1, 2, 1, 2]) == False',
                  'pairs([1, 2, 2, 3, 3, 1]) == False', 'pairs([1, 1, 2]) == False', 'pairs([]) == True'],
    },
    {
        "key": "longest_increasing", "title": "Longest Increasing Sublist", "src": src("hw", 7, 5),
        "prompt": "Write a function <code>longest_increasing</code> that takes a list <code>s</code> of integers and returns its longest strictly increasing sublist, keeping the elements in their original order.",
        "template": '''import gleam/list

// longest_increasing([1, 2, 3, 4, 9, 3, 4, 1, 10, 5]) == [1, 2, 3, 4, 9, 10]
// longest_increasing([3, 1, 2]) == [1, 2]
// longest_increasing([2, 2, 2]) == [2]
pub fn longest_increasing(s: List(Int)) -> List(Int) {
{{1}}
}''',
        "parts": ['''  case s {
    [] -> []
    [first, ..rest] -> {
      let with_first = [first, ..longest_increasing(list.filter(rest, fn(x) { x > first }))]
      let without_first = longest_increasing(rest)
      case list.length(with_first) >= list.length(without_first) {
        True -> with_first
        False -> without_first
      }
    }
  }'''],
        "tests": ['longest_increasing([1, 2, 3, 4, 9, 3, 4, 1, 10, 5]) == [1, 2, 3, 4, 9, 10]',
                  'longest_increasing([3, 1, 2]) == [1, 2]', 'longest_increasing([2, 2, 2]) == [2]',
                  'longest_increasing([]) == []'],
    },
    {
        "key": "remove", "title": "Remove", "src": src("lab", 8, 2),
        "prompt": "Write a function <code>remove</code> that takes a list <code>s</code> and a value <code>x</code> and returns the elements of <code>s</code> not equal to <code>x</code>, in their original order.",
        "template": '''// remove([3, 4, 3, 4, 4, 3], 3) == [4, 4, 4]
// remove([3, 4, 3, 4, 4, 3], 4) == [3, 3, 3]
// remove([1, 3, 2], 42) == [1, 3, 2]
pub fn remove(s: List(Int), x: Int) -> List(Int) {
  case s {
    [] -> []
{{1}}
  }
}''',
        "parts": ['''    [first, ..rest] if first == x -> remove(rest, x)
    [first, ..rest] -> [first, ..remove(rest, x)]'''],
        "tests": ['remove([3, 4, 3, 4, 4, 3], 3) == [4, 4, 4]', 'remove([3, 4, 3, 4, 4, 3], 4) == [3, 3, 3]',
                  'remove([1, 3, 2], 42) == [1, 3, 2]', 'remove([], 1) == []'],
    },
    {
        "key": "pair_up", "title": "Pair Up", "src": src("lab", 8, 3),
        "prompt": "Write a function <code>pair_up</code> that takes a list <code>s</code> and returns its elements in order, split into lists of 2 except the last list, which has 2 or 3 elements, or is <code>s</code> itself when <code>s</code> has fewer than 2 elements.",
        "template": '''// pair_up([3, 4, 5, 6, 7, 8]) == [[3, 4], [5, 6], [7, 8]]
// pair_up([3, 4, 5, 6, 7, 8, 9]) == [[3, 4], [5, 6], [7, 8, 9]]
// pair_up([1, 2, 3]) == [[1, 2, 3]]
// pair_up([1]) == [[1]]
// pair_up([]) == [[]]
pub fn pair_up(s: List(a)) -> List(List(a)) {
{{1}}
}''',
        "parts": ['''  case s {
    [first, second, third, fourth, ..rest] ->
      [[first, second], ..pair_up([third, fourth, ..rest])]
    _ -> [s]
  }'''],
        "tests": ['pair_up([3, 4, 5, 6, 7, 8]) == [[3, 4], [5, 6], [7, 8]]',
                  'pair_up([3, 4, 5, 6, 7, 8, 9]) == [[3, 4], [5, 6], [7, 8, 9]]',
                  'pair_up([1, 2, 3]) == [[1, 2, 3]]', 'pair_up([1]) == [[1]]', 'pair_up([]) == [[]]',
                  'pair_up([1, 2, 3, 4]) == [[1, 2], [3, 4]]'],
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
        "key": "to_string", "title": "Expression to String", "src": src("hw", 8, 1),
        "prompt": "Write a function <code>to_string</code> that takes an <code>Expr</code> and returns it as a string, with every <code>Binary</code> in parentheses and one space on each side of its operator.",
        "template": "import gleam/int\n\n" + HW8_TYPES + '''

// to_string(Binary(Mul, Var("x"), Binary(Add, N(2), N(3)))) == "(x * (2 + 3))"
// to_string(Binary(Add, Binary(Add, N(1), N(2)), Binary(Add, N(3), N(4)))) == "((1 + 2) + (3 + 4))"
pub fn to_string(expr: Expr) -> String {
{{1}}
}''',
        "parts": ['''  case expr {
    Var(name) -> name
    N(n) -> int.to_string(n)
    Binary(operator, left, right) ->
      "(" <> to_string(left) <> " " <> symbol(operator) <> " " <> to_string(right) <> ")"
  }'''],
        "tests": ['to_string(Binary(Mul, Var("x"), Binary(Add, N(2), N(3)))) == "(x * (2 + 3))"',
                  'to_string(Binary(Add, Binary(Add, N(1), N(2)), Binary(Add, N(3), N(4)))) == "((1 + 2) + (3 + 4))"',
                  'to_string(N(7)) == "7"'],
    },
    {
        "key": "eval_expr", "title": "Evaluate", "src": src("hw", 8, 2),
        "prompt": "Write a function <code>eval</code> that takes an <code>Expr</code> and a dictionary of variable values and returns <code>Ok</code> of the expression's value, or <code>Error(NameNotFound(name))</code> for the first variable it reaches that has no value.",
        "template": "import gleam/dict.{type Dict}\n\n" + HW8_TYPES + '''

pub type EvalError {
  NameNotFound(String)
  WrongArgumentCount(want: Int, got: Int)
}

// let bindings = dict.from_list([#("x", 3)])
// eval(Binary(Mul, Var("x"), Binary(Add, N(2), N(3))), bindings) == Ok(15)
// eval(Binary(Add, Var("x"), Var("y")), bindings) == Error(NameNotFound("y"))
pub fn eval(expr: Expr, bindings: Dict(String, Int)) -> Result(Int, EvalError) {
  case expr {
{{1}}
    Binary(operator, left, right) ->
      case eval(left, bindings), eval(right, bindings) {
        Ok(a), Ok(b) -> Ok(calculate(operator, a, b))
        Error(e), _ -> Error(e)
        _, Error(e) -> Error(e)
      }
  }
}''',
        "parts": ['''    N(n) -> Ok(n)
    Var(name) ->
      case dict.get(bindings, name) {
        Ok(value) -> Ok(value)
        Error(Nil) -> Error(NameNotFound(name))
      }'''],
        "tests": ['let bindings = dict.from_list([#("x", 3)])',
                  'eval(Binary(Mul, Var("x"), Binary(Add, N(2), N(3))), bindings) == Ok(15)',
                  'eval(Binary(Add, Var("x"), Var("y")), bindings) == Error(NameNotFound("y"))',
                  'eval(Binary(Div, N(7), N(2)), bindings) == Ok(3)'],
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
        "key": "short_circuit", "title": "The Truth Will Prevail", "src": src("lab", 2, 1),
        "intro": "What does Python display for each expression? Write <code>Error</code> if evaluating it raises an error.",
        "setup": "",
        "parts": ["True and 13", "False or 0", "not 10", "not None", "True and 1 / 0", "True or 1 / 0",
                  "-1 and 1 > 0", "-1 or 5", "(1 + 1) and 1", "print(3) or \"\""],
    },
    {
        "key": "short_circuit_f", "title": "The Truth Will Prevail, continued", "src": src("lab", 2, 1),
        "intro": "With the function <code>f</code> below defined, what does Python display for each expression?",
        "setup": '''def f(x):
    if x == 0:
        return "zero"
    elif x > 0:
        return "positive"
    else:
        return ""''',
        "parts": ["0 or f(1)", "f(0) or f(-1)", "f(0) and f(-1)"],
    },
    {
        "key": "lambda_wwpd", "title": "Lambda", "src": src("lab", 2, 3),
        "intro": "After the lines below run, what does Python display for each expression?",
        "setup": '''b = lambda x, y: lambda: x + y
c = b(8, 4)
d = lambda f: f(4)
def square(x):
    return x * x
higher_order_lambda = lambda f: lambda x: f(x)
g = lambda x: x * x
call_thrice = lambda f: lambda x: f(f(f(x)))''',
        "parts": ["(lambda: 3)()", "c()", "d(square)", "higher_order_lambda(g)(2)",
                  "call_thrice(lambda y: y + 2)(5)"],
    },
    {
        "key": "lists_ranges", "title": "Lists and Ranges", "src": src("lab", 3, 1),
        "intro": "After the line below runs, what does Python display for each expression?",
        "setup": "s = [7//3, 5, [4, 0, 1], 2]",
        "parts": ["s[0]", "s[2]", "s[-1]", "len(s)", "4 in s", "4 in s[2]", "s[2] + [3 + 2]", "5 in s[2]",
                  "s[2] * 2", "list(range(3, 6))", "range(4)[-1]"],
    },
    {
        "key": "comprehensions", "title": "List Comprehensions", "src": src("lab", 3, 4),
        "intro": "What does Python display for each expression?",
        "setup": "",
        "parts": ["[2 * x for x in range(4)]", "[y for y in [6, 1, 6, 1] if y > 2]",
                  "[[1] + s for s in [[4], [5, 6]]]", "[z + 1 for z in range(10) if z % 3 == 0]"],
    },
]
