# Packet Audit: STAT 20 Week 5 — Probability and computing chances (`2026-09-21-probability-computing`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Outcomes, events, and axioms: moves from one die roll to the $6\times 6$ two-dice grid to motivate probability axioms, prove complement/monotonicity/general-addition rules, and bound $P(A \cap B)$.
  - §2.2 Counting: derives permutations and combinations cleanly without over-explaining.
  - §2.3 Conditional probability, trees, and independence: uses two draws without replacement from $\fbox{R}\,\fbox{R}\,\fbox{B}\,\fbox{B}$ to motivate $P(B \mid A)$, the multiplication rule, the prosecutor's fallacy, and proving independence passes to complements.
  - §2.4 Box models: translates real random processes into $0/1$ box tickets and R `replicate(sample())`.
- **Figures:** Two hand-inked (`figure-ink`) diagrams: (1) $6\times 6$ two-dice grid ($A \cap B$ and $M = \max$); (2) two-draw without-replacement probability tree.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, verified via `check_handout.py` (`0 findings`), visual inspection at 100/240 DPI, Python verification on `P1`--`P6`. Cold-Read Rubric (1--6): PASS.

## 2026-12-23: Leinster pass

- Taught by counting cells, crossing out, and asking what was counted twice: the addition rule from the cell (6,6), combinations from the committee counted twice, conditional probability from crossing out outcomes. Content, theorems, proofs, figures and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
