# Packet Audit: STAT 20 Week 12 — Logistic regression and classification (`2026-11-09-logistic-regression`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Binary targets & sigmoid: explains why linear probability models leave $[0,1]$, introduces the sigmoid $f(\eta) = (1+e^{-\eta})^{-1}$ placed before reading $\eta \ge 0 \iff \hat p \ge 0.5$, and proves the odds identity $\hat p/(1-\hat p) = e^\eta$ and unit-step odds multiplier $e^{b_j}$.
  - §2.2 Cross-entropy & `glm()`: introduces cross-entropy $H$, \cd{family = "binomial"}, and the \cd{type = "response"} / complete-separation caution.
  - §2.3 Confusion matrix & threshold trade-offs: presents Accuracy, MCR, Precision, Recall, imbalanced-class trap, and proves threshold monotonicity for recall and $\mathrm{TN}$.
- **Figures:** One hand-inked (`figure-ink`) sigmoid curve $f(\eta) = (1+e^{-\eta})^{-1}$ shading the $\eta \ge 0$ prediction region.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- The sigmoid is reached by walking one probability through odds and log-odds; coefficients interpreted with numbers in the middle and at the end of the scale; the loss from the penalty for being sure and wrong; precision and recall as the two conditional proportions of Week 2. Content, propositions, figures, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
