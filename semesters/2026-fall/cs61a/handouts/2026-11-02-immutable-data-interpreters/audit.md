# Packet Audit: CS 61A Week 11 — Immutable Data and Interpreters (`2026-11-02-immutable-data-interpreters`)

- **Scope:** Week 11: Gleam standard library (\cd{list}, \cd{Option}, \cd{Result}, \cd{Dict}), linear accumulator list builders, Animator AST (\cd{Expr}, \cd{Value}), immutable environments (\cd{Env}), \cd{eval}/\cd{apply} mutual recursion, lexical vs.\ dynamic scope, and evaluation error ordering / AST rewrites.
- **Story Line:**
  - Immutable collections and tail-recursive accumulators set up the data structures used to build the Animator interpreter.
  - Figures: preserved V4-inked `square(3 + 5)` AST diagram and V4-inked lexical-scope call-frame diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`) against Animator semantics, compiled via `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, Animator AST and lexical-scope diagrams, `0 findings`).

## 2026-12-23: Leinster pass

- Interpreter taught as doing what environment diagrams do by hand; the tree motivated by what the text does not show. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
