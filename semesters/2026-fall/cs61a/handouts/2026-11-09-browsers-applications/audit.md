# Packet Audit: CS 61A Week 12 — Browsers and Web Applications (`2026-11-09-browsers-applications`)

- **Scope:** Week 12: HTML/CSS/DOM element trees, event dispatch, Model--View--Update (`Model`, `Msg`, pure `view`, pure `update`), single source of truth, worked counter app, and client--server trust boundaries.
- **Story Line:**
  - Interactive pages differ from batch scripts by reacting continuously to user events while keeping display state synchronized with `Model`.
  - Figures: V4-inked DOM element tree with `on_click(Msg)` dispatch and preserved V4-inked MVU cycle diagram.
- **Provenance & Verification:** Adapted from the voice-passed CS 61A review notes (`e1324da`), stripped `qbox` Motivation boxes into running-text story openings, ran separate-context `humanizer` + `declaude_lint.py` pass (`handout.tex` and `solutions.tex`), verified 6 original problems (`P1`--`P6`), compiled via `scripts/ink_figures.py`, verified `check_handout.py` (`0 findings`), and visually inspected at 100 DPI and 240 DPI.
- **Cold-Read Rubric (1--6):** PASS (running-text story openings with no `qbox`, DOM event dispatch and MVU cycle diagrams, `0 findings`).

## 2026-12-23: Leinster pass

- Taught from one number shown in three places; MVU and the single source of truth follow from it. No content removed.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
