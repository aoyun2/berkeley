# Spring 2016 final

## Scheme questions (2026-12-10)

Compared with the posted Spring 2016 final. All 11 questions are present. Question 7 is the Scheme `iota` question, converted to Gleam, including the tail-recursive helper. Question 11, the stream question, is kept and marked outside Fall 2026 scope.

## This semester's Link and Tree (2026-12-10)

- The reference uses `Link.empty = ()` and `Tree` with `branches`. `is_leaf(t)` is a function. `__getitem__` indexes the rest and lets `()` raise `IndexError`. `tree_search` walks `branches`.
- Rebuilt both PDFs with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on the exam and the solutions: 0 findings.

## Merge and plain-language key (2026-12-11)

- Merge: title "CS 61A Final, Spring 2016". Removed from the exam and key (meta, not exam text): the "Fall 2026 scope" box and the "denser than a recent final / converted from Scheme" note, and the "Outside scope" tag on 4(c). The scope note is kept here: for a timed Fall 2026 run, skip Q1 (nonlocal state), Q4(a,c) (orders of growth), Q11 (lazy streams), and any part that changes existing `Link` nodes; the labels are topic matches for this older paper. In the 4(b) trap the empty list is `()` (local side), not `EmptyLink`.
- Key: "shadowing", "immutable", "hop" replaced; the `Organizer` paragraph now defines predicate and says why `labels_seen` is needed (the old text claimed the order of the two tests mattered); a broken sentence left by an earlier edit ("also that ...") rewritten; `tree_search` now says its output is in reverse visiting order, `Link(1, Link(5, Link(5)))` on the doctest, which the problem allows.
- Run: all `print_column` doctests pass; `tree_search` and `categorize` return the doctest labels in reverse order (allowed: "in any order"); the `N`-chain code with `N = 3` gives `L1.first is L1.rest.rest`.
- Commands: `python3 -B scripts/ink_figures.py` on the changed exam and solutions sources; `python3 -B scripts/check_handout.py` on all finals sources; `python3 -B scripts/check_finals.py`. Every page of the rebuilt PDFs rendered at 80 dpi and inspected.
- Code answers: every complete Python answer in the key was executed against the exam's doctests (harness: exam reference classes, then the key's code, then `doctest` on each docstring); the A+ fragments were placed in the exam skeleton and run on the doctest inputs. The Gleam code was not changed in this pass (it was compiled and run in the 2026-12-10 final-review check).

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.
