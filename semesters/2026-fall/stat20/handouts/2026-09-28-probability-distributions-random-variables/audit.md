# Packet Audit: STAT 20 Week 6 — Probability distributions and random variables (`2026-09-28-probability-distributions-random-variables`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Random variables, PMFs, and step-function CDFs: uses three coin tosses to define $X : \Omega \to \mathbb R$, builds the PMF and cumulative step function side-by-side, and derives interval reading rules from jumps $F(x_k) - F(x_k^-)$.
  - §2.2 Named discrete distributions: compares the six standard models (Discrete Uniform, Bernoulli, Binomial, Hypergeometric, Geometric, Poisson) and contrasts $\mathrm{Bin}(10, 0.6)$ against $\mathrm{HG}(30, 18, 10)$ visibly in a paired bar plot.
  - §2.3 Distribution functions in R: maps mathematical cutoffs to \cd{d}/\cd{p}/\cd{q}/\cd{r} calls and flags \cd{dhyper(x, m, n, k)} and off-by-one \cd{pbinom} pitfalls.
- **Figures:** Two hand-inked (`figure-ink`) charts: (1) PMF + step-function CDF; (2) Binomial(10, 0.6) vs.\ Hypergeometric(30, 18, 10) bar comparison.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- The named distributions come from one box by changing how we draw and when we stop, instead of a list of six families; the binomial formula is derived from the orders for n = 4. Content, targets, figures, table, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
