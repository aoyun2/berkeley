# Packet Audit: STAT 20 Week 9 — Bootstrapping and hypothesis tests (`2026-10-19-bootstrapping-hypothesis-tests`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Bootstrap & percentile intervals: asks how to find uncertainty for a sample median without an SE formula, introduces $n$-draw with-replacement resampling on $100$ response times, proves $E(\bar X^\ast) = \bar x$ and $\mathrm{SE}(\bar X^\ast) = \hat\sigma/\sqrt{n}$, shows the inked percentile CI figure, and flags bootstrap failure cases.
  - §2.2 Hypothesis tests: moves from $62/100$ heads and Arbuthnot's $82$-year coin check to define $H_0$, $H_A$, test statistic, null distribution, $p$-value, $\alpha$, point nulls (`infer`), $\chi^2$ distance, and what a $p$-value is not.
- **Figures:** One hand-inked (`figure-ink`) chart: bootstrap sampling distribution of means with shaded $95\%$ percentile interval $[17.44, 19.38]$.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- Bootstrap taught as "what we would do if we had the population", test as "what a fair coin does"; the two are then contrasted by what is in the box. Content, proposition, figures, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.
