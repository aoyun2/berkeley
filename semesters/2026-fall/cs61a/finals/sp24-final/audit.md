# Spring 2024 final

## Scheme questions (2026-12-10)

Compared with the posted Spring 2024 final. All 7 questions are present. Question 6 is the Scheme nested-list question, converted to Gleam, including blanks (a)--(c) and the unscored blank (d). Question 7 is Tree Swap, kept and marked outside Fall 2026 scope.

## Merge and plain-language key (2026-12-11)

- Merge: title "CS 61A Final, Spring 2024".
- Key: plain headings; "predicate", "ADT", "lazily", "truthy/falsy", "mutates" replaced by plain words; `upiter` described as "the items larger than every item before them".
- Run: 32 of 35 doctests passed directly; the other 3 belong to the A+ `swap`, run separately: the A+ `swap` with `'t', lambda i: '.branches[' + str(i) + ']'` gives the doctest tree and `b is n.branches[1]` is True.
- Commands: `python3 -B scripts/ink_figures.py` on the changed exam and solutions sources; `python3 -B scripts/check_handout.py` on all finals sources; `python3 -B scripts/check_finals.py`. Every page of the rebuilt PDFs rendered at 80 dpi and inspected.
- Code answers: every complete Python answer in the key was executed against the exam's doctests (harness: exam reference classes, then the key's code, then `doctest` on each docstring); the A+ fragments were placed in the exam skeleton and run on the doctest inputs. The Gleam code was not changed in this pass (it was compiled and run in the 2026-12-10 final-review check).

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.

## Parity and correctness audit (2026-12-16)

- Exam and key match 1-to-1; all 35 doctests pass; Q1 WWPD, 3(b)ii, 3(d) SQL (sqlite3), the `eights` A+ answer (simulated) and the `swap` A+ answer were run.
- Fixed in our explanations: 2(a)(b) said `not result and result[-1] < x` fails because both halves cannot be true (it raises `IndexError` on the first element); 3(a) "a a true value" typo; 3(c)(l,m) wrong-choice text named `max` as if it were the missing key (it is `str` / `lambda s: s`, run: returns '6-1'); 5(b) said `if` instead of `while` stops after removing only 2 (it returns `Tree(1, [Tree(3)])`, run).
- Rebuilt with `ink_figures.py`; `check_handout.py` 0 findings; `check_finals.py` passes.
