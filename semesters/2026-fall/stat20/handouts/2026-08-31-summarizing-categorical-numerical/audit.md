# Packet Audit: STAT 20 Week 2 — Categorical and numerical summaries (`2026-08-31-summarizing-categorical-numerical`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Categorical summaries: opens with the $100$-student office-hours counts ($36/60$ vs.\ $36/50$) to motivate joint, marginal, and conditional proportions, association, and bar chart position modes.
  - §2.2 Numerical summaries: opens with five workers plus an owner ($500$ thousand outlier) to motivate proving mean/median optimality (\ilink{thm-center}{Mean and median as best guesses}) and linear rescaling (\ilink{prop-affine-center-spread}{Linear rescaling of mean and SD}), alongside IQR, outliers, and four plot shapes.
- **Figures:** Two hand-inked (`figure-ink`) 4-panel figures: (1) contingency bar positions (`geom_bar`, `dodge`, `fill`, swapped $x$/`fill`); (2) histogram, density+rug, box plot, violin plot of 30 right-skewed commute times.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, `check_handout.py` (`0 findings`), visual inspection at 100 DPI and 240 DPI, Python numerical check on `P1`--`P6`.
- **Cold-Read Rubric (1--6):** PASS (story-first running-text openings with no `qbox`, $100$-student office-hours counts and $5$-worker outlier case before theorems and proofs, explicit proofs on both results, 100/240 DPI verified).

## 2026-12-23: Leinster pass

- Categorical part built on one count (36) divided by three different groups; numerical part on moving a marker along the number line, which gives the median by counting sides and the mean by adding distances, and explains the effect of an outlier. Content, targets, figures, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
