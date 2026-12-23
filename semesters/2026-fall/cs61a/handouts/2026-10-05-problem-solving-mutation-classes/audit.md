# Packet Audit: CS 61A Week 7 — Problem Solving, Mutation, and Classes (`2026-10-05-problem-solving-mutation-classes`)

- **Scope:** Week 7: list/dict mutation and aliasing (`is` vs.\ `==`, shallow copies, `+=` vs.\ `+`, shared defaults), local state (`nonlocal`), classes/instances/attributes/methods, `__str__` vs.\ `__repr__`, and blank-filling problem-solving workflow.
- **Story Line:**
  - Mutation & aliasing explain why shared containers change across variables and motivate box-and-pointer tracking.
  - `nonlocal` handles persistent enclosing scalar state, leading naturally into classes as a cleaner bundle of data and methods.
  - Figures: preserved V4-inked aliasing/identity diagram and added V4-inked instance-vs-class attribute lookup diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`) in Python 3, compiled via `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, clear frame/instance-lookup diagrams, `0 findings`).

## 2026-12-23: Leinster pass

- Mutation taught from one list with two names; local state from a call that returns different values for the same argument; methods from the missing argument. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
