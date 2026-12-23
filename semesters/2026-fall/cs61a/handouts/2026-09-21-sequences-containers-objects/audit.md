# Packet Audit: CS 61A Week 5 — Sequences, Containers, and Objects (`2026-09-21-sequences-containers-objects`)

- **Scope:** Week 5: lists, slicing, list mutation vs.\ new-list operations, tuples, dictionaries, comprehensions, built-in sequence functions, building all recursive solutions, and sequence-split recursion, plus a dot-notation bridge to objects.
- **Story Line:**
  - Opening: moving from single scalar values to ordered sequences and keyed containers requires distinguishing in-place mutation from non-mutating expressions, and position indexing from key lookup.
  - Figures: V4-inked indexing/slicing pipeline diagram and V4-inked list-position vs.\ dictionary-key lookup diagram.
  - Recursive bridge: replacing counting outcomes (`1`/`0`/`+`) with solution-building (`[[]]`/`[]`/`+`) and branching over string splits `s[:k]` + `s[k:]`.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`) in Python 3, compiled with `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, crisp V4-inked aliasing and recursion figures, clean code/list alignment, `0 findings`).

## 2026-12-23: Leinster pass

- Taught from a three-line program (a slice does not follow a change), and "list every solution" derived from the counting recursion by asking what one, zero and plus become. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
