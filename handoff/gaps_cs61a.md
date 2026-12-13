# CS 61A Fall 2026: final-review completeness audit

Audited: `semesters/2026-fall/cs61a/handouts/final-review/handout.tex` (1141 lines) and `solutions.tex` (P1--P16).

Coverage sources read:
- Weekly handouts: `2026-08-24-functions`, `2026-08-31-control-higher-order`, `2026-09-07-lambda-midterm1-review`, `2026-09-14-recursion`, `2026-11-16-tables-sql-aggregation`, `2026-11-30-software-tracing-ethics` (memoization and call-counting parts only).
- `course-profile.md`.
- Real exams in `finals/`: `fa26-practice-final` (the course's own practice final), `fa24-final`, `sp25-final`, `fa23-final`, `sp24-final`, `sp16-final`, all with their solutions. Used for topic cross-checks only: `finals/cheat-sheet-guide`.

Scope rules applied:
- Cutoff: lecture 36 (Ed 1901). Weeks 14--15 testing, ethics, database design and search are excluded. The memoization and call-counting parts of week 15 are included, because the profile lists "exact call counts, memoization".
- Skipped for Fall 2026, from the audit files: sp16 Q1 (nonlocal WWPD), Q4(a,c), Q11 (streams), and any sp16 part that changes existing `Link` nodes; sp24 Q7 (Tree Swap, A+).
- No skip notes exist for fa23, fa24, sp25 or fa26. Their Link and Tree **mutation** questions are therefore in scope, even though the profile stresses non-mutating operations. Real exams take precedence.

Missing evidence: weeks 5--12 (mutation, OOP, iterators/generators, linked lists, trees, efficiency, Gleam, interpreters, browsers) have no weekly handout in this checkout. For those topics, the only sources are the exams and the cheat-sheet guide. Gaps in those topics are therefore measured against the exams.

Labels: **[M]** = the review has nothing on the item. **[P]** = the review covers it only in part. "Rev" cites the review's section or problem.

---

## 1. Missing or partial items, by topic

### A. Expressions, values and control (weeks 1--2)

**A1 [M] Arithmetic operators and their order of evaluation.**
- `/` always returns a float: `6 / 3 == 2.0`.
- `//` rounds down, toward $-\infty$: `-7 // 2 == -4`.
- `%` takes the sign of the divisor: `-7 % 2 == 1`. For a negative `n`, the digit rules need `abs`.
- `**` groups from the right and binds tighter than unary minus: `2 ** 3 ** 2 == 512`, `-2 ** 2 == -4`.
- A float operand makes `//` and `%` return a float: `7 // 2.0 == 3.0`.
- Dividing by zero raises `ZeroDivisionError`.

Source: 08-24 `fact-arith`, `fact-floor`, `fact-precedence`. Exam: sp25 Q1(a), `next(map(lambda x: 6 // (x - 2), range(5)))`, answer `-3`. The review has no arithmetic rules at all.

**A2 [M] What the interactive interpreter displays.**
- An expression's value is shown unless it is `None`.
- A string value is shown with quotes; `print` shows it without quotes.
- An assignment displays nothing.
- On an error, write `ERROR`, and keep all output printed before it.

Source: 08-24 `sec-print-none` and the WWPD how-to. Exams: every WWPD (fa26 Q1, fa24 Q1, sp25 Q1, sp24 Q1). The review traces `print` but never states these display rules.

**A3 [M] Multiple assignment evaluates the whole right side before binding any name.**
- `x, y = y, x` swaps the values.
- `pred, curr = curr, pred + curr` is not the same as two separate lines.

Source: 08-24 "Names for functions" and the multiple-assignment example; 08-31 `ex-fib`. Exams:
- fa26 Q6(a)(d): `s, t = s.rest, t.rest`.
- fa24 Q5(c)(h), with the hint "use multiple assignment".
- sp24 Q4(a): `s.rest, last.rest, result = ___`.
- sp16 Q2(c): `p, r, N = ...`.

**A4 [M] Precedence of boolean operators, and comparisons.**
- `not` binds tighter than `and`, which binds tighter than `or`. Comparisons bind tighter than all three.
- Trap: `x == 1 or 2` is always a true value.
- Chained comparisons: `1 < x < 5`. `True == 1`, and `(3 > 2) > 1` is `False`.
- `None == False` is `False`, even though `None` is a false value. So `if x == False:` and `if not x:` differ.

Source: 08-31 "Boolean operators" (caution) and "Conditional statements" (caution). Exam: sp25 Q3(a) offers `i == t or u` and `i == t and u` as distractors. fa26 Q7 relies on `if not self.group`.

**A5 [M] Conditional expressions.**
- `<a> if <c> else <b>` binds after every other operator: `1 + 2 if False else 3` is `3`.
- Chained form: `a if c1 else b if c2 else d`.
- Trap: `c and a or b` differs from `a if c else b` when `a` is a false value (`half(0)` gives `'odd'`).
- `bool(x)`.

Source: 08-31 caution; 09-07 "Conditional expressions and `bool`". The review states only that a conditional evaluates one branch.

**A6 [M] `while` loops and a method for writing them.** The review has no loop section. It is missing:
- The execution rule: the condition is checked before each pass only.
- The writing method: state what each name means, choose start values, decide `<` against `<=`, check the input for which the loop runs zero times.
- Trace tables.
- `return` inside a loop for "find the first".
- A "for every" check: return `False` inside the loop and `True` after it.
- The accumulator `largest = max(largest, x)`.
- The digit loop and its `n = 0` edge case.

Source: 08-31 `how-write-loop`, `how-trace-table`, `ex-digit-loop`; 09-07 `all_digits`, `nearest_prime`. Exams: fa24 Q3 `tens`, fa23 Q4(a) `longest_pairing`, sp24 Q2(a) `up`, fa26 Q3(a,b) `is_equation`/`tally`, sp16 Q5(c).

**A7 [M] `assert <cond>, <msg>` raises `AssertionError` when the condition is a false value.** Source: 08-31 `def-assert`. Exams: fa23 Q4(a) blank (a) sits inside an `assert`; sp24 Q3(a) blank (a) is an `assert` condition.

**A8 [M] Which error happens, and when.** Missing cases:
- `TypeError` for a wrong argument count: `g(1, 2)` stops before the body runs.
- `TypeError` for calling a non-function: `'int' object is not callable`.
- `TypeError` for `None + 1`.
- `NameError`.
- `RecursionError` after about 1000 open frames.
- `ZeroDivisionError`, `StopIteration`, `IndexError`, `ValueError` (from `sqrt(-4)`).

Source: 08-24 (`g(3)` example), 08-31, 09-07 caution, 09-14 `fact(-1)`. Exam: fa23 Q1(b) asks which error occurs (`NameError`, `TypeError` with wrong arg count, `TypeError` with wrong type, `RecursionError`, none). The review names only `UnboundLocalError` and `StopIteration`.

**A9 [M] A function value `f` against a call `f()`.**
- `summation(5, cube(2))` passes a number.
- `return adder(k)` raises `NameError` where `return adder` was meant.
- `self.say` without parentheses is a bound method, not the string.

Source: 08-31 (caution and summation example); 09-07 zero-argument functions. Exam: fa23 Q3(f), with options `self.say` / `self.say()` / `self.say(self)`.

### B. Environments, higher-order functions, lambda (weeks 2--3)

**B1 [P] Lambda details.** Rev §1.2 defines a lambda in one parenthetical sentence. It is missing:
- A lambda has no intrinsic name. It is drawn as `func λ(x) <line N> [parent=...]`, and its frame is labelled `λ <line N>`.
- The body is one expression with no `return`. `lambda x: return x` is a syntax error.
- An immediate call needs parentheses: `(lambda x: x * 2)(4)`. Without them, `lambda x: x * 2 (4)` ends up calling the integer 2 and raises `TypeError`.
- Rewriting between nested lambdas and nested `def`s.

Source: 09-07 `def-lambda`, `def-intrinsic-name`, "How to rewrite between lambda and def". Exams: the env-diagram blanks `f1: ___ [parent=___]` (fa24 Q2, sp25 Q2, sp16 Q3); fa26 Q1(a) `g = (lambda q: lambda r: q * r)(x)`.

**B2 [P] Frame labels and built-in calls.**
- A frame is labelled with the name in the `def` line even when the call uses another name (`sq = square; sq(4)` opens `f1: square`).
- Calls to built-ins and imported functions get no frame.

Source: 08-24 `how-env-diagram` steps 4 and 6, and the example "A function called through a second name". The review's how-to omits both.

**B3 [P] Names are looked up when the body runs.** Rev §1.2 shows this only for functions created in a loop. Missing:
- Rebinding a name in the closure's parent frame changes the result: `n = 1; f = lambda: n; n = 2` gives `f() == 2`.
- The five `make_adder` variants.
- Passing a value through a parameter freezes it: `(lambda q: ...)(x)`.

Source: 08-31 "Variations on make_adder"; 09-07 caution. Exam: fa26 Q1(a) `times(2, 3, 10)`: `f` reads `x` after `x = c`, while `g` froze `q = 3`.

**B4 [M] Currying toolkit.**
- `curry = lambda f: lambda x: lambda y: f(x, y)`
- `uncurry = lambda g: lambda x, y: g(x)(y)`
- `reverse = lambda f: lambda x, y: f(y, x)`
- To fix the second argument: `curry(reverse(f))(b)` or `lambda x: f(x, b)`.
- Evaluate `f(a)(b)(c)` left to right, one call per pair of parentheses.
- Identities: `uncurry(curry(f))(x, y) == f(x, y)` and `curry(uncurry(g))(x)(y) == g(x)(y)`.

Source: 09-07 `def-curry`. The review only defines currying (§7.2). Exam: fa23 Q6(d), the A+ question using `curry` and `curry_call`.

**B5 [M] Zero-argument functions delay a computation.**
- `roll_twice(lambda: randint(1, 6))` against `roll_twice(randint(1, 6))`.
- Lazy streams built from thunks.

Source: 09-07 "Zero-argument functions". Exams: fa23 Q5(c,d) and Q9(a) (`WaitList = Empty | Cell(Int, fn() -> WaitList)`, `twos`, `double`, `fib`); sp16 Q11 is skipped.

**B6 [P] Lexical scope read from the source text.**
- Rev §1.2 states the parent rule. It does not give the source-text shortcut: list the enclosing `def`/`lambda` from innermost outward.
- A parameter can shadow a built-in: `make_shout(print)`, with `make_shout(len)('hi') == 3`.
- A built-in can be rebound globally: 08-31 E1 `print = new_print(print)`.

Source: 09-14 "Lexical scope"; 09-07 rebound built-in. Exams: sp16 Q3(b) asks to reverse-engineer a program from a diagram.

**B7 [P] Higher-order patterns and decorators.** Rev §4.2 writes `memo` as a higher-order function. It is missing:
- `summation(n, term)` and `compose1`.
- The rule that `@dec` above `def f` means `f = dec(f)`.
- Stacked decorators apply bottom to top: `f = outer(inner(f))`.
- Forwarding arguments with `*args`.
- `g = memo(fib)` caches only calls made through `g`, because the recursive calls still use the global name `fib`.

Source: 08-31 `ex-summation`, compose1; 11-30 W1 and "Call counting and decorator order". The cheat-sheet caution on `g = memo(fib)` is also relevant.

**B8 [P] Method for code-skeleton questions.**
- Annotate each name with its value on a small example.
- Infer each blank's type from where it sits: `if ___:` needs a condition; `for x in ___:` needs an iterable; `yield from ___` needs an iterable; the second argument of `Link` is a `Link`.
- Trace a base case and a one-step-larger input.

Source: 09-07 "Fill-in-the-blank implementations". Rev §5.1 has only the `Link`/`Tree` argument sentence. Applies to every exam.

### C. Mutation, built-in data types and built-in functions

**C1 [P] `is` against `==`, and aliasing edge cases.** Rev §2.1 is titled "Sharing and identity" but never defines the `is` operator. Missing:
- `a is b` means same object; `a == b` means equal values.
- Extending a list with itself through an alias: with `u[2] is s`, `u[2].extend(s)` makes `s == [2, 4, 2, 4]`.
- Rebinding `t[2] = [6, 7]` leaves the alias `v` unchanged.

Exam: sp24 Q1 (four `is` questions, plus `print(t)` and `print(u)`).

**C2 [M] `s += t` changes the list in place, unlike `s = s + t`.** Every alias sees the change from `+=`. Rev §2.1 lists `s = s + [v]` (makes a new list) but not `+=`. Source: cheat-sheet mutation table. This is a standard WWPD trap.

**C3 [M] Other list operations.**
- `pop(i)` returns the removed item. `remove`, `insert`, `sort` and `append` return `None`.
- `s[1:1] = [9]` inserts without removing.
- Negative indices: `s[-1]`. Step slices: `s[::-1]`.
- `s.index(v)`, `s.count(v)`, `sorted`, `reversed`.

Exams: sp25 Q2 (`squares[1].pop()`), sp24 Q2(a) (`result[-1] < x`), sp25 Q4(b) (`.index`), fa26 Q3(b) (`.count`), fa24 Q5(a) (`s[j:j+1]` against `[s[j]]` against `list(s[j])`, and the hint `s[len(s):] == []`).

**C4 [M] Dictionaries.**
- Keys must be immutable values. Instances can be keys.
- `d.get(k, default)`; `d.pop(k)` returns the value.
- Iterating a dict goes through its keys; `d.items()`, `d.keys()`.
- Dict comprehensions.
- A dict can stand in for a dispatch `if`: `{'+': 1, '-': -1}[x]`.

Exams: fa23 Q3(e) `self.exp.dialect.get(self.w, self.w)`; fa26 Q3(g) and Q4(c) (`d.pop(t.label)`, `min(d.keys(), key=...)`); sp25 Q5 (`where` maps `Rower` to seat; `Captain.claimed` maps `Boat` to `Captain`); sp25 Q9(a) `{t: u, u: t}.get(x, x)`.

**C5 [M] Tuples.**
- `(5,)` is a tuple; `(5)` is the number 5.
- `tuple(pair)` works; `tuple(a, b)` raises `TypeError`.
- `type(x) == tuple` and `isinstance(x, tuple)`.
- Tuples are immutable, so they cannot form a cyclic structure.

Exams: fa23 Q4(a)(e) (append/extend with tuple options), fa23 Q4(b)(f) (`type`/`isinstance` options), sp16 Q2(b) ("why tuples cannot build this structure").

**C6 [M] Comprehension details.**
- Nested comprehensions: `[[[x, y] for x in range(y, 3)] for y in range(1, 3)]`.
- Two `for` clauses in one comprehension. The review's solution P15 uses this without explaining it.
- The loop variable is local to the comprehension.
- Generator expressions passed to `sum`, `any`, `all`, `min`, `max`.

Exam: sp25 Q1(b) `nest[1] == [[2, 2]]`.

**C7 [M] Built-ins that exams rely on.**
- `any` and `all` (short-circuit, and `all([]) == True`).
- `min` and `max` with `key=` (ties keep the first), `sum`, `sorted`.
- `isinstance`, `type`, `range(a, b)`, `str`, `repr`.

Exams: fa23 Q4(b) `all(map(lambda x: len(x) == 2, s))`, fa23 Q4(d) `max(..., key=len)`, sp24 Q3(c)(l)(m) `key=len`, sp25 Q6(a) `any([...])`, fa26 Q3(c) `any`, fa26 Q4(c) `min(d.keys(), key=lambda label: ...)`.

**C8 [P] Box-and-pointer construction.** Rev §2.1 gives the drawing rules. It has no exercise in building a given structure, including a list that contains itself, from statements. Exam: sp16 Q2(a).

### D. Recursion (week 4)

**D1 [P] The recursive leap of faith, and the writing method.** Rev §3.1 shows the anatomy only. Missing:
- Assume the docstring holds for smaller inputs.
- Write the recursive case first and derive the base cases from where the calls end.
- A recursive line without `return` makes the function return `None`.
- Recursing on `n` itself, or on a negative input, raises `RecursionError`.

Source: 09-14 "How to check ... leap of faith", "How to write a recursive function", and the two cautions.

**D2 [P] Base-case order: test success before failure.** In `count_partitions`, `n == 0` must come before `m == 0`, so that `(0, 0)` counts one way. Rev §4.2 has the index-range rule and P6 has `rem == 0` before `rem < 0`, but the general rule is not stated. Source: 09-14 shortcuts.

**D3 [P] Splitting on use-it-or-skip-it (count partitions).** The full partition recursion:
```python
def count_partitions(n, m):
    if n == 0: return 1
    elif n < 0: return 0
    elif m == 0: return 0
    return count_partitions(n - m, m) + count_partitions(n, m - 1)
```
Missing with it:
- The check that the options do not overlap and together cover every arrangement.
- The trap of writing `count_partitions(n - m, m - 1)`.

The review has the first-step split (`ways`) and take/skip with memo (`max_non_adj`), but not this pattern. Source: 09-14 "How to count with tree recursion", the partition example, the caution, and `count_park`. Exams: fa23 Q7 `part(n, m)`, sp25 Q6(a) `can_equal`, fa24 Q5(b), fa26 Q3(c).

**D4 [M] Building the list of all solutions.**
- Base cases: `[[]]` for success (one empty solution) and `[]` for failure.
- Combine: `[[x] + r for r in sub]`.
- The generator version uses `yield str(m)` and `yield from partitions(n, m - 1)`.
- The Gleam version uses `list.map(part(n - m, m + 2), cons_me(m))`.

Source: cheat sheet "Building a list of lists" and the `partitions` generator. Exams: fa23 Q7(a--c), fa23 Q4(d), fa26 Q3(d) `candidates`, fa24 Q9(b), sp25 Q9(b).

**D5 [P] Converting a loop to recursion, and helpers with extra state.**
- The names the loop changes become the parameters (`fact_k(n, k)`).
- The base case is the negated loop condition.
- An inner helper is started with the loop's initial values.
- Work done before the call (accumulator) against work done after the call.

The review mentions tail recursion only for Gleam. Source: 09-14 "Iteration and recursion". Exam: sp16 Q7 (tail-recursive `add_iota`).

**D6 [M] Output order in recursive functions and recursive generators.**
- Lines printed before the recursive call appear in call order; lines printed after it appear in reverse (`cascade(123)`, inverse cascade).
- The same holds for recursive generators: `dip([3, 4, 5])` gives `[7, 5, 3]`.
- `paste(n)` yields `n`, then `2*x` for each item of `paste(n+1)`.

Source: 09-14 "Printing in recursive functions". Exams: sp25 Q1(c), fa24 Q1(c).

**D7 [M] Mutual recursion.** `is_even`/`is_odd`, `luhn_sum`/`luhn_sum_double`, and `unique_prime_factors`/`no_k`. The evaluator's `eval` and `apply` are also mutually recursive (cheat sheet). Source: 09-14 "Helper functions and mutual recursion".

**D8 [M] Digit recursion and one-line recursive booleans.**
- Base case `n < 10`, recursive call on `n // 10`, combine with `n % 10`.
- One-line form: `base or (guard and check and f(smaller))`, as in `streak`.
- Trap: base case `n == 0` treats 0 as having no digits, unlike `n < 10`.

Source: 09-14 `streak` and its caution.

**D9 [P] Recursion over splits of a string or list.** Try every split point `k`, recurse on `s[k:]`, and combine with `any`. Pattern: `for k in range(1, len(s) + 1): ... digits[:k] ... digits[k:]`. Exams: sp25 Q6(a,c), Q9(b); fa23 Q4(c) `is_pairing(s[3:], pairs[1:])`.

### E. Efficiency and call counting

**E1 [P] Recurrences for exact call counts.** Rev §4.1 counts `ways(4)` from its call tree and quotes 13,529 for `ways(19)`, but gives no general rules. Missing:

| How `f(n)` calls itself | Recurrence | $C(n)$ |
|---|---|---|
| one call `f(n-1)` | $C(n)=1+C(n-1)$ | $n+1$ |
| two calls `f(n-1)` | $C(n)=1+2C(n-1)$ | $2^{n+1}-1$ |
| `fib` | $C(n)=1+C(n-1)+C(n-2)$ | $2F_{n+1}-1$ |
| one call `f(n//2)` | $C(n)=1+C(\lfloor n/2\rfloor)$ | $\lfloor\log_2 n\rfloor+1$ |

Also missing: the derivation through $D(n)=C(n)+1$, and the lower bound $C(n)\ge 2^{\lfloor n/2\rfloor}$. Source: 09-14 "The exact number of calls of fib" and the shortcuts; cheat-sheet table. Exams: sp25 Q2(c) uses $C(n)=1+C(n-2)+C(n-3)$.

**E2 [P] Closed forms for memoized `fib`.** For $n\ge2$: $n+1$ misses, $2n-1$ calls, $n-2$ hits. For $n \le 1$: 1 call, 1 miss, 0 hits. Example: `fib(5)` gives 9 calls and 6 misses. The review gives only `ways(4)` (7 calls) and 20 body runs for `ways(19)`. Source: 11-30 `count_and_memo` paragraph; cheat sheet.

**E3 [M] Short-circuiting changes call counts.** In `f(n - 1) or f(n - 2)`, a true value from the first call means the second call never happens. Source: cheat-sheet caution.

**E4 [P] Recognizing orders of growth.** Rev §4.1 shows $\Theta(n^2)$ for a nested loop, "exponential", and $\Theta(n)$ with a cache. Missing:
- The full list: constant, logarithmic (halving), linear, quadratic, exponential.
- Slicing `s[1:]` costs linear time, so recursion that slices each step is quadratic.
- The `Tree` constructor copies `list(branches)`, so `Tree(1, [t])` takes constant time.
- A memoized function costs (number of distinct argument tuples) × (work per call). The triangle example is $\Theta(R^2)$.
- $C(n)=1+C(n-2)+C(n-3)$ grows exponentially (ratio ≈ 1.325).

Exams: sp25 Q2(c,d); sp24 Q5(b)(iv); fa24 Q7(b)(iv) (Gleam `unpair`, linear); fa23 Q5(b) (`shrink`, linear); sp16 Q5(b,d) ($\Theta(2^R)$, $\Theta(R^2)$).

**E5 [M] Bottom-up iterative dynamic programming instead of memoized recursion.** The worked case copies the input first (`tri = [list(row) for row in tri]`) and then fills it in row by row. Exam: sp16 Q5(c).

### F. Linked lists and trees

**F1 [M] How `Link` and `Tree` values are displayed.**
- `print(link)` shows `<3 6 15 9 12 18>`.
- The repr is `Link(3, Link(5))`.
- A tree's repr is `Tree(1, [Tree(2), Tree(3)])`.
- `print(tree)` shows indented lines.

Exams: fa24 Q5(c)(v), sp24 Q4(a) and Q5(b) doctests, sp25 Q4(b), fa26 Q4 and Q9.

**F2 [P] Class definitions.** The review shows neither class. Missing:
- `Link.empty = ()`, and the `assert rest is Link.empty or isinstance(rest, Link)` in the constructor.
- `Tree` copies `list(branches)`.
- `is_leaf(t)` is a function in Fall 2026 (canonical); older papers use the method `t.is_leaf()`.
- `s == None` is always false here, because the empty list is `()`.

Source: course-profile notation table; the reference block on each exam; cheat sheet.

**F3 [M] Mutating linked lists.**
- Assign to `s.first` and `s.rest`.
- Moving values is different from relinking nodes.
- `cycle`: `s.rest, last.rest, result = Link.empty, s, s.rest`.
- `promote_link`: the recursive `return promote_link(s.rest, i - 1, j - 1)`, and the value shuffle `insert, tail.first = tail.first, insert`.
- A generator that mutates as it goes: `repeat`, which calls `cycle`.

The review covers only non-mutating `Link` code. Exams (none skipped): fa24 Q5(c), sp24 Q4(a,b).

**F4 [M] Mutating trees.**
- `t.branches.append(branch)` (fa24 Q6(b) `produce`).
- `t.branches[i] = u` with `.index` (sp25 Q4(b) `graft`).
- `while len(t.branches) == 1: t.branches = t.branches[0].branches` (sp24 Q5(b) `shorten`).

The review has no tree-mutation example.

**F5 [P] Standard tree functions.** The review has `prune_below` and the paths as links. Missing:
- `height`, `map_tree`, `paths` (as Python lists).
- Counting nodes with `sum([f(b) for b in t.branches if ...]) + (1 if ... else 0)`.
- Collecting with `result.extend(offspring(b, x))`.
- Subtree sums stored in an outer dict.
- Bounds that shift down a path: `bounds(b, low - t.label, high - t.label)`.
- Path products that need `n % t.label == 0` before `n // t.label`.

Exams: fa23 Q2, fa24 Q6(a), sp24 Q5(a), sp25 Q4(a), fa26 Q4(a,b).

**F6 [P] Linked-list traversal patterns.** Rev P4(c) shows one nested loop. Missing:
- Two pointers `k` apart.
- `isinstance(t, Link)` as a test for "not empty".
- `map_link`.
- Recursion that reads `s.rest.rest` (`max_pair_sum`).
- Building a `Link` from an iterator: `Link(next(t), to_link(t))` inside `try`.
- `join_link`.

Exams: fa26 Q6(a), fa23 Q4(e), sp25 Q6(b).

**F7 [M] `BinTree`.** A binary tree with `label`, `left`, `right` and `BinTree.empty`, plus column bookkeeping. Exam: sp16 Q9 (older paper).

### G. Object-oriented programming

**G1 [M] `__str__`, `__repr__` and f-strings.**
- `print(obj)` and `str(obj)` call `__str__`.
- The interpreter, and the items shown inside a list, use `__repr__`.
- `f'{expr}'` evaluates the expression inside the braces.
- Converting an int with `str(n)` is required before concatenating: `str(self.ns[0]) + '-' + str(self.ns[1])`.

Exams: fa26 Q7, fa24 Q4(b)(h), sp25 Q5(c)(f), sp24 Q3(a)(e), fa23 Q3(d)(f).

**G2 [M] Ways to call a method.**
- `a.f` is a bound method; `a.f()` calls it.
- `C.f(a, x)` passes `self` explicitly.
- `super().sit(boat)` is correct. `super().sit(self, boat)` passes `self` twice. `super(self)` is wrong.

Exams: sp25 Q5(d) (select all that apply); fa23 Q3(f).

**G3 [P] Class attributes as shared state.** Rev §6.1 has a caution on class against instance attributes. Missing:
- A registry list on the class: `DiscGroup.groups.append(self)`, with `id = len(DiscGroup.groups)`.
- A class-level `Counter` shared by every instance, against a per-instance `MissDict.misses.spawn()`.
- `Captain.claimed[boat] = self`.

Exams: fa26 Q7, fa24 Q4(b), sp25 Q5.

**G4 [M] Objects that point to other objects.**
- Parent-pointer chains: `while p is not None: p.count += 1; p = p.parent`, and `spawn` returns `Counter(self)`.
- Linked `Word` objects with `then`.
- Methods that return `self` so calls can be chained (`Domino.align`).
- Instances used as dict keys and compared with `is`.

Exams: fa24 Q4(a), fa23 Q3, sp24 Q3(a,b), sp25 Q5.

**G5 [P] `@property`, and when a class body runs.** These appear only in one row of the review's table. Source: cheat sheet; sp16 reference `Stream.rest`.

### H. Iterators and generators

**H1 [M] `try`/`except StopIteration`.** Exams: sp24 Q2(b) `upiter`, sp25 Q6(b) `to_link`.

**H2 [M] Iterator classes.**
- `__iter__` returns an iterator; `__next__` advances and raises `StopIteration`.
- A `for` loop calls `iter` and then `next`.
- `__iter__` can be written as a generator.

Exam: sp16 Q4(b,d) (the skip covers Q4(a,c) only).

**H3 [P] Iterator edge cases.** Missing:
- `iter(it) is it`.
- A `for` loop over an iterator uses it up.
- `a = b = iter(s)` share one position.
- Mutating a list while iterating over it.
- `reversed`.
- `map` over a generator.

Source: cheat sheet. Exams: fa26 Q3(b) (one `eq_iter` shared by two calls of `tally`; the operands of `==` are evaluated left to right), fa24 Q1(b), fa26 Q1(b).

**H4 [M] Infinite and recursive generators.**
- `naturals()`.
- `paste(n)` recurses without end but lazily; `copy(t, k)` takes `k` items with `next`.
- `return gen(n - 1)` ends a generator, unlike `yield from gen(n - 1)`.

Source: cheat sheet and its caution. Exams: fa24 Q1(c), fa23 Q4(d).

**H5 [P] A generator expression evaluates its outer iterable at once.** This appears only in solution P3, not in the handout body.

### I. Gleam

**I1 [P] Gleam operators.**
- Integer `/` truncates toward 0: `-7 / 2 == -3`.
- Float operators: `+.`, `-.`, `*.`, `/.`.
- `+` does not work on strings; `<>` joins them.

The review gives only `10 / 0 == 0`. Source: cheat sheet.

**I2 [M] `case` must be exhaustive.** Every possible value must match some arm. With two lists, `[], []` alone does not cover the cases where only one list is empty. Exam: fa26 Q6(b)(h) (choose `_, _`).

**I3 [M] Other pattern forms.**
- Alternatives: `[] | [_]`, and `True, _ | _, Empty` across several subjects.
- Literal patterns: `Leaf(8)`, `0 ->`.
- Nested patterns: `[Leaf(8), ..rest]`, `[Nested(sub), ..rest]`.
- `[first, ..]` with the rest discarded.

Exams: fa24 Q7(a,b), sp25 Q7(a), sp24 Q6(d), fa23 Q9(a).

**I4 [P] Gleam tuples.** The review has only the pattern `#(x, y)`. Missing:
- Building `#(x, y)` and the type `List(#(a, a))`.
- `let #(a, b) = p`.
- `p.0` and `p.1`.
- `use #(x, y) <- result.try(...)`.

Exams: fa24 Q7(b,c), sp25 Q7(b).

**I5 [P] Constructors are functions, and `|>` chains.** `|> And` passes the list to `And`; `list.map(xs, Some)`. The review has `|>` only as `f(x, a)`. Exam: fa24 Q7(c)(b).

**I6 [M] Closures in Gleam.**
- Functions that return functions: `shrink(k, t) -> fn(List(Int)) -> List(Int)`, called as `shrink(k + 1, t)(rest)`; `cons_me(first)`.
- Function types written `fn(a, b) -> c`.
- Thunks `fn() -> WaitList` for lazy streams.

Exams: fa23 Q5, Q7, Q9(a).

**I7 [P] `use` works with any function whose last argument is a callback.** `use x <- all_next(s)` means `all_next(s, fn(x) { ... })`. The review explains `use` only with `result.try`. Exam: fa24 Q9(a).

**I8 [P] Library functions missing from the review's table.**
- `list.drop`, `list.contains`, `list.flat_map`.
- `option.unwrap`, `result.unwrap`, `result.all`.
- `dict.from_list`, and `dict.fold`, which the review's own solution P12 uses.
- Negating a predicate inside `list.filter(s, fn(x) { !f(x) })`.
- `list.range` does not exist in stdlib 1.3.1.

Exams: fa23 Q6 `promote` (`list.append(list.filter(s, f), list.filter(s, fn(x) { !f(x) }))`), sp25 Q7(a) `list.drop` option, fa26 key Q5.3 `result.all`.

**I9 [P] Building lists recursively in Gleam.**
- A tail-recursive accumulator builds the list reversed, or counts down (sp16 Q7 `add_iota([m, ..lst], m - 1)`).
- `list.append` costs time linear in the first list.

**I10 [P] Gleam language facts.** No loops, no `return`, and a block's value is its last expression. Types are checked before the program runs. `let` can shadow a name: the review's `replace_free` uses `let value = ...` without remarking on it. Source: cheat sheet.

### J. Interpreters (Animator)

**J1 [P] Writing the `Expr` for source text, and following evaluation.**
- A binary operator is a call: `3 + 5` is `Call(Var("+"), [LiteralInt(3), LiteralInt(5)])`.
- Operands are evaluated with `result.all`, which stops at the first `Error`.
- For `square(3 + does_not_exist(5))`, the expressions evaluated are `square`, `+`, `3`, `does_not_exist`, `does_not_exist(5)` and `3 + does_not_exist(5)`.

The review caution covers only what is not applied. Exam: fa26 Q5.1 and Q5.3 (key).

**J2 [P] Special forms.**
- A special form does not evaluate all of its parts.
- `If`/`Case` evaluate only the chosen branch. `Lambda` evaluates nothing. `Let` evaluates the value, then the body.
- Contrast: in another AST, `case eval(a), eval(b)` evaluates both operands before matching.

Exam: fa23 Q7(d) (which `Expr` values reach `eval` for an `IfExpr`).

**J3 [P] Interpreter pipeline.** Source text is tokenized into tokens, parsed into an AST, and the AST is evaluated. The review says only "reads a program into a syntax tree". Source: cheat sheet.

**J4 [P] Rewriting an AST before evaluation, and the order of errors.**
- `mystery` replaces the last argument of a `Call` before `eval` runs.
- `use ... <- result.try` decides which `Error` comes out first.
- Exam result: `Ok(IntVal(15))`, even though the original expression contained a division by zero.

Exam: sp25 Q7(b)(i,ii).

### K. SQL (week 13)

**K1 [M] Creating and changing tables.**
- `CREATE TABLE t AS SELECT 0 AS id, 3 AS m UNION SELECT 1, 3 ...`.
- `AS` takes effect only on the first branch.
- `UNION` removes duplicate rows; `UNION ALL` keeps them.
- Every branch needs the same number of columns.
- `CREATE TABLE t(a, b)`, `INSERT`, `UPDATE`, `DELETE`, `DROP`.

Source: 11-16 "Tables". Exams: sp24 Q3(d) (literal table), fa26 Q8(b) (`CREATE TABLE big AS`).

**K2 [M] Quoting.**
- Text literals use single quotes.
- In SQLite, double quotes name a column (and fall back to a string only when no such column exists).
- A bare word such as `yes` is a column reference.

Source: 11-16 caution. Exams: sp25 Q8(a) (`living='yes'` against `living=yes` against `kind='living'`), fa24 Q8 (`ruler = "council"`).

**K3 [P] `ORDER BY` and `LIMIT`.** The review shows them only in its figure and in solutions P13/P14. Missing:
- `ASC` is the default; `DESC`; a second key breaks ties.
- Most frequent value: `GROUP BY x ORDER BY COUNT(*) DESC LIMIT 1`.
- Nested aggregates such as `MAX(COUNT(*))` are illegal ("misuse of aggregate").
- `LIMIT 1` on tied rows may return either row.

Exam: fa26 Q8(a), where five of the eleven options are `MAX(COUNT(*))` or `HAVING` variants.

**K4 [P] Size of a join.** `FROM a, b` forms $mn$ rows and three tables form $mnp$. `FROM a, b WHERE ...` means the same as `JOIN ... ON`. Exam: fa23 Q8 (30 rows from 3 tables).

**K5 [M] Bare columns next to aggregates (SQLite).**
- With exactly one `MAX` or `MIN`, a bare column comes from the row that has the extreme value.
- Otherwise the row is arbitrary.
- A column that is constant within its group is safe: `MIN(price) * k`, and `name` inside groups that `HAVING COUNT(*) = 1` keeps.

Exams: fa23 Q8 (`SELECT flavor, MIN(price) * k`), fa24 Q8 (`GROUP BY job HAVING COUNT(*) = 1`, with `name` selected).

**K6 [M] `HAVING` on a non-aggregated column.** It tests one arbitrary row of each group. Source: 11-16 caution (`HAVING weight >= 10`).

**K7 [M] Aggregates over an empty input, and `COUNT(DISTINCT col)`.**
- `COUNT` gives 0 and `MAX`/`SUM` give `NULL`, so the result is one row `0||`.
- With `GROUP BY`, an empty input gives no rows.

Source: 11-16 "Aggregation and grouping".

**K8 [M] Scalar functions and SQLite arithmetic.**
- Integer `/` truncates toward 0 (`-7 / 2` is `-3`), and `-7 % 2` is `-1`. Both differ from Python.
- `7 / 2.0` is `3.5`.
- `||` joins strings. Also `SUBSTR`, `INSTR`, `ABS`, `ROUND`, `DISTINCT`.
- `MIN(a, b)` and `MAX(a, b)` with two arguments work row by row; they are not aggregates.

Source: 11-16 "Division and string helpers". Exam: sp25 Q8(b), whose options use `MIN(a.size, b.size)` and `MAX(a.size / b.size, ...)`.

**K9 [P] Self-join patterns.** The review has `a.sid < b.sid`. Missing:
- `a.id != b.id` keeps both orders.
- After a self-join, `GROUP BY a.id` with `COUNT(*)` counts partners for each row.
- The condition `a.n = b.m OR a.n = b.n`.
- Keeping rows that are unique within a group: `GROUP BY job HAVING COUNT(*) = 1`.

Source: 11-16 shortcut "Counting partners per row after a self-join". Exams: sp24 Q3(d), sp25 Q8(b), fa24 Q8.

**K10 [M] Recursive `WITH` tables (common table expressions).**
- A base `SELECT`, then `UNION` with a `SELECT` that reads earlier rows.
- The bound is tested on the old row, so the last row can pass it.
- Each row must store all the state needed for the next row.

The review deliberately avoids `WITH`. Source: 11-16 "Local and recursive tables". Exam: sp16 Q6 (not on the skip list).

**K11 [P] `LEFT JOIN` and the anti-join through it.** `a LEFT JOIN b ON ... WHERE b.col IS NULL`. The review mentions `LEFT JOIN` only in P14(b). Source: 11-16 anti-join how-to.

**K12 [P] Accuracy error in the review.** Handout lines 759–763 say that `SELECT name, SUM(score) AS total ... WHERE total > 100` fails because "there is no column `total`".
- SQLite 3.53 (checked here) reports `misuse of aggregate: SUM()` instead.
- SQLite also allows a non-aggregate `SELECT` alias in `WHERE`: `WHERE d > 100` with `60 * ABS(latitude - 38) AS d` works. The week-13 handout says so.

The stated reason should change from "the name does not exist yet" to "an aggregate cannot be used in `WHERE`".

### L. Browsers (no weekly handout; review §8)

**L1 [P] Terms and roles left out.**
- The DOM (the tree of page elements).
- `Msg` is a custom type with one constructor per event.
- `view` and `update` are pure: `view(model) -> Element(Msg)`.
- The server keeps the database, logins and secret keys; the client keeps only what affects display.

Source: cheat sheet. No exam question tests browsers directly. The review's P12 covers the core.

### M. Notation

**M1 [P] Leaf test notation.** Solutions P2 and P15 (and P2(a)'s statement) use `t.is_leaf()`. The course profile's canonical form is `is_leaf(t)`, and the fa24 key and fa26 use the function.

---

## 2. Official exam questions and review coverage

Legend: **yes** = fully covered; **partial**; **no**; **skip** = excluded for Fall 2026; **n/a** = not course content.

### Fall 2026 practice final (course's own)
| Q | Topic | Skill | Covered |
|---|---|---|---|
| 1(a) `times` | closures, late lookup, immediately applied lambda | WWPD | partial (B1, B3) |
| 1(b) `delay(map(...))` | lazy `map`, `print` returns `None`, `return` in a `for` loop | WWPD | partial (A2, H3) |
| 2 Copies | shallow copy, aliasing | env/box diagram, MC | yes |
| 3(a) `is_equation` | loop with a toggling flag, `isinstance`, `in` | skeleton | partial (A6, C7) |
| 3(b) `tally`/`evaluate` | shared iterator, operand order, dict dispatch | skeleton | partial (H3, C4) |
| 3(c) `feasible` | recursion, `any`, list substitution by slicing | skeleton | partial (C7, D9) |
| 3(d) `solve` | recursive generator of candidate lists, `filter` | skeleton | partial (D4) |
| 4(a,b) `sums` | tree recursion filling an outer dict | skeleton | partial (F5) |
| 4(c--e) `one_cut` | `min(key=)`, `dict.pop`, non-mutating tree rebuild | skeleton | partial (C4, C7) |
| 5.1 | `Expr` for `square(3 + 5)` | write AST | partial (J1) |
| 5.2 | resulting `Value` | evaluate | yes |
| 5.3 | which `Expr`s reach `eval` | trace eval | partial (J1) |
| 5.4 | which functions reach `apply` | trace apply | yes |
| 5.5 | `VData` fields against `VList` | explain | yes |
| 6(a) Python `match` | two-pointer `Link`, multiple assignment | skeleton | partial (A3, F6) |
| 6(b) `zip_map` | two-subject `case`, exhaustiveness | skeleton | partial (I2) |
| 6(c) Gleam `match` | composing `list.length`/`list.filter`/`zip_map` | skeleton | yes |
| 7 Students | class registry list, `__str__`, f-strings, `if not` | OOP skeleton | partial (G1, G3, A4) |
| 8(a) | most frequent keyword | SQL MC | partial (K3) |
| 8(b) | join, `GROUP BY`, `HAVING COUNT(*) > 20` | SQL fill | partial (K1, K3) |
| 9 (A+) `two_cut` | tree recursion with `min(key=)` | write | partial |

### Fall 2024
| Q | Topic | Skill | Covered |
|---|---|---|---|
| 1(a,b) `cut` | generator state, truthiness of 0, `map` over a generator | WWPD | partial (H3) |
| 1(c) `paste`/`copy` | infinite recursive generator, `next` | WWPD | partial (H4, D6) |
| 2 Line diagram | `list(log).append`, lambda parents | env diagram | yes |
| 3 `tens` | prefix-sum loop with reset | skeleton | no (A6) |
| 4(a) `Counter` | parent chain, `spawn` | OOP skeleton | partial (G4) |
| 4(b) `MissDict` | class against instance counter, f-string | OOP skeleton | partial (G1, G3) |
| 5(a) `promote` | slicing, `s[j:j+1]` against `[s[j]]` | MC | partial (C3) |
| 5(b) `promotions` | recursion with `min` over a comprehension | skeleton | partial (C7, D3) |
| 5(c) `promote_link` | `Link` mutation, display `<...>` | skeleton, WWPD | no (F1, F3) |
| 6(a) `products` | path product, divisibility | skeleton | partial (F5) |
| 6(b) `produce` | building a tree by mutation | skeleton | partial (F4) |
| 7(a) `all_pairs` | Gleam alternative patterns | MC | partial (I3) |
| 7(b) `show_pairs` + growth | tuples; order of growth of `unpair` | skeleton, MC | partial (I4, E4) |
| 7(c) `all_pairs_exp` | `|>`, `list.map`, constructor as function | fill | partial (I5) |
| 8 Arcane Jobs | join, `GROUP BY job HAVING COUNT(*) = 1`, double quotes | SQL fill | partial (K2, K5, K9) |
| 9(a) (A+) | `use` with a custom callback | write | partial (I7) |
| 9(b) (A+) | recursive generator over permutations | write | partial (D4) |

### Spring 2025
| Q | Topic | Skill | Covered |
|---|---|---|---|
| 1(a) | lazy `map` + `next`, floor division | WWPD | partial (A1) |
| 1(b) | nested list comprehension | WWPD | no (C6) |
| 1(c) `dip` | recursive generator order | WWPD | partial (D6) |
| 2(a,b) | `pop`, alias, lambda looking up a global | env diagram | partial (C3) |
| 2(c,d) `skipsum` | exponential, then linear with memo | growth MC | partial (E4) |
| 3 `swap` | `or` precedence trap, comprehension over `range(len(s))` | skeleton | partial (A4) |
| 4(a) `offspring` | tree recursion with `extend` | skeleton | partial (F5) |
| 4(b) `graft` | tree mutation, `.index` | skeleton | no (F4) |
| 5 Boat/Rower/Captain | objects as dict keys, `super().sit(boat)`, `__str__` | OOP skeleton | partial (G1, G2, G3) |
| 6(a) `can_equal` | recursion over splits with `any` | skeleton | partial (D9) |
| 6(b) `join_link`/`to_link` | `Link` recursion, `try`/`except StopIteration` | MC | partial (H1) |
| 6(c) `terms` | generator over a `Link` | skeleton | partial |
| 7(a) `except_last` | Gleam patterns, recursion | skeleton | partial (I3) |
| 7(b) `mystery`/`eval` | AST rewrite, `result.try` order | evaluate MC | partial (J4) |
| 8(a) | join, `'yes'` literal | SQL MC | partial (K2) |
| 8(b) | self-join count, scalar `MIN`/`MAX` | SQL select-all | partial (K8, K9) |
| 9(a) (A+) | dict `.get` trick | write | partial (C4) |
| 9(b) (A+) | `next(filter(...))` over a generator | write | partial |

### Fall 2023
| Q | Topic | Skill | Covered |
|---|---|---|---|
| 1 Copying Copies | alias, `list(copy)`, higher-order calls, which error | env diagram, MC | yes (A8 for the error list is partial) |
| 2 `bounds` | path counting with shifted bounds | skeleton | yes |
| 3 Pirate | linked objects, `dict.get`, recursive `__str__`, bound method | OOP skeleton | partial (G1, G2, G4) |
| 4(a) `longest_pairing` | loop with flags, `assert`, `append` against `extend` of tuples | skeleton | partial (A6, A7, C5) |
| 4(b) `is_pair_sequence` | `type`/`isinstance`, `all(map(...))` | select-all | partial (C5, C7) |
| 4(c) `is_pairing` | recursion with slicing | skeleton | partial (D9) |
| 4(d) `unequal_pairs` | recursive generator of lists | skeleton | partial (D4) |
| 4(e) `max_pair_sum` | `Link` recursion, `max` | skeleton | partial (F6) |
| 5(a,b) `shrink` | Gleam closures; linear growth | evaluate, MC | partial (I6, E4) |
| 5(c,d) `WaitList` | thunk streams | MC | no (B5, I6) |
| 6(a--c) Gleam `promote` | `list.append`, `filter`, negated predicate | fill | partial (I8) |
| 6(d) (A+) `bigger_first` | `curry` composition | write | partial (B4) |
| 7(a--c) `part` | lists of all partitions | fill | partial (D3, D4) |
| 7(d) | which `Expr` reaches `eval` for an `IfExpr` | select-all | partial (J2) |
| 8 Cheap Donuts | 3-table join, `MIN(price) * k` | SQL fill | partial (K4, K5) |
| 9(a) (A+) `fib` `WaitList` | thunk streams | write | no (B5) |
| 9(b) (A+) `match` | recursive generator | write | partial |

### Spring 2024
| Q | Topic | Skill | Covered |
|---|---|---|---|
| 1 | `is`, `extend` through an alias | WWPD | partial (C1) |
| 2(a) `up` | loop, `result[-1]`, `or` short-circuit | skeleton | partial (A6, C3) |
| 2(b) `upiter` | `try`/`except StopIteration`, `filter` with a lambda | skeleton | partial (H1) |
| 3(a) `Domino` | `__repr__`, mutate a list attribute, `return self` | OOP skeleton | partial (G1, G4) |
| 3(b) `drop` | comprehension with an `is not` filter | fill, MC | partial (C1) |
| 3(c) `longest` | recursion, `max(key=len)`, `align` mutation | skeleton | partial (C7) |
| 3(d) SQL dominos | literal table, self-join count | SQL MC | partial (K1, K9) |
| 4(a) `cycle` | `Link` mutation | MC | no (F3) |
| 4(b) `repeat` | generator that mutates a `Link` | MC | no (F3) |
| 5(a) `count_ones` | tree count by `sum` over a comprehension | MC | partial (F5) |
| 5(b) `shorten` | tree mutation; growth of `Tree(1, [t])` | skeleton, MC | no (F4, E4) |
| 6(a--c) `truths` | recursive Gleam ADT | fill | partial (I3) |
| 6(d) (A+) `eights` | nested patterns | write | partial (I3) |
| 7 (A+) Tree Swap | — | — | skip |

### Spring 2016 (older challenge paper)
| Q | Topic | Skill | Covered |
|---|---|---|---|
| 1 | `nonlocal` WWPD | — | skip |
| 2(a,b) | building a cyclic list structure; why tuples cannot | write, explain | partial (C5, C8) |
| 2(c) | building a skip-linked `Link` structure in a loop | fill | partial (A3) |
| 3(a) | nested defs/lambdas | env diagram | yes |
| 3(b) | program from a diagram | write | partial (B6) |
| 4(a,c) | growth with `__getitem__` | — | skip |
| 4(b) | `ListIter` with `__next__` | write | no (H2) |
| 4(d) | `__iter__` as a generator | write | partial (H2) |
| 5(a,b) `triangle_sum` | tree recursion; $\Theta(2^R)$ | write, MC | partial (E4) |
| 5(c,d) | bottom-up dynamic programming; $\Theta(R^2)$ | write, MC | no (E5) |
| 6 | recursive `WITH` | SQL write | no (K10) |
| 7 `iota` | Gleam tail recursion | fill | yes |
| 8 | trivia | — | n/a |
| 9 `print_column` | `BinTree` recursion | write | no (F7) |
| 10(a) `tree_search` | `nonlocal` building a `Link` | write | partial |
| 10(b) `Organizer` | set of seen labels, closures as predicates | write | partial (C4) |
| 11 | streams | — | skip |

---

## 3. Counts

- Missing items **[M]**: 43
- Partially covered items **[P]**: 41 (includes the accuracy error K12 and the notation item M1)
- Exam questions and parts not fully covered (partial + no; excluding skip and n/a): 88 of 99 scored rows. Of these, 75 are partial and 13 are "no". 10 rows are fully covered.
