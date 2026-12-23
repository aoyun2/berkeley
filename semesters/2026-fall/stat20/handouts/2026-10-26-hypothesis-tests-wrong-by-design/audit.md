# Packet Audit: STAT 20 Week 10 — Hypothesis tests II & wrong by design (`2026-10-26-hypothesis-tests-wrong-by-design`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Permutation tests: compares $40/257$ vs.\ $34/1384$ deaths on Gilbert's hospital shifts where $H_0$ fixes no single ticket proportion, motivates label shuffling under exchangeability, and presents two-sided doubling + CPR example.
  - §2.2 Decision errors & power: introduces the $2\times 2$ error table, places the inked $\mathcal{N}(0,1)$ vs.\ $\mathcal{N}(2.8,1)$ cutoff diagram before prose reading it, and proves the cutoff trade-off proposition.
  - §2.3 Wrong by design: explains post-hoc one-sided switching and proves $P(\ge 1\text{ false positive}) = 1 - (1-\alpha)^m$.
- **Figures:** One hand-inked (`figure-ink`) density plot: null vs.\ alternative Normal curves with Type I ($\alpha$), Type II ($\beta$), and power ($1-\beta$) regions shaded.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- Permutation test taught by dealing cards to the shifts, errors by one cutoff between two overlapping curves, multiple testing by what the 5% promise is about. Content, propositions, proofs, figures, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
