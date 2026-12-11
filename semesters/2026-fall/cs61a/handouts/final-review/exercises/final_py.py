class Link:
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest


class Tree:
    def __init__(self, label, branches=()):
        self.label = label
        self.branches = list(branches)

def is_leaf(t):
    return not t.branches



# E1
def make_rate_limiter(limit, window):
    raise NotImplementedError("make_rate_limiter")


# E2
def count_constrained_ways(n, steps):
    raise NotImplementedError("count_constrained_ways")


# E3
def weave(a, b):
    raise NotImplementedError("weave")


# E4
def keep_paths(t, threshold):
    raise NotImplementedError("keep_paths")


# E5
def leaf_labels(t):
    raise NotImplementedError("leaf_labels")


# E6
def counted_cache(f):
    raise NotImplementedError("counted_cache")


# E7
class Account:
    min_balance = 0

    def __init__(self, owner, balance=0):
        raise NotImplementedError("TODO: implement Account")

    def deposit(self, amount):
        raise NotImplementedError("TODO: implement Account.deposit")

    def withdraw(self, amount):
        raise NotImplementedError("TODO: implement Account.withdraw")

    @property
    def deposits(self):
        raise NotImplementedError("TODO: implement Account.deposits")


class AuditedMixin(Account):
    def __init__(self, *args, **kwargs):
        raise NotImplementedError("TODO: implement AuditedMixin")

    def deposit(self, amount):
        raise NotImplementedError("TODO: implement AuditedMixin.deposit")

    def withdraw(self, amount):
        raise NotImplementedError("TODO: implement AuditedMixin.withdraw")


class FeeMixin(Account):
    withdraw_fee = 2

    def __init__(self, *args, **kwargs):
        raise NotImplementedError("TODO: implement FeeMixin")

    def withdraw(self, amount):
        raise NotImplementedError("TODO: implement FeeMixin.withdraw")


class CheckingAccount(AuditedMixin, FeeMixin):
    withdraw_fee = 1
    min_balance = 10

    def __init__(self, owner, balance=0):
        raise NotImplementedError("TODO: implement CheckingAccount")


class TransactionFilter:
    def __init__(self, transactions, pred):
        raise NotImplementedError("TODO: implement TransactionFilter")

    def __iter__(self):
        return self

    def __next__(self):
        raise NotImplementedError("TODO: implement TransactionFilter.__next__")


# E8
def tree_to_path_links(t):
    raise NotImplementedError("tree_to_path_links")


def make_dag_counter(adj):
    raise NotImplementedError("make_dag_counter")
