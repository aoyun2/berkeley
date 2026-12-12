"""CS 61A Fall 2026 final review: Python exercises.

Run all the examples:   python3 -m doctest final_review.py
"""
from collections.abc import Iterator
from dataclasses import dataclass, field


@dataclass
class Link:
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

    def is_leaf(self):
        return not self.branches

    def __str__(self):
        def lines(t, indent):
            yield "  " * indent + str(t.label)
            for b in t.branches:
                yield from lines(b, indent + 1)
        return "\n".join(lines(self, 0))


type LinkedList[T] = Link | tuple[()]


# Largest Factor (Homework 1, Q3): https://cs61a.org/fa26/hw/hw01/
# Implement largest_factor, which takes an integer n that is greater than 1
# and returns the largest integer that is smaller than n and evenly divides n.
# For example, the factors of 15 are 1, 3, 5 and 15, so largest_factor(15) is
# 5. A prime such as 13 has no factor between 1 and itself, so the answer is
# 1.
# Hint:
# To check whether b evenly divides a, test a % b == 0.
def largest_factor(n):
    """Return the largest factor of n that is smaller than n.

    >>> largest_factor(15) # factors are 1, 3, 5
    5
    >>> largest_factor(80) # factors are 1, 2, 4, 5, 8, 10, 16, 20, 40
    40
    >>> largest_factor(13) # factors are 1, 13
    1
    """
    factor = n - 1
    while factor > 0:
        if n % factor == 0:
            return factor
        factor -= 1


# Make Repeater (Homework 2, Q3): https://cs61a.org/fa26/hw/hw02/
# Implement make_repeater, which takes a one-argument function f and a
# positive integer n. It returns a one-argument function that, given x,
# computes f(f(...f(x)...)), the result of applying f to x a total of n times.
# For example, make_repeater(square, 3)(5) squares 5 three times: 5 becomes
# 25, then 625, then 390625.
def square(x):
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
    def repeated(x):
        for _ in range(n):
            x = f(x)
        return x
    return repeated


# Count Cond (Lab 2, Q5): https://cs61a.org/fa26/labs/lab02/
# The functions count_fives and count_primes below share a structure: both
# loop over the integers from 1 to n and count how many of them satisfy a
# condition. count_fives counts the i for which the digits of n * i sum to 5;
# count_primes counts the i that are prime.
# Generalize this pattern. Implement count_cond, which takes a two-argument
# predicate condition(n, i) and returns a one-argument function. That function
# takes n and counts the integers i from 1 to n for which condition(n, i) is
# true.
# For example, count_cond(lambda n, i: is_prime(i)) behaves like count_primes,
# so applying it to 20 gives 8 (the primes 2, 3, 5, 7, 11, 13, 17, 19).
def sum_digits(y):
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
    def count(n):
        i, total = 1, 0
        while i <= n:
            if condition(n, i):
                total += 1
            i += 1
        return total
    return count


# Match Maker (Discussion 2, Q5): https://cs61a.org/fa26/discussions/disc02/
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
            if (x % 10) != (x // 10 ** k) % 10:
                return False
            x //= 10
        return True
    return check


# Num Eights (Homework 3, Q1): https://cs61a.org/fa26/hw/hw03/
# Implement num_eights, which takes a positive integer n and returns the
# number of times the digit 8 appears in n.
# For example, num_eights(8782089) is 3. The function must be recursive:
# assignment statements and loops are not allowed (the last doctest checks
# this).
# Hint:
# The last digit of n is n % 10, and the rest of n is n // 10. Count the last
# digit, then let the recursive call count the rest.
def num_eights(n):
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
    if n % 10 == 8:
        return 1 + num_eights(n // 10)
    elif n < 10:
        return 0
    else:
        return num_eights(n // 10)


# Count Coins (Homework 3, Q4): https://cs61a.org/fa26/hw/hw03/
# Given a positive integer total, a set of coins makes change for total if the
# values of the coins add up to total. Using coins of 1, 5, 10 and 25 cents,
# there are 6 ways to make change for 15 cents:
# - 15 1-cent coins
# - 10 1-cent and 1 5-cent coins
# - 5 1-cent and 2 5-cent coins
# - 5 1-cent and 1 10-cent coins
# - 3 5-cent coins
# - 1 5-cent and 1 10-cent coin
# Implement the recursive function count_coins, which takes a positive integer
# total and returns the number of ways to make change for total using these
# coins. The function next_smaller_coin returns the next smaller coin value,
# or None if there is none.
# Hint:
# This is the structure of count_partitions from Composing Programs 1.7:
# either use at least one of the largest coin allowed, or use none of it. A
# helper function can keep track of the largest coin still allowed.
def next_smaller_coin(coin):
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
    def constrained_count(total, largest):
        if total == 0:
            return 1
        if total < 0 or largest is None:
            return 0
        with_largest = constrained_count(total - largest, largest)
        without_largest = constrained_count(total, next_smaller_coin(largest))
        return with_largest + without_largest
    return constrained_count(total, 25)


# Maximum Subsequence (Homework 3, Q5): https://cs61a.org/fa26/hw/hw03/
# A subsequence of a number is a sequence of its digits, in order, with some
# digits possibly left out. For example, 1234 has subsequences 1, 12, 134, 234
# and 1234, among others; 2012 has 22 and 212 as subsequences but not 221.
# Implement max_subseq, which takes non-negative integers n and t and returns
# the largest subsequence of n that has at most t digits. For example,
# max_subseq(2012, 2) is 22 and max_subseq(12345, 1) is 5.
# Appending a digit d to the end of a number n is 10 * n + d.
# Hint:
# Split on the last digit of n: either it is in the subsequence (and t goes
# down by one for the rest) or it is not (and t stays the same). Return the
# larger of the two results.
def max_subseq(n, t):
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
    if n == 0 or t == 0:
        return 0
    with_last = max_subseq(n // 10, t - 1) * 10 + n % 10
    without_last = max_subseq(n // 10, t)
    return max(with_last, without_last)


# Max Product (Discussion 4, Q2): https://cs61a.org/fa26/discussions/disc04/
# Implement max_product, which takes a list of integers s, each at least 1,
# and returns the largest product that can be formed by multiplying together
# elements of s no two of which are next to each other in s. The product of no
# elements is 1, so an empty list gives 1.
# For example, in [10, 3, 1, 9, 2] the best choice is 10 and 9, giving 90.
# Hint:
# Either the first element is used, and then the second cannot be, or the
# first element is not used. Compute both and return the larger.
def max_product(s: list[int]) -> int:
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
    if s == []:
        return 1
    return max(s[0] * max_product(s[2:]), max_product(s[1:]))


# Sum Fun (Discussion 4, Q3): https://cs61a.org/fa26/discussions/disc04/
# Implement sums, which takes positive integers n and m and returns a list of
# all lists of positive integers, each at most m, that sum to n and have no
# two equal adjacent elements. Order matters, so [1, 2] and [2, 1] are
# different lists. The lists may appear in any order.
# Hint:
# Choose the first element k from 1 to m, find the lists that sum to n - k,
# and put k in front of each one whose first element is not k. When k equals
# n, the list [k] itself works.
def sums(n: int, m: int) -> list[list[int]]:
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
        result.extend([[k] + rest for rest in sums(n - k, m) if rest == [] or rest[0] != k])
    return result


# Flatten (Lab 3, Q7): https://cs61a.org/fa26/labs/lab03/
# A nested list of integers is a list whose items are integers or nested lists
# of integers. Implement flatten, which takes a nested list s and returns a
# list of the integers that appear anywhere in s, in order.
# The input must not change: build a new list instead of mutating s.
# Hint:
# To test whether x is a list, use type(x) == list (or isinstance(x, list)):
# it is False for 3 and True for [1, 2, 3].
def flatten(s):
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
    result = []
    for x in s:
        if type(x) == list:
            result += flatten(x)
        else:
            result.append(x)
    return result


# Change (Lab 4, Q2): https://cs61a.org/fa26/labs/lab04/
# Implement change, which takes a linked list s and two values old and new. It
# returns a new linked list that is s with every element equal to old replaced
# by new. The original s must not change.
# Hint:
# A recursive solution is simplest: change the rest of the list, then put the
# first element (or new, if the first element is old) in front.
def change[T](s: LinkedList[T], old: T, new: T) -> LinkedList[T]:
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
    if s == ():
        return ()
    first = new if s.first == old else s.first
    return Link(first, change(s.rest, old, new))


# Store Digits (Lab 4, Q5): https://cs61a.org/fa26/labs/lab04/
# Implement store_digits, which takes a non-negative integer n and returns a
# linked list of its digits, in the same order as they appear in n. Zeros
# inside the number are digits too: 20105 gives (2 0 1 0 5).
# String operations such as str and reversed may not be used (the last doctest
# checks this).
# Hint:
# n % 10 is the last digit, which belongs at the end of the list. Building the
# list from the end, one digit at a time, keeps the order right.
def store_digits(n: int) -> LinkedList[int]:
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
    result = ()
    while n >= 10:
        result = Link(n % 10, result)
        n //= 10
    return Link(n, result)


# Interleave (Homework 4, Q2): https://cs61a.org/fa26/hw/hw04/
# Implement interleave, which takes two linked lists s and t and returns a new
# linked list whose elements alternate between them: the first element of s,
# then the first element of t, then the second element of s, and so on. When
# one list runs out, the rest of the other list follows.
# Do not use mutation such as s.rest = ...; the inputs must not change.
def interleave[T](s: LinkedList[T], t: LinkedList[T]) -> LinkedList[T]:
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
    if s == ():
        return t
    return Link(s.first, interleave(t, s.rest))


# Maximum Path Sum (Homework 4, Q5): https://cs61a.org/fa26/hw/hw04/
# Implement max_path_sum, which takes a tree t whose labels are integers and
# returns the largest sum of labels along a path that starts at the root. A
# path goes from a node to one of its branches at each step, and it may stop
# at any node, including the root itself.
# For example, in Tree(-3, [Tree(-1), Tree(-2, [Tree(8)])]) the best path is
# -3, -2, 8 with sum 3; in Tree(-3, [Tree(-1), Tree(-2)]) it is the root
# alone, with sum -3.
def max_path_sum(t: Tree[int]) -> int:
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
    best_below = max([0] + [max_path_sum(b) for b in t.branches])
    return t.label + best_below


# Pruning Leaves (Lab 5, Q3): https://cs61a.org/fa26/labs/lab05/
# Implement prune_leaves, which takes a tree t and a tuple of values vals. It
# returns a version of t with every leaf whose label is in vals removed. A
# node that is not a leaf stays even if its label is in vals. If every node is
# removed, return None.
# A node can become a leaf when its branches are pruned; the second example
# shows such a node, 6, being removed in turn.
# Hint:
# Handle the leaf case first, then prune each branch and keep the branches
# that are not None. Tree(t.label, t.branches) builds a tree like t.
def prune_leaves[T](t: Tree[T], vals: tuple[T, ...]) -> Tree[T] | None:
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
    if t.is_leaf():
        if t.label in vals:
            return None
        return Tree(t.label)
    kept = [prune_leaves(b, vals) for b in t.branches]
    return Tree(t.label, [b for b in kept if b is not None])


# Only Paths (Discussion 5, Q4): https://cs61a.org/fa26/discussions/disc05/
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
    if t.is_leaf() and t.label == n:
        return t
    new_branches = [only_paths(b, n - t.label) for b in t.branches]
    if any(new_branches):
        return Tree(t.label, [b for b in new_branches if b is not None])


# Deep Map (Homework 5, Q1): https://cs61a.org/fa26/hw/hw05/
# A nested list of numbers is a list whose elements are numbers or nested
# lists of numbers; for example [1, [2, [3]], 4], [1, 2, 3] and [[1, 2], [],
# [3, 4]].
# Implement deep_map, which takes a one-argument function f and a nested list
# of numbers s, and replaces each number x in s with f(x). It mutates s and
# returns None; it does not create any new lists (the doctests check that the
# inner lists are the same objects afterward).
# Hint:
# Use type(a) == list to tell lists from numbers. Loop over the indices of s:
# recurse into a list, and assign s[i] = f(s[i]) for a number.
def deep_map(f, s: list) -> None:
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
    for i in range(len(s)):
        if type(s[i]) == list:
            deep_map(f, s[i])
        else:
            s[i] = f(s[i])


# Adder (Homework 5, Q3): https://cs61a.org/fa26/hw/hw05/
# Implement adder, which takes two lists of digits x and y, each representing
# a positive number (most significant digit first). It mutates x to hold the
# digits of the sum of the two numbers and returns x. The list y must not
# change.
# For example, if a = [3, 4, 5], then adder(a, [5, 5]) returns [4, 0, 0],
# because 345 + 55 = 400, and a is now [4, 0, 0]. The sum can have more digits
# than either number.
# Hint:
# - Insert zeros at the front of x until it is at least as long as y.
# - Add digits from right to left, carrying 1 into the next position when a
#   digit sum is 10 or more.
def adder(x: list[int], y: list[int]) -> list[int]:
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
    while len(x) < len(y):
        x.insert(0, 0)
    carry = 0
    for i in range(1, len(x) + 1):
        digit = x[-i] + carry
        if i <= len(y):
            digit += y[-i]
        x[-i], carry = digit % 10, digit // 10
    if carry:
        x.insert(0, carry)
    return x


# Insert Items (Lab 6, Q2): https://cs61a.org/fa26/labs/lab06/
# Implement insert_items, which takes a list s and two values before and
# after. It inserts after into s just after each element equal to before, and
# returns s. It mutates s and creates no new lists.
# When before and after are equal, a careless loop keeps finding the value it
# just inserted and never ends; if the tests run for more than a few seconds,
# check for this.
def insert_items(s: list[int], before: int, after: int) -> list[int]:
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
    i = 0
    while i < len(s):
        if s[i] == before:
            s.insert(i + 1, after)
            i += 1
        i += 1
    return s


# Smart Fridge (Discussion 6, Q1): https://cs61a.org/fa26/discussions/disc06/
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
        self.items[item] = self.items.get(item, 0) + quantity
        return f'I now have {self.items[item]} {item}'

    def use_item(self, item: str, quantity: float) -> str:
        self.items[item] = max(0, self.items[item] - quantity)
        if self.items[item] == 0:
            return f'Oh no, we need more {item}!'
        return f'I have {self.items[item]} {item} left'


# Vending Machine (Lab 6, Q5): https://cs61a.org/fa26/labs/lab06/
# Complete the VendingMachine class. A vending machine sells one product at
# one price and starts with no stock and a balance of $0.
# - restock(n) adds n to the stock and reports the new stock.
# - add_funds(n) adds n to the balance and reports it; if the machine has no
#   stock, it returns the money instead.
# - vend() asks for a restock if there is no stock, asks for the missing
#   amount if the balance is too low, and otherwise dispenses the product,
#   giving change when the balance is more than the price.
# Each method returns a string; the doctest shows them exactly.
class VendingMachine:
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
        self.product = product
        self.price = price
        self.stock = 0
        self.balance = 0

    def restock(self, n):
        """Add n to the stock and return a message about the updated stock level.

        E.g., Current candy stock: 3
        """
        self.stock += n
        return f'Current {self.product} stock: {self.stock}'

    def add_funds(self, n):
        """If the machine is out of stock, return a message informing the user to restock
        (and return their n dollars).

        E.g., Nothing left to vend. Please restock. Here is your $4.

        Otherwise, add n to the balance and return a message about the updated balance.

        E.g., Current balance: $4
        """
        if self.stock == 0:
            return f'Nothing left to vend. Please restock. Here is your ${n}.'
        self.balance += n
        return f'Current balance: ${self.balance}'

    def vend(self):
        """Dispense the product if there is sufficient stock and funds and
        return a message. Update the stock and balance accordingly.

        E.g., Here is your candy and $2 change.

        If not, return a message suggesting how to correct the problem.

        E.g., Nothing left to vend. Please restock.
              Please add $3 more funds.
        """
        if self.stock == 0:
            return 'Nothing left to vend. Please restock.'
        difference = self.price - self.balance
        if difference > 0:
            return f'Please add ${difference} more funds.'
        message = f'Here is your {self.product}'
        if difference != 0:
            message += f' and ${-difference} change'
        self.balance = 0
        self.stock -= 1
        return message + '.'


# Counter (Discussion 6, Q4): https://cs61a.org/fa26/discussions/disc06/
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
        self.count = 0

    def inc(self):
        self.count += 1
        if self.parent is not None:
            self.parent.inc()

    def spawn(self):
        return Counter(self)


# Repeated (Lab 7, Q3): https://cs61a.org/fa26/labs/lab07/
# Implement repeated, which takes an iterator t and an integer k greater than
# 1. It returns the first value in t that appears k times in a row. Such a
# value is guaranteed to exist.
# Call next on t only as many times as needed: calling it past the answer can
# raise StopIteration, and a later call to repeated on the same iterator
# continues from where this one stopped.
def repeated(t: Iterator[int], k: int) -> int:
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
    count, last = 0, None
    while True:
        x = next(t)
        if x == last:
            count += 1
        else:
            last, count = x, 1
        if count == k:
            return x


# Merge (Lab 7, Q5): https://cs61a.org/fa26/labs/lab07/
# An infinite iterator never stops producing values; sequence(start, step) in
# the doctest is one.
# Implement the generator function merge, which takes two infinite iterators a
# and b, each strictly increasing (so neither has duplicates). It yields every
# value that appears in either one, in increasing order, with no value yielded
# twice.
# Hint:
# Keep the current value of each iterator. On each pass of the loop, yield the
# smaller one and advance its iterator; if the two are equal, yield it once
# and advance both. If a test times out, check that every pass advances at
# least one iterator.
def sequence(start, step):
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
            yield next_a
            next_a, next_b = next(a), next(b)
        elif next_a < next_b:
            yield next_a
            next_a = next(a)
        else:
            yield next_b
            next_b = next(b)


# Yield Paths (Discussion 7, Q3): https://cs61a.org/fa26/discussions/disc07/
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
    if t.label == value:
        yield [t.label]
    for b in t.branches:
        for path in yield_paths(b, value):
            yield [t.label] + path


# Stair Ways (Discussion 7, Q4): https://cs61a.org/fa26/discussions/disc07/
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
    if n == 0:
        yield []
    elif n == 1:
        yield [1]
    else:
        for way in stair_ways(n - 1):
            yield way + [1]
        for way in stair_ways(n - 2):
            yield way + [2]
