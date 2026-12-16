# Fall 2023 final

## Scheme questions (2026-12-10)

Compared with the posted Fall 2023 final. All 9 questions are present. Questions 5, 6, and 7 are the Scheme questions, converted to Gleam, including every lettered part and the unscored `bigger_first` blank. Question 9(a) is the Fibonacci stream, converted to Gleam.

## Fall 2026 Gleam names (2026-12-10)

- `panic` is gone. An empty `WaitList` head is `0`, and its tail is `fn() { Empty }`. An empty list in `first_elem` is `0`. The multiple-choice line uses `list.zip` where it previously named `list.prepend`.
- Rebuilt with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on `exam.tex` and `exam.pdf`: 0 findings.

## Merge and plain-language key (2026-12-11)

- Merge: title "CS 61A Final, Fall 2023", subtitle "Structure and Interpretation of Computer Programs" (adaptation and Scheme-conversion tags removed).
- Key: replaced the "Contract and invariant" headings and the "Role and Invariant / Common Trap" table headers with plain ones ("Why it is correct", "A wrong choice and why"); rewrote the explanations of Q1 (why `copy = result` copies nothing, why the inner `[5, 1]` is a separate list), Q2 (why the bounds shift by `t.label`), Q3 (what each `Word` stores, and why `self.say` without parentheses fails), Q4 (the remainder-2 length test, the `skip` flag, why matching `pairs[0]` at the earliest position is safe, the `or` order in `max_pair_sum`), Q5 (what the stored function in `WaitList` is; "thunk" removed), Q6, Q7 (why `[[m]]` and `m + 2`), the AST question and the SQL trace. "Notice" removed from a caption and the trace.
- Run: 25 of 26 doctests passed directly; the 26th is the A+ `match`, whose key gives only blank (a): 9(b) blank (a) with the rest of `match` filled in reproduces the 6 printed pairings.
- Commands: `python3 -B scripts/ink_figures.py` on the changed exam and solutions sources; `python3 -B scripts/check_handout.py` on all finals sources; `python3 -B scripts/check_finals.py`. Every page of the rebuilt PDFs rendered at 80 dpi and inspected.
- Code answers: every complete Python answer in the key was executed against the exam's doctests (harness: exam reference classes, then the key's code, then `doctest` on each docstring); the A+ fragments were placed in the exam skeleton and run on the doctest inputs. The Gleam code was not changed in this pass (it was compiled and run in the 2026-12-10 final-review check).

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.

## Parity and correctness audit (2026-12-16)

- Exam and key match 1-to-1 (question numbers, subparts, point totals). All 26 doctests pass with the key's code; Q1 printed list, Q5 `shrink`, `twos`, Q6 A+ `bigger_first`, Q7 `part(12, 2)`, Q9(a) `fib` and 9(b) `match` were run (Gleam parts simulated in Python); the Q8 SQL was run in sqlite3. No defect found; nothing changed.
