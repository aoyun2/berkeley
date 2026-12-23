# Packet Audit: CS 61A Week 10 — Functional Programming and ADTs (`2026-10-26-functional-programming-adts`)

- **Scope:** Week 10: Gleam immutable bindings, integer/float/string operators, custom algebraic data types (\cd{pub type}), exhaustive \cd{case} pattern matching, tuples and record updates, closures/lazy streams, pipelines (\cd{|>}), and \cd{use} desugaring.
- **Story Line:**
  - Contrast runtime dynamic failures with static type checking, immutability, and exhaustive pattern matching.
  - Figures: V4-inked `Shape` ADT variant dispatch diagram and V4-inked `use` callback desugaring diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`) against Gleam semantics, compiled via `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, `Shape` ADT and `use` desugaring diagrams, `0 findings`).

## 2026-12-23: Leinster pass

- Taught from what the compiler can check before the program runs and what the language gives up for it. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
