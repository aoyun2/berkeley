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

    def test_e3_weave(self):
        a, b = list_to_link([1, 2]), list_to_link([1, 3, 4])
        out = final_py.weave(a, b)
        self.assertEqual(link_to_list(out), [1, 1, 2, 3, 4])
        self.assertEqual(link_to_list(a), [1, 2])
        self.assertEqual(link_to_list(b), [1, 3, 4])
        self.assertTrue(set(link_nodes(out)).isdisjoint(link_nodes(a) + link_nodes(b)))
        self.assertIs(final_py.weave(Link.empty, Link.empty), Link.empty)
        self.assertEqual(link_to_list(final_py.weave(Link.empty, a)), [1, 2])


    def test_e4_keep_paths(self):
        left, right = Tree(-6), Tree(4)
        src = Tree(5, [left, right])
        out = final_py.keep_paths(src, 9)
        self.assertEqual([b.label for b in out.branches], [4])
        self.assertIsNot(out.branches[0], right)
        self.assertEqual(src.branches, [left, right])
        self.assertIsNone(final_py.keep_paths(Tree(20, [Tree(-20)]), 10))
        self.assertIsNone(final_py.keep_paths(src, 10))
        self.assertEqual(final_py.keep_paths(Tree(-2), -2).label, -2)


    def test_e5_leaf_labels(self):
        tail = Tree(3)
        it = final_py.leaf_labels(Tree(0, [Tree(1), Tree(9, [Tree(2), tail])]))
        self.assertIs(iter(it), it)
        self.assertEqual(next(it), 1)
        tail.label = 7
        self.assertEqual(list(it), [2, 7])
        self.assertEqual(list(it), [])
        self.assertEqual(list(final_py.leaf_labels(Tree(8))), [8])


    def test_e6_counted_cache(self):
        seen = []
        def double(x):
            seen.append(x)
            return 2 * x
        run, stats = final_py.counted_cache(double)
        self.assertEqual(stats(), (0, 0, 0))
        self.assertEqual([run(x) for x in [0, 2, 0, 2, 3]], [0, 4, 0, 4, 6])
        self.assertEqual(seen, [0, 2, 3])
        self.assertEqual(stats(), (5, 3, 2))
        other, info = final_py.counted_cache(double)
        self.assertEqual(other(2), 4)
        self.assertEqual(info(), (1, 1, 0))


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
