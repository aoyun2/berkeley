# Packet Audit: STAT 20 Week 7 — Expected value, variance, and the normal approximation (`2026-10-05-expected-value-variance-normal`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Expected value, variance shortcut, and tail sums: compares a fair die against a weighted die with identical mean $3.5$ to motivate variance, proves the shortcut $\operatorname{Var}(X) = E(X^2) - \mu^2$, and uses vertical vs.\ horizontal slices of the survival function to prove the tail-sum formula.
  - §2.2 Linear combinations and square root law: proves linearity of expectation, scaling/independent variance addition, and $\mathrm{SE}(S_n) = \sqrt{n}\sigma$ vs.\ $\mathrm{SE}(\bar X) = \sigma/\sqrt{n}$, illustrated with Law of Large Numbers paths.
  - §2.3 Normal curve and CLT: presents densities, standard units, the $68$--$95$--$99.7$ rule, and the CLT (noting MGF proof is beyond course scope).
- **Figures:** Two hand-inked (`figure-ink`) multi-part/curve plots: (1) survival function column vs.\ row slicing; (2) Law of Large Numbers cumulative proportions + standard Normal $68$--$95$--$99.7$ shaded curve (3 inked figures total).
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- Expected value from repeated play, the tail sum from being paid one dollar at a time, variance of a sum from two dice against one die doubled, square root law from the count and the proportion of heads. Content, theorems, proofs, figures and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
