# Packet audit: cheat-sheet-guide

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Title is now "Formula Sheet" with a content subtitle; removed the sheet-count markers from section headings, the "Fall 2026" qualifiers, and the exam-strategy wording (the skeleton section is now "Completing a code skeleton").
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Returned functions and this semester's Gleam (2026-12-10)

- Currying is a function that returns a function: `add(3)(4)`. The iterator section adds an original `echo(prefix)` that returns a function which prints and returns its argument. `map` and `yield` run that function only when `next` pulls a value. The worked trace is `nums = [1, 2, 3]`.
- Gleam `echo x` displays `x` and the expression's value is `x`. The library table keeps `dict.insert`, `int.sum`, `list.zip`, `list.fold`, `list.flatten`, and `result.try`. A product is `list.fold`. The empty linked list is `()`, and `is_leaf(t)` is a function.
- Rebuilt with two `pdflatex` passes (9 pages). `python -B scripts/check_handout.py` on `handout.tex` and `handout.pdf`: 0 findings. Overfull lines are under 2pt.

## Plain-language rewrite (2026-12-10)

- Replaced jargon labels with plain descriptions: "lexical scope" (now "the frame where the function was defined"), "Late binding in loops" (now "Functions created in a loop"), "Dynamic dispatch" (now "`self.attr` inside an inherited method"), "C3 linearization"/"Diamond MRO" (now the rule in words), "Idempotence and exhaustion", "Lazy builtins", "constrained DP/memo templates", "instrumenting", "Three-valued NULL logic", "anti-join", "scalar subquery", "trust boundary", "algebraic data type", "Self-evaluating", "WWPD Discipline".
- Defined standard CS 61A terms at first use: short-circuiting, false/true values, closure, currying, box-and-pointer diagram, alias, shallow copy, generator expression, bound method, method resolution order, iterable, iterator, lazy, generator function, recursive leap of faith, memoization, recurrence, Fibonacci numbers, hit/miss, decorator, leaf, statically typed, immutable, custom type, guard, interpreter, token, abstract syntax tree, special form, mutual recursion, DOM, Model-View-Update, single source of truth, pure function, aggregate function, NULL, subquery, doctest.
- Removed meta and scope notes: "Animator Phase 1" and "Gleam Subset" in the section title, "(no WITH CTEs needed)", "Always prefer ... over" advice; "code skeleton" section renamed "Filling in a partly written function".
- Rewrote table headers and cells as plain sentences (list operations, call counts, gleam_stdlib); fixed a 0.5pt overfull table; moved the self-join query into a code display; added that `list.fold` replaces `acc` left to right, `dict.get` returns `Error(Nil)` for a missing key, and the top-2 query keeps ties at the cutoff.
- Turned the `NOT IN` paragraph into a caution; fixed the lowercase "the Animator interpreter" heading. No problem, example, code listing, or caution removed.
- Checks: `pdflatex` twice from the folder with `TEXINPUTS=.:../../../../../templates//:` (0 overfull boxes; scratch files deleted); `python3 -B scripts/check_handout.py .../handout.tex`: 0 findings; all 10 pages rendered at 80 dpi and inspected (no overflow, broken box, or stranded heading). `scripts/check_finals.py` stopped on an unreadable PDF in another course's packet (`stat20/finals/cheat-sheet-guide/handout.pdf`), so it was not run to completion for this packet.

## Merge of the two 2026-12-10 passes (2026-12-11)

- Kept the plain wording of the "mine" pass and every fact of the local pass: currying with `add(3)(4)` and the `echo` example; the bullet on a returned function used with `map`; the empty linked list `()` with the tests `s is Link.empty`, `s == ()`, `not isinstance(s, Link)`; `is_leaf(t)` as a function; the Gleam `echo` bullet; the library table now has `list.zip`, `list.flatten`, `list.flat_map`, `list.drop`, `int.sum`, `int.absolute_value`, `int.to_string`, `echo`, `dict.new`, `dict.from_list`, `result.try` with `use`, the product by `list.fold`, and `option.unwrap`/`result.unwrap`.
- Removed `list.range` (wrong): gleam_stdlib 1.3.1 has no `list.range` (checked in the package source; `int.range` replaces it with a different signature). "CS 61A calls such a function ... a closure" reworded without the course name.
- Checks: Python facts rerun (memoized `fib` calls/misses/hits for n = 0..6, the MRO `D, B, C, A, object`, `-7 // 2`, `print(1) or 5`, the `echo` trace, `partitions(4, 2)`, `max_non_adj`); Gleam signatures read from gleam_stdlib 1.3.1. Built with `pdflatex` twice (11 pages, no overfull box); `python3 -B scripts/check_handout.py`: 0 findings; all pages rendered at 80 dpi and inspected.

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.

## Worst-case coverage audit (2026-12-16)

Sources compared with the sheet: every weekly `handout.tex` (cautions, shortcuts, how-to boxes, worked code), the Final Review packet and its solutions, and the six finals in `finals/` (fa23, fa24, fa26 practice, sp16, sp24, sp25) with their keys. Scope: `course-profile.md` ("Final exam scope, December 4"): the testing, tracing and ethics weeks stay on the sheet with one sentence saying they fall outside the final's scope.

### Fixed

- The Animator subsection named types the course does not use (`Num`, `Bool`, `If`, `VFunc(fn)`, `def_env`). It now shows the course's `Expr`, `Value`, `Callable` and `Env` from the 2026-11-02 handout, `square(3 + 5)` as nested `Call(Var(...))`, and the figure label `parent = f.env`. The `Add(left, right)` listing is now described as a separate small evaluator.
- The figure now follows the bullets it illustrates; the Gleam library table is a `longtable` so it can split instead of leaving a half-empty page; the two existing time-savers start on their own line (itemized).
- The SQL zero-row bullet moved from the out-of-scope testing subsection to the SQL aggregate bullets (text unchanged).

### Week-by-week coverage

| Week | Results, procedures, traps | Where on the sheet |
|---|---|---|
| 1 Functions (08-24) | call-expression steps; operator order (`-2 ** 2`, `2 ** 3 ** 2`, `/` gives float); local-assignment `UnboundLocalError`; `print` returns `None`; frame labels by intrinsic name; operands evaluated in caller frame | §1.1 bullets "Call expression", "Operator order", "print and return"; §1.2 "Frame labels and operands", "Local assignment trap" |
| 2 Control, HOFs (08-31) | `and`/`or` value rules; false value vs `== False`; `x == 1 or 2`; conditional-expression precedence; digit loops (`n // 10 % 10`); `return adder` vs `return adder(k)`; lookup when the line runs | §1.1 "short-circuit", "A false value need not equal False", "Comparisons bind tighter", "Floor division"; caution; §1.2 "Returning a function, not a call", "Name lookup" |
| 3 Lambda, currying (09-07) | lambda syntax and on-the-spot call trap; currying and `f(a)(b)(c)` call count; `c and a or b` with false `a`; rebinding built-ins; `λ <line N>` frames | §1.2 "Lambda syntax", "Currying", "Name lookup", time-saver; §1.1 caution |
| 4 Recursion (09-14) | leap of faith; base-case order; digit base case at 0; missing `return`; `RecursionError`; print order before/after the call; `count_partitions(n - m, m)`; tree recursion count; one-line recursive booleans | §3 how-to; §3.1 all bullets; `count_ways` listing |
| 5 Sequences (09-21) | slices never raise, indexes do; `append` returns `None`; `append` vs `extend`; `pop`, `remove`, `count`, `index`; `any(...)` short-circuit vs `any([...])`; `[[]]` vs `[]` base cases; dict `get`/`pop`/`KeyError`/insertion order | §1.3 bullets and mutate/construct table; §3.1 "Building a list of lists" |
| 6 Linked lists, trees (09-28) | `Link.empty` tests; `print(s)` vs repr; `Link(1, 2)` assert; second base case `s.rest is Link.empty`; two names k apart; multiple assignment; mutating helper return trap; tree height/leaf guard; `sum([])`; extend vs append; subtree-value dict; shifted bounds; recurse before append; `BinTree.empty` | §4.1 bullets, listing, caution; §4.2 bullets |
| 7 Mutation, classes (10-05) | `==` vs `is`; `s += t` vs `s = s + t` (and the global `UnboundLocalError`); default list and `log=None`; `nonlocal`; `self.n += 1` instance attribute; class registries and ids; `__str__`/`__repr__` | §1.3 "s += t is not s = s + t", caution; §1.2 "nonlocal and global"; §2.1 bullets |
| 8 Inheritance, iterators (10-12) | MRO and `super()` (diamond 18 vs 28); `super().m(self, x)` TypeError; `@property`; `iter(it) is it`; shared iterator across two calls; `next(it, default)`; `try/except StopIteration`; lazy `map` (only first item computed); custom iterator class | §2.2; §2.3 bullets and caution |
| 9 Generators, growth, memo (10-19) | `yield`/`yield from` vs `return gen()`; nested generator trace (`paste` → `[0, 2, 8]`); call-count recurrences; short-circuit call counts; memo hits/misses (`2n - 1`, `n + 1`, `n - 2`); `g = memo(f)` trap; cache key of every changing argument; slicing makes `Θ(n²)`; exponential vs memoized linear; pairs loop `n(n-1)/2`; bottom-up tables | §2.3 generator bullets, caution, tracing paragraph; §3.2 table, memo listings, bullets, time-saver, shortcuts, caution |
| 10 Gleam (10-26) | no `if`; `let` shadowing; `/` and `%` toward 0, by-zero gives 0; float operators; `<>`; structural `==`; exhaustive `case`, alternatives `|`, `[x, y, ..rest]`, multi-subject case with `_, _`; guards vs new bindings; record update and field access; thunks; `|>` and general `use` desugaring | §5.1 bullets, listing, caution, bullets after the library table |
| 11 Immutable data, interpreters (11-02) | `list.fold` argument order; `result.all`; prepend + reverse vs `list.append`; Animator `Expr`/`Value`/`Callable`/`Env`; operators as `Call(Var("+"), ...)`; eval of each form; `apply` arity check and parent `env`; `VData` vs `VList`; error order; which expressions are evaluated or applied; substitution under `Let` | §5.1 library table and bullets; §5.2 listings, bullets, figure, time-saver, `Add`/`If` paragraph |
| 12 Browsers (11-09) | DOM; MVU (Model, Msg, update, view, purity); single source of truth; client vs server | §5.3 |
| 13 SQL (11-16) | clause order; WHERE vs HAVING (bare column in HAVING); `MAX(COUNT(*))` illegal; mode by ORDER BY COUNT(*) DESC LIMIT 1; joins `m × k`; self-join `<` vs `!=`; ambiguous column; NULL comparisons, NOT IN with NULL, NOT EXISTS; NULL group, NULL sort order; COUNT(*) vs COUNT(col); empty-table aggregates; integer division toward 0, AVG float; LIKE `_`/`%`; SUBSTR/INSTR/ABS; UNION column rules; quotes; semicolons; output bars; ties at LIMIT; join-then-count; correlated top-k and its NULL trap; recursive WITH | §6.1 how-to, bullets, listing, shortcuts; §6.2 listing and caution |
| 14 Testing (11-23) | black/white box, partitions, regression, test doubles, mutation score, assert-tuple trap | §6.4 (marked outside the final's scope) |
| 15 Tracing, ethics (11-30) | trace decorator with `finally`; first wrong exit; confusion-matrix rates and the impossibility identity; k-anonymity on the joint tuple | §6.4 (marked outside the final's scope) |
| Final Review and finals | WWPD display rules (`str` vs `repr`, prompt shows nothing for `None`, containers use `repr`, f-strings use `str`, ERROR after partial output); generator expression evaluates its first iterable at once; filling blanks by type; non-mutating `Tree` rebuild vs local rebinding | §1.3 shortcuts and bullets; §6.3; §4.2 "Building a new tree without mutation" |

### Verification

- Python facts (precedence, `half(0)`, `None == False`, `isinstance(True, int)`, global `s += [2]` raising `UnboundLocalError`, `+=` aliasing, list-method returns, dict `RuntimeError`, the Final Review P3 generator expression `[50]` then `[]`, lazy `map` giving `-3`, `delay(map(print, ...))`, shared iterator, display rules, `super().m(self, x)` `TypeError`, registry ids `[0, 1, 2]`, `self.sold += 1`, print order, diamond `L:18`/`R:28`, `paste` `[0, 2, 8]`, `sums` `[28, 5, 1, 18]`, `one_cut(t, 15)`, `match` counts, `Link(1, 2)` assertion, local rebinding of `t`) run with `python3 -I` in the scratchpad: all as stated.
- SQLite 3.53.1: NULL group, NULL sort order, AVG 2.75, `-7 / 2 = -3`, double-quote fallback, UNION names and column-count error, `MAX(COUNT(*))` error, ambiguous column, WHERE alias, SUBSTR/INSTR/LIKE `'Lab__'`, empty aggregates, NOT IN with NULL, mode query, join-then-HAVING, NULL row kept by the top-2 query: all as stated.
- Gleam 1.14.0 with gleam_stdlib 1.3.1 (JavaScript target): `-7 / 2`, `-7 % 2`, `7 / 0`, `7 % 0`, `7.0 /. 2.0`, shadowing, `case` on a Bool, `if` rejected by the compiler, `[x, y, ..rest]`, `[first, ..]`, `head(tail(twos())()) = 4`, `head(tail(tail(twos())())()) = 8`, `|> And`, `use x <- all_next(...)`, user `use` callback, structural `==`, record field access and update, `result.all`, `list.fold` reverse, curried `fn`: all as stated.
- Build: `python -B scripts/ink_figures.py` (19 pages); a draft `pdflatex` pass reports no overfull box. `python -B scripts/check_handout.py semesters/2026-fall/cs61a/finals/cheat-sheet-guide`: 0 findings. `python -B scripts/check_finals.py`: exit 0 (172 PDFs opened, 18 practice exams with matching question numbers). `python -B scripts/verify_all.py semesters/2026-fall/cs61a/finals/cheat-sheet-guide`: 0 findings. All 19 pages viewed at 100 dpi and the figure at 240 dpi; PNGs deleted.
- Cold read: done by the author against writing-core and the review rubric (forward references removed: no `Tree`, `c.bump()`, `tally`, `shrink`, `head`/`tail`, `Call`/`And` or toy-evaluator constructor is used before it is defined on the sheet). No separate fresh-context reviewer was run in this pass.
