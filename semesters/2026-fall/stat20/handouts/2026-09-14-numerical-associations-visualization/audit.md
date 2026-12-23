# Packet Audit: STAT 20 Week 4 — Numerical associations and visualization (`2026-09-14-numerical-associations-visualization`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Numerical associations: starts from five students' work and study hours under unit changes to motivate standard units, Pearson correlation $r$, proof of bounds and scale invariance (\ilink{thm-corr}{Properties of the correlation coefficient}), and nonlinear zero-$r$ traps.
  - §2.2 Least squares: moves from subjective eye-fitted lines to minimizing squared vertical residuals and proving the closed-form slope and intercept (\ilink{thm-ls}{The least-squares line}).
  - §2.3 Data visualization: contrasts zero-$r$ summary blindness against visual pattern checking via Nathan Yau's cycle and reconstructs every element of a multi-layer `ggplot2` graphic.
- **Figures:** Two hand-inked (`figure-ink`) diagrams: (1) quadrant signs of $z_x z_y$ ($r = -0.75$) and symmetric U-curve ($r = 0$); (2) reconstructed `boats` scatter plot with per-port linear trends, legend, and annotation.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, `check_handout.py` (`0 findings`), visual inspection at 100 DPI and 240 DPI, Python numerical check on `P1`--`P6`.
- **Cold-Read Rubric (1--6):** PASS (five-student work/study case and quadrant geometry before formulas, explicit proofs on correlation properties and least squares, clean multi-layer `ggplot2` reconstruction plot, 100/240 DPI verified).

## 2026-12-23: Leinster pass

- Correlation built from the sign of the product of deviations for five students, then freed from units; the regression line explained through what it predicts in SDs (regression to the mean), which the former text mentioned in a subordinate clause; the visualization part asks the reader to go from a chart back to its code. Targets, theorem, proofs, figures and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
