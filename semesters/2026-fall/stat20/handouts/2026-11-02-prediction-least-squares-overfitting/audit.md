# Packet Audit: STAT 20 Week 11 — Prediction, least squares, and overfitting (`2026-11-02-prediction-least-squares-overfitting`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Prediction & baseline: uses morning-section survey errors to define regression vs.\ classification, train/validation/test splits, and prove expected squared baseline error $(1+1/n)\sigma^2$.
  - §2.2 Least squares & parallel lines: derives OLS via partial derivatives, places the inked 3-district parallel-lines rent plot before explaining dummy encoding, and proves zero-sum residuals and bounded training $R^2 \in [0,1]$ (contrasted with negative test $R^2$).
  - §2.3 Polynomials & overfitting: places the inked train-vs-test MSE degree curve first, then proves training RSS monotonicity for nested models.
- **Figures:** Two hand-inked (`figure-ink`) plots: (1) 3-district parallel-lines rent model; (2) polynomial degree $d = 1..12$ training vs.\ test MSE overfitting curve.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- Built on one suspicion (a rule judged by the data that produced it), which leads to the split and later to overfitting; indicators explained as questions answered by 0 and 1; overfitting through the polynomial that passes through every point. Content, theorems, proofs, figures, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
