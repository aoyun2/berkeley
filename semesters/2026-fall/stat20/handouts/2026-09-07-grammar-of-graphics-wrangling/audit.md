# Packet Audit: STAT 20 Week 3 — Grammar of graphics and data wrangling (`2026-09-07-grammar-of-graphics-wrangling`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Grammar of graphics: opens with two contrasting R bugs (`geom_point(color = species)` vs.\ `aes(color = "blue")`) to force the rule separating column mappings inside `aes()` from fixed styles inside `geom_*()`.
  - §2.2 Data wrangling with `dplyr`: opens with the broken order `summarize(...) |> group_by(track)` to motivate tracing intermediate tables and proving verb-reordering rules (\ilink{thm-verb-order}{Valid reordering of dplyr verbs}).
- **Figures:** Two hand-inked (`figure-ink`) 2x2 Z-flow diagrams: (1) four-layer `ggplot2` stack; (2) split-apply-combine trace on the `boats` harbor log.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, `check_handout.py` (`0 findings`), visual inspection at 100 DPI and 240 DPI, Python numerical check on `P3`--`P4`.
- **Cold-Read Rubric (1--6):** PASS (contrasting R error openings with no `qbox`, explicit proofs on `dplyr` verb commutativity, crisp Z-flow inked diagrams, 100/240 DPI verified).

## 2026-12-23: Leinster pass

- Plotting taught from two wrong programs and the one rule that explains both; dplyr from the table after every verb. The pipeline figure had six boats, a wrong weight for Dune and a wrong ferry average, while the text said seven rows; it is redrawn with the seven boats used in Week 4. The theorem on reordering verbs now follows the pipeline.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
