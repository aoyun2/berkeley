# Packet Audit: CS 61A Week 5 — Sequences, Containers, and Objects (`2026-09-21-sequences-containers-objects`)

- **Scope:** Week 5: lists, slicing, list mutation vs.\ new-list operations, tuples, dictionaries, comprehensions, built-in sequence functions, building all recursive solutions, and sequence-split recursion, plus a dot-notation bridge to objects.
- **Story Line:**
  - Opening: moving from single scalar values to ordered sequences and keyed containers requires distinguishing in-place mutation from non-mutating expressions, and position indexing from key lookup.
  - Figures: V4-inked indexing/slicing pipeline diagram and V4-inked list-position vs.\ dictionary-key lookup diagram.
  - Recursive bridge: replacing counting outcomes (`1`/`0`/`+`) with solution-building (`[[]]`/`[]`/`+`) and branching over string splits `s[:k]` + `s[k:]`.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), restructured in OTIS Excerpts walkthrough pacing with 6 original problems (`P1`--`P6`) verified by direct Python execution and compiled with `scripts/ink_figures.py`.
