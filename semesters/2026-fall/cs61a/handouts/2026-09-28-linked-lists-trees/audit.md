# Packet Audit: CS 61A Week 6 — Linked Lists and Trees (`2026-09-28-linked-lists-trees`)

- **Scope:** Week 6: \cd{Link} representation and non-mutating recursion, in-place \cd{Link} mutation (\cd{first} vs.\ \cd{rest}), \cd{Tree} structure and recursive patterns, in-place \cd{Tree} mutation, and \cd{BinTree}.
- **Story Line:**
  - Linked lists solve constant-time front linking and localized relinking via `first` and `rest` attributes.
  - Trees generalize one-successor chains to arbitrary branch lists, pairing leaf base cases with branch-level recursion.
  - Figures: preserved V4-inked `cycle(a)` pointer-rewiring diagram and added V4-inked `Tree` root/internal/leaf structure diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), written in OTIS Excerpts walkthrough pacing with 6 original problems (`P1`--`P6`) verified in Python 3 and compiled via `scripts/ink_figures.py`.
