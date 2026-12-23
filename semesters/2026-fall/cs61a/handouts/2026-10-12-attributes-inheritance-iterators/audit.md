# Packet Audit: CS 61A Week 8 — Attributes, Inheritance, and Iterators (`2026-10-12-attributes-inheritance-iterators`)

- **Scope:** Week 8: object references and fluent chaining, `@property` computed attributes, single and multiple inheritance (MRO and `super()`), the iterator protocol (`iter`, `next`, `StopIteration`, `__iter__`/`__next__`), and lazy built-in iterators (`map`, `filter`, `zip`).
- **Story Line:**
  - Object chains and `@property` bridge basic classes to reusable hierarchies (`Account` $\leftarrow$ `AuditedMixin`, `FeeMixin` $\leftarrow$ `CheckingAccount`) resolved deterministically by MRO.
  - Iterators unify iteration over disparate containers under one lazy `next`/`StopIteration` cursor model.
  - Figures: preserved V4-inked `CheckingAccount` MRO diamond diagram and added V4-inked shared vs.\ independent iterator cursor diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`) in Python 3, compiled via `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, crisp inheritance/MRO and lazy-iterator diagrams, `0 findings`).

## 2026-12-23: Leinster pass

- Inheritance taught from where the lookup starts (at the object), iterators from what a for loop has to ask. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.
