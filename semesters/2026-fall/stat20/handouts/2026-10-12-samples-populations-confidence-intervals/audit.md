# Packet Audit: STAT 20 Week 8 — Samples, populations, and confidence intervals (`2026-10-12-samples-populations-confidence-intervals`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Populations, samples, and sampling distributions: contrasts a class census ($N = 527$) with a biased front-row sample ($\bar x = 1.77$), defining parameters vs.\ statistics and distinguishing population, empirical, and sampling distributions.
  - §2.2 Bias, variability, and error sources: proves the MSE decomposition $E[(\hat\theta - \theta)^2] = \mathrm{SE}^2 + \mathrm{bias}^2$ and pairs a sampling-density diagram with a compact table of selection, non-response, measurement, and sampling errors.
  - §2.3 Confidence intervals: derives $\bar x \pm z^\ast s/\sqrt{n}$ and $\hat p \pm z^\ast\sqrt{\hat p(1-\hat p)/n}$, illustrates $20$ repeated $95\%$ intervals around $\mu = 87.6$, and guards against the four common interpretation mistakes.
- **Figures:** Two hand-inked (`figure-ink`) diagrams: (1) bias vs.\ variability sampling densities; (2) twenty $95\%$ confidence intervals around $\mu = 87.6$.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- Taught from what is fixed and what varies; the interval comes from the remark that "x-bar is close to mu" and "mu is close to x-bar" are the same statement. Bias and variability as two separate ways to be wrong. Content, theorems, proofs, figures and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
