# Packet Audit: STAT 20 Week 4 — Numerical associations and visualization (`2026-09-14-numerical-associations-visualization`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Numerical associations: starts from five students' work and study hours under unit changes to motivate standard units, Pearson correlation $r$, proof of bounds and scale invariance (\ilink{thm-corr}{Properties of the correlation coefficient}), and nonlinear zero-$r$ traps.
  - §2.2 Least squares: moves from subjective eye-fitted lines to minimizing squared vertical residuals and proving the closed-form slope and intercept (\ilink{thm-ls}{The least-squares line}).
  - §2.3 Data visualization: contrasts zero-$r$ summary blindness against visual pattern checking via Nathan Yau's cycle and reconstructs every element of a multi-layer `ggplot2` graphic.
- **Figures:** Two hand-inked (`figure-ink`) diagrams: (1) quadrant signs of $z_x z_y$ ($r = -0.75$) and symmetric U-curve ($r = 0$); (2) reconstructed `boats` scatter plot with per-port linear trends, legend, and annotation.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, `check_handout.py` (`0 findings`), visual inspection at 100 DPI and 240 DPI, Python numerical check on `P1`--`P6`.
- **Cold-Read Rubric (1--6):** PASS (five-student work/study case and quadrant geometry before formulas, explicit proofs on correlation properties and least squares, clean multi-layer `ggplot2` reconstruction plot, 100/240 DPI verified).
