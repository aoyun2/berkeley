"""Unit tests for CS 61A Final Review Python exercises (E1-E8).

Run offline:
    python -m unittest -v
Test solutions:
    FINAL_PY_DIR=../solutions python -m unittest -v
"""
import os
import sys
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.abspath(os.environ.get("FINAL_PY_DIR", HERE))
if TARGET_DIR not in sys.path:
    sys.path.insert(0, TARGET_DIR)

import final_py  # noqa: E402

Link = final_py.Link
Tree = final_py.Tree


def link_to_list(s):
    out = []
    while s is not Link.empty:
        out.append(s.first)
        s = s.rest
    return out


def list_to_link(items):
    s = Link.empty
    for x in reversed(items):
        s = Link(x, s)
    return s


def link_nodes(s):
    nodes = []
    while s is not Link.empty:
        nodes.append(s)
        s = s.rest
    return nodes


class TestFinalPy(unittest.TestCase):
    def test_e1_rate_limiter(self):
        allow = final_py.make_rate_limiter(2, 10)
        self.assertTrue(allow(0))
        self.assertTrue(allow(5))
        self.assertFalse(allow(9))   # rejected call must not be recorded
        self.assertTrue(allow(10))   # t=0 expired since 0 <= 10 - 10
        self.assertFalse(allow(14))  # t=5 and t=10 are active
        self.assertTrue(allow(15))   # t=5 expired

        # Independent closure state
        other = final_py.make_rate_limiter(1, 5)
        self.assertTrue(other(9))
        self.assertFalse(other(10))

        for bad in ((0, 5), (2, 0), (True, 5), (2, False)):
            with self.assertRaises(ValueError):
                final_py.make_rate_limiter(*bad)

    def test_e2_count_constrained_ways(self):
        self.assertEqual(final_py.count_constrained_ways(0, (1, 2)), 1)
        self.assertEqual(final_py.count_constrained_ways(3, (1, 2)), 2)
        self.assertEqual(final_py.count_constrained_ways(4, (1, 2)), 1)
        self.assertEqual(final_py.count_constrained_ways(5, (1, 2, 3)), 4)
        # Changed input + memoization performance check (exponential without memo)
        val = final_py.count_constrained_ways(40, (1, 2, 3))
        self.assertEqual(val, 1100098)

        with self.assertRaises(ValueError):
            final_py.count_constrained_ways(-1, (1, 2))
        with self.assertRaises(ValueError):
            final_py.count_constrained_ways(3, ())

    def test_e3_interleave_dedup(self):
        a = list_to_link([1, 2, 3, 2, 5])
        b = list_to_link([2, 4, 3, 6])
        orig_ids = {id(n) for n in link_nodes(a) + link_nodes(b)}

        orig_init = Link.__init__
        allocs = 0

        def guarded_init(self_obj, *args, **kwargs):
            nonlocal allocs
            allocs += 1
            return orig_init(self_obj, *args, **kwargs)

        Link.__init__ = guarded_init
        try:
            merged = final_py.interleave_dedup(a, b)
        finally:
            Link.__init__ = orig_init

        self.assertEqual(allocs, 0, "interleave_dedup must mutate links in place without creating new Link nodes")
        self.assertEqual(link_to_list(merged), [1, 2, 3, 4, 5, 6])
        self.assertTrue({id(n) for n in link_nodes(merged)} <= orig_ids)

        # Edge cases: empty and all-duplicate inputs
        self.assertIs(final_py.interleave_dedup(Link.empty, Link.empty), Link.empty)
        only_b = list_to_link([7, 7, 8])
        self.assertEqual(link_to_list(final_py.interleave_dedup(Link.empty, only_b)), [7, 8])

    def test_e4_tree_prune_and_fold(self):
        t = Tree(5, [
            Tree(2, [Tree(1), Tree(4)]),
            Tree(10, [Tree(-3), Tree(6)]),
            Tree(1, [Tree(2)]),
        ])
        self.assertEqual(final_py.root_to_leaf_sums(t), [8, 11, 12, 21, 8])
        survived = final_py.prune_paths(t, 11)
        self.assertTrue(survived)
        # Branch 1 -> 2 (sum 8) pruned; leaf 1 inside branch 2 pruned (sum 8);
        # branch 10 -> -3 (sum 12 >= 11) and 10 -> 6 (sum 21 >= 11) survive.
        self.assertEqual(final_py.root_to_leaf_sums(t), [11, 12, 21])
        self.assertEqual([b.label for b in t.branches], [2, 10])

        # Non-leaf whose branches all fail must return False (not become a valid leaf!)
        trap = Tree(100, [Tree(-95)])
        self.assertFalse(final_py.prune_paths(trap, 20))
        self.assertEqual(trap.branches, [])

    def test_e5_oop_stream_and_merge(self):
        def naturals(start=0):
            n = start
            while True:
                yield n
                n += 1

        fs = final_py.FilteredStream(naturals(1), lambda x: x % 2 == 0)
        self.assertIsInstance(fs, final_py.Stream)
        self.assertTrue(fs.has_next())
        self.assertEqual(fs.peek(), 2)
        self.assertEqual(fs.peek(), 2)
        self.assertEqual(fs.take(4), [2, 4, 6, 8])
        self.assertEqual(next(fs), 10)

        # Exhausted stream raises StopIteration on peek/next
        empty_s = final_py.FilteredStream([1, 3, 5], lambda x: x % 2 == 0)
        self.assertFalse(empty_s.has_next())
        with self.assertRaises(StopIteration):
            empty_s.peek()

        # Lazy merge of infinite and finite sorted streams
        m3 = (3 * k for k in naturals(1))
        m5 = (5 * k for k in naturals(1))
        merged = final_py.merge_unique_sorted(m3, m5, [3, 4, 15])
        self.assertIsInstance(merged, types.GeneratorType)
        first_eight = [next(merged) for _ in range(8)]
        self.assertEqual(first_eight, [3, 4, 5, 6, 9, 10, 12, 15])

        # Finite empty merge
        self.assertEqual(list(final_py.merge_unique_sorted([], [2, 2, 5])), [2, 5])

    def test_e6_profiler_and_transfer(self):
        profile, stats = final_py.make_profiler()

        @profile
        def tri(n):
            if n <= 0:
                return 0
            return n + tri(n - 1)

        self.assertEqual(tri.__name__, "tri")
        self.assertEqual(tri(2), 3)
        self.assertEqual(stats["calls"], 3)
        self.assertEqual(stats["errors"], 0)
        self.assertEqual(stats["max_depth"], 3)
        self.assertEqual(
            stats["events"],
            [
                ("enter", 0, "tri", (2,)),
                ("enter", 1, "tri", (1,)),
                ("enter", 2, "tri", (0,)),
                ("exit", 2, "tri", 0),
                ("exit", 1, "tri", 1),
                ("exit", 0, "tri", 3),
            ],
        )

        @profile
        def explode(k):
            if k == 0:
                raise ZeroDivisionError("boom")
            return explode(k - 1)

        with self.assertRaises(ZeroDivisionError):
            explode(2)

        self.assertEqual(stats["errors"], 3)
        self.assertEqual(
            final_py.deepest_error_call(stats["events"]),
            (2, "explode", "ZeroDivisionError"),
        )
        # Depth must reset cleanly to 0 after exception unwinding
        self.assertEqual(tri(0), 0)
        self.assertEqual(stats["events"][-2:], [("enter", 0, "tri", (0,)), ("exit", 0, "tri", 0)])
        self.assertIsNone(final_py.deepest_error_call([("enter", 0, "tri", (0,)), ("exit", 0, "tri", 0)]))

    def test_e7_diamond_mro_and_lazy_tx(self):
        self.assertEqual(
            final_py.CheckingAccount.__mro__,
            (
                final_py.CheckingAccount,
                final_py.AuditedMixin,
                final_py.FeeMixin,
                final_py.Account,
                object,
            ),
        )
        acct = final_py.CheckingAccount("Ada", 100)
        self.assertEqual(
            acct.init_order,
            ["Account", "FeeMixin", "AuditedMixin", "CheckingAccount"],
        )
        self.assertEqual(acct.deposit(25), 125)
        # CheckingAccount.withdraw_fee is 1, so withdraw(20) deducts 21 -> 104
        self.assertEqual(acct.withdraw(20), 104)
        self.assertEqual(acct.total_fees, 1)
        self.assertEqual(
            acct.audit_log,
            [("deposit", 25, 125), ("withdraw", 20, 104)],
        )

        # Insufficient funds below min_balance = 10 must not record fee or audit entry
        with self.assertRaises(ValueError):
            acct.withdraw(94)  # 104 - (94 + 1) = 9 < 10
        self.assertEqual(acct.balance, 104)
        self.assertEqual(acct.total_fees, 1)
        self.assertEqual(len(acct.audit_log), 2)

        with self.assertRaises(ValueError):
            acct.deposit(0)
        with self.assertRaises(ValueError):
            acct.withdraw(False)

        # Lazy generator property
        dep_gen = acct.deposits
        self.assertIsInstance(dep_gen, types.GeneratorType)
        self.assertEqual(next(dep_gen), 25)
        acct.deposit(50)
        self.assertEqual(next(dep_gen), 50)
        with self.assertRaises(StopIteration):
            next(dep_gen)

        # Custom iterator TransactionFilter
        big_tx = final_py.TransactionFilter(acct._transactions, lambda tx: tx[1] >= 25)
        self.assertEqual(iter(big_tx), big_tx)
        self.assertEqual(list(big_tx), [("deposit", 25), ("deposit", 50)])
        self.assertEqual(list(big_tx), [])

    def test_e8_boss_tree_link_dag(self):
        t = Tree(1, [Tree(2), Tree(3, [Tree(4), Tree(5)]), Tree(6)])
        paths = final_py.tree_to_path_links(t)
        self.assertEqual(
            [link_to_list(p) for p in paths],
            [[1, 2], [1, 3, 4], [1, 3, 5], [1, 6]],
        )
        self.assertEqual([link_to_list(p) for p in final_py.tree_to_path_links(Tree(9))], [[9]])

        # In-place Link partition with 0 new Link allocations
        s = list_to_link([4, 1, 7, 2, 9, 3])
        orig_ids = {id(n) for n in link_nodes(s)}
        orig_init = Link.__init__
        allocs = 0

        def guarded_init(self_obj, *args, **kwargs):
            nonlocal allocs
            allocs += 1
            return orig_init(self_obj, *args, **kwargs)

        Link.__init__ = guarded_init
        try:
            yes_l, no_l = final_py.partition_link(s, lambda x: x % 2 == 1)
        finally:
            Link.__init__ = orig_init

        self.assertEqual(allocs, 0, "partition_link must rewire pointers in place without allocating new Link nodes")
        self.assertEqual(link_to_list(yes_l), [1, 7, 9, 3])
        self.assertEqual(link_to_list(no_l), [4, 2])
        self.assertEqual({id(n) for n in link_nodes(yes_l) + link_nodes(no_l)}, orig_ids)
        self.assertEqual(final_py.partition_link(Link.empty, lambda x: True), (Link.empty, Link.empty))

        # Memoized DAG path counter on a 25-layer diamond DAG (2^25 paths)
        adj = {}
        for i in range(25):
            base = f"N{i}"
            a = f"A{i}"
            b = f"B{i}"
            nxt = f"N{i + 1}"
            adj[base] = (a, b)
            adj[a] = (nxt,)
            adj[b] = (nxt,)
        adj["N25"] = ()
        count_paths, get_stats = final_py.make_dag_counter(adj)
        self.assertEqual(count_paths("N0", "N25"), 2 ** 25)
        st1 = get_stats()
        self.assertEqual(st1["misses"], 76)  # 25*3 + 1 distinct nodes
        self.assertLess(st1["calls"], 200)
        # Second query with same target reuses cached subproblems
        self.assertEqual(count_paths("N20", "N25"), 2 ** 5)
        st2 = get_stats()
        self.assertEqual(st2["misses"], st1["misses"])
        # Querying a different target on the same counter must NOT collide in memo
        self.assertEqual(count_paths("N20", "N23"), 2 ** 3)
        self.assertEqual(count_paths("N20", "N20"), 1)


if __name__ == "__main__":
    unittest.main()
