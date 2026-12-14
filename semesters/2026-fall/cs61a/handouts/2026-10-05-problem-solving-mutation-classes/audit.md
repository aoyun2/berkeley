# Packet Audit: CS 61A Week 7 — Problem Solving, Mutation, and Classes (`2026-10-05-problem-solving-mutation-classes`)

- **Scope:** Week 7: list/dict mutation and aliasing (`is` vs.\ `==`, shallow copies, `+=` vs.\ `+`, shared defaults), local state (`nonlocal`), classes/instances/attributes/methods, `__str__` vs.\ `__repr__`, and blank-filling problem-solving workflow.
- **Story Line:**
  - Mutation & aliasing explain why shared containers change across variables and motivate box-and-pointer tracking.
  - `nonlocal` handles persistent enclosing scalar state, leading naturally into classes as a cleaner bundle of data and methods.
  - Figures: preserved V4-inked aliasing/identity diagram and added V4-inked instance-vs-class attribute lookup diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), written in OTIS Excerpts walkthrough pacing with 6 original problems (`P1`--`P6`) verified in Python 3 and compiled via `scripts/ink_figures.py`.
