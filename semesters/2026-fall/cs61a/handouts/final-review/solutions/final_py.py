class Link:
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest


class Tree:
    def __init__(self, label, branches=()):
        self.label = label
        self.branches = list(branches)

    def is_leaf(self):
        return not self.branches



# E1
def make_rate_limiter(limit, window):
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if not isinstance(window, int) or isinstance(window, bool) or window < 1:
        raise ValueError("window must be a positive integer")
    accepted = []

    def allow(timestamp):
        cutoff = timestamp - window
        accepted[:] = [t for t in accepted if t > cutoff]
        if len(accepted) < limit:
            accepted.append(timestamp)
            return True
        return False

    return allow


# E2
def count_constrained_ways(n, steps):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")
    step_list = list(steps)
    if not step_list or any(
        not isinstance(s, int) or isinstance(s, bool) or s <= 0 for s in step_list
    ):
        raise ValueError("steps must be non-empty positive integers")
    distinct_steps = tuple(dict.fromkeys(step_list))
    memo = {}

    def helper(rem, last_step):
        if rem == 0:
            return 1
        if rem < 0:
            return 0
        key = (rem, last_step)
        if key not in memo:
            total = 0
            for s in distinct_steps:
                if s != last_step:
                    total += helper(rem - s, s)
            memo[key] = total
        return memo[key]

    return helper(n, None)


# E3
def weave(a, b):
    if a is Link.empty:
        if b is Link.empty:
            return Link.empty
        return Link(b.first, weave(b.rest, Link.empty))
    return Link(a.first, weave(b, a.rest))


# E4
def keep_paths(t, threshold):
    if t.is_leaf():
        return Tree(t.label) if t.label >= threshold else None
    kept = []
    for branch in t.branches:
        copy = keep_paths(branch, threshold - t.label)
        if copy is not None:
            kept.append(copy)
    return Tree(t.label, kept) if kept else None


# E5
def leaf_labels(t):
    if t.is_leaf():
        yield t.label
    else:
        for branch in t.branches:
            yield from leaf_labels(branch)


# E6
def counted_cache(f):
    cache = {}
    counts = [0, 0]
    def run(x):
        counts[0] += 1
        if x not in cache:
            counts[1] += 1
            cache[x] = f(x)
        return cache[x]
    def stats():
        calls, misses = counts
        return calls, misses, calls - misses
    return run, stats


# E7
class Account:
    min_balance = 0

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self._transactions = []
        self.init_order = ["Account"]

    def deposit(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount
        self._transactions.append(("deposit", amount))
        return self.balance

    def withdraw(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if self.balance - amount < self.min_balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        self._transactions.append(("withdraw", amount))
        return self.balance

    @property
    def deposits(self):
        for kind, amt in self._transactions:
            if kind == "deposit":
                yield amt


class AuditedMixin(Account):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.audit_log = []
        self.init_order.append("AuditedMixin")

    def deposit(self, amount):
        new_bal = super().deposit(amount)
        self.audit_log.append(("deposit", amount, new_bal))
        return new_bal

    def withdraw(self, amount):
        new_bal = super().withdraw(amount)
        self.audit_log.append(("withdraw", amount, new_bal))
        return new_bal


class FeeMixin(Account):
    withdraw_fee = 2

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.total_fees = 0
        self.init_order.append("FeeMixin")

    def withdraw(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("withdraw amount must be positive")
        new_bal = super().withdraw(amount + self.withdraw_fee)
        self.total_fees += self.withdraw_fee
        return new_bal


class CheckingAccount(AuditedMixin, FeeMixin):
    withdraw_fee = 1
    min_balance = 10

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.init_order.append("CheckingAccount")


class TransactionFilter:
    def __init__(self, transactions, pred):
        self._it = iter(transactions)
        self.pred = pred

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            item = next(self._it)
            if self.pred(item):
                return item


# E8
def tree_to_path_links(t):
    if t.is_leaf():
        return [Link(t.label)]
    paths = []
    for b in t.branches:
        for tail_link in tree_to_path_links(b):
            paths.append(Link(t.label, tail_link))
    return paths


def make_dag_counter(adj):
    memo = {}
    stats = {"calls": 0, "misses": 0}

    def count_paths(start, target):
        def helper(node):
            stats["calls"] += 1
            key = (node, target)
            if key in memo:
                return memo[key]
            stats["misses"] += 1
            if node == target:
                ans = 1
            else:
                ans = 0
                for nxt in adj.get(node, ()):
                    ans += helper(nxt)
            memo[key] = ans
            return ans

        return helper(start)

    def get_stats():
        return dict(stats)

    return count_paths, get_stats
