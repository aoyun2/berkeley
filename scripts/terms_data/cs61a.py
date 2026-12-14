"""CS 61A terms. Entries with no source packet are terms from weeks with no handout."""
from terms_core import Term

TITLE = "Definitions"
UNDATED = {"final-review": "zzzz"}
LA_ONLY = set()
LA_ONLY_UNTIL = None

F='2026-08-24-functions'; H='2026-08-31-control-higher-order'; L='2026-09-07-lambda-midterm1-review'; RC='2026-09-14-recursion'; SQ='2026-09-21-sequences-containers-objects'; LT='2026-09-28-linked-lists-trees'; MC='2026-10-05-problem-solving-mutation-classes'; II='2026-10-12-attributes-inheritance-iterators'; GE='2026-10-19-generators-efficiency-objects'; S='2026-11-16-tables-sql-aggregation'; T='2026-11-23-software-testing'

TERMS = [
    Term(pattern='call expressions?|\\boperands?\\b', name='Call expression', slug='call-expression', source=F, anchor='A \\vocab{call expression} has the form',
         text='in \\cd{f(a, b)}, Python evaluates the operator \\cd{f} and the operands \\cd{a}, \\cd{b} (left to right), then applies the function to the resulting argument values.'),
    Term(pattern='\\bframes?\\b|environments?\\b', name='Frame, environment', slug='frame', source=F, anchor='A \\vocab{frame} holds bindings',
         text='a frame binds names to values; an environment is a sequence of frames (a local frame, its parent, \\dots, up to the global frame), and a name is looked up in the first frame that binds it.'),
    Term(pattern='formal parameters?|\\bparameters?\\b', name='Formal parameter', slug='formal-parameter', source=F, anchor='is the \\vocab{formal parameter}',
         text='a name in a \\cd{def} header (or after \\cd{lambda}) that is bound to the corresponding argument when the function is called.'),
    Term(pattern='\\bpure functions?|non-pure|side effects?', name='Pure function, side effect', slug='pure-function', source=F, anchor='A \\vocab{pure function} only returns',
         text='a pure function only returns a value; a non-pure function also has a side effect, a change visible outside the call such as printing or mutating an object.'),
    Term(pattern='higher-order', name='Higher-order function', slug='higher-order', source=H, anchor='A \\vocab{higher-order function} takes',
         text='a function that takes a function as an argument or returns a function.'),
    Term(pattern='\\b(true|false) values?\\b|truthy|falsy', name='True and false values', slug=None, source=None, anchor=None,
         text='in a condition, \\cd{False}, \\cd{0}, \\cd{None}, empty strings and empty containers count as false values; every other value is a true value.'),
    Term(pattern='lambda expressions?|\\blambdas?\\b', name='Lambda expression', slug='lambda', source=L, anchor='is a \\vocab{lambda expression}',
         text='\\cd{lambda x: expr} evaluates to an unnamed function of \\cd{x} whose body is the single expression \\cd{expr}.'),
    Term(pattern='\\bcurr(y|ied|ying)', name='Currying', slug='curry', source=L, anchor='\\vocab{Currying} converts a function',
         text='turning a function of several arguments into a chain of one-argument functions, so \\cd{f(x, y)} becomes \\cd{curry(f)(x)(y)}.'),
    Term(pattern='\\brecursi(ve|on)\\b|base cases?|recursive calls?', name='Recursive function, base case', slug='recursive', source=RC, anchor='A function is \\vocab{recursive} if its body calls',
         text='a function is recursive if its body calls itself; a base case is an input simple enough to answer without a recursive call.'),
    Term(pattern='tree recursi|mutual(ly)? recursi', name='Tree and mutual recursion', slug='tree-recursive', source=RC, anchor='A function is \\vocab{tree recursive} if',
         text='a call that makes more than one recursive call is tree recursive; two functions that call each other are mutually recursive.'),
    Term(pattern='\\blists?\\b(?! of)|list comprehensions?|\\bslic(e|es|ing)\\b', name='List', slug='list', source=SQ, anchor='\\vocab{list}',
         text='an ordered, mutable sequence \\cd{[a, b, c]}; \\cd{s[i]} indexes from $0$, \\cd{s[i:j]} is the slice of elements $i,\\dots,j-1$ (a new list), and \\cd{[f(x) for x in s if c(x)]} is a list comprehension.'),
    Term(pattern='\\btuples?\\b', name='Tuple', slug='tuple', source=SQ, anchor='\\vocab{tuple}',
         text='an ordered, immutable sequence \\cd{(a, b)}.'),
    Term(pattern='dictionar(y|ies)|\\bdicts?\\b', name='Dictionary', slug='dictionary', source=SQ, anchor='\\vocab{dictionary}',
         text='a mutable mapping \\cd{\\{key: value\\}} from distinct keys to values; \\cd{d[k]} looks up the value for key \\cd{k}.'),
    Term(pattern='\\b(im)?mutable\\b|\\bmutat(e|ed|es|ing|ion)\\b', name='Mutable, mutation', slug='mutable', source=MC, anchor='Lists and dictionaries are \\vocab{mutable}',
         text='a mutable object (a list, a dictionary, an instance) can be changed in place, and every name bound to it refers to the changed object; an immutable object (a number, a string, a tuple) cannot.'),
    Term(pattern='\\biterators?\\b|\\biterables?\\b|\\bgenerators?\\b|\\byield\\b', name='Iterator, generator', slug='iterator', source=II, anchor='An \\vocab{iterable} is any',
         text='an iterator produces values one at a time with \\cd{next}; a generator function contains \\cd{yield} and returns an iterator that runs the body up to each \\cd{yield}.'),
    Term(pattern='\\bclass\\b(?! of)|\\bclasses\\b|\\binstances?\\b|\\battributes?\\b|\\\\cd\\{self', name='Class, instance, attribute, method', slug='class', source=MC, anchor='A \\vocab{class} describes',
         text='a class describes a kind of object; calling it creates an instance; attributes are names bound inside an object (\\cd{obj.name}), and a method is a function attribute of the class that receives the instance as \\cd{self}.'),
    Term(pattern='inherit|subclass|base class', name='Inheritance', slug='inheritance', source=II, anchor='via \\vocab{inheritance}',
         text='\\cd{class B(A)} makes \\cd{B} a subclass of \\cd{A}, so attribute lookup on a \\cd{B} instance checks the instance, then \\cd{B}, then \\cd{A}.'),
    Term(pattern='\\bnonlocal\\b', name='nonlocal', slug='nonlocal', source=MC, anchor='declare \\vocab{nonlocal}',
         text='the statement \\cd{nonlocal x} makes assignments to \\cd{x} inside a function rebind \\cd{x} in the nearest enclosing function frame that binds it, instead of creating a local name.'),
    Term(pattern='linked lists?|\\\\cd\\{Link', name='Linked list', slug='linked-list', source=LT, anchor='\\vocab{linked list}',
         text='a \\cd{Link} has a \\cd{first} element and a \\cd{rest}, which is another \\cd{Link} or \\cd{Link.empty}.'),
    Term(pattern='\\\\cd\\{Tree|\\\\cd\\{tree\\(|\\\\cd\\{(label|branches|is_leaf)|\\bleaf\\b', name='Tree', slug='tree', source=LT, anchor='\\vocab{tree}',
         text='a tree has a label and a list of branches, each itself a tree; a leaf is a tree with no branches.'),
    Term(pattern='order of growth|\\\\Theta|efficien', name='Order of growth', slug='order-of-growth', source=GE, anchor='\\vocab{order of growth}',
         text='$\\Theta(f(n))$ describes how the time or space a process uses grows with input size $n$, ignoring constant factors.'),
    Term(pattern='memoiz', name='Memoization', slug='memoization', source=GE, anchor='\\vocab{Memoization}',
         text='storing the result of each call in a dictionary keyed by its arguments, so repeated calls return the stored value instead of recomputing it.'),
    Term(pattern='\\btables?\\b|\\brows?\\b|\\bcolumns?\\b', name='Table, row, column', slug='tables', source=S, anchor='A relational database stores \\vocab{tables}',
         text='a table has named columns, and each row holds one value per column.'),
    Term(pattern='aggregat', name='Aggregate function', slug='aggregate', source=S, anchor='An \\vocab{aggregate function} combines',
         text='\\cd{MAX}, \\cd{MIN}, \\cd{SUM}, \\cd{AVG} or \\cd{COUNT}, which combine the values of many rows (of each group, under \\cd{GROUP BY}) into one.'),
    Term(pattern='regression tests?', name='Regression test', slug='regression-test', source=T, anchor='A \\vocab{regression test} encodes',
         text='a test written from a bug report before the fix, so the bug cannot return unnoticed.'),
    Term(pattern='doctests?|docstrings?', name='Docstring, doctest', slug='doctest', source=F, anchor='Read the signature and the \\vocab{docstring}',
         text='a docstring is the string describing a function at the start of its body; the~\\cd{>{}>{}>}~examples in it are doctests, run by \\cd{python3 -m doctest}.'),
]
