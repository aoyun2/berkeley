# Packet Audit: CS 61A Week 6 — Linked Lists and Trees (`2026-09-28-linked-lists-trees`)

- **Scope:** Week 6: \cd{Link} representation and non-mutating recursion, in-place \cd{Link} mutation (\cd{first} vs.\ \cd{rest}), \cd{Tree} structure and recursive patterns, in-place \cd{Tree} mutation, and \cd{BinTree}.
- **Story Line:**
  - Linked lists solve constant-time front linking and localized relinking via `first` and `rest` attributes.
  - Trees generalize one-successor chains to arbitrary branch lists, pairing leaf base cases with branch-level recursion.
  - Figures: preserved V4-inked `cycle(a)` pointer-rewiring diagram and added V4-inked `Tree` root/internal/leaf structure diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`) in Python 3, compiled via `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, clear box-and-pointer and tree figures, `0 findings`).

## 2026-12-23: Leinster pass

- Taught from "a list is a first item and a smaller list": the code then has the same shape as the data. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
