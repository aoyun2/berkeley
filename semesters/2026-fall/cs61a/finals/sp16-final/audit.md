# Spring 2016 final

## Scheme questions (2026-12-10)

Compared with the posted Spring 2016 final. All 11 questions are present. Question 7 is the Scheme `iota` question, converted to Gleam, including the tail-recursive helper. Question 11, the stream question, is kept and marked outside Fall 2026 scope.

## This semester's Link and Tree (2026-12-10)

- The reference uses `Link.empty = ()` and `Tree` with `branches`. `is_leaf(t)` is a function. `__getitem__` indexes the rest and lets `()` raise `IndexError`. `tree_search` walks `branches`.
- Rebuilt both PDFs with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on the exam and the solutions: 0 findings.
