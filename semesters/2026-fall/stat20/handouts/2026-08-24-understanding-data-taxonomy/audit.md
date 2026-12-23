# Packet Audit: STAT 20 Week 1 — Understanding data and taxonomy (`2026-08-24-understanding-data-taxonomy`)

- **Scope:** `handout.tex`, `solutions.tex`.
- **Story Line:**
  - §2.1 Types of claims: starts from one concrete $40$-student office-hours gap ($84$ vs.\ $76$) to separate summary, generalization, prediction, and causal claims by what units and design each claim requires.
  - §2.2 Data frames and variable taxonomy: contrasts a $2 \times 2$ count summary of $144$ traffic stops against its $144$-row unit data frame, then builds the nominal/ordinal/discrete/continuous hierarchy (flagging digit identifiers such as \cd{zip\_code} as nominal).
  - §2.3 R basics: traces binding-time evaluation, single-class vector coercion, logical proportions, \cd{na.rm = TRUE}, and ordered factors.
- **Figures:** Two hand-inked (`figure-ink`) diagrams: (1) four claim types from observed data; (2) taxonomy of variables tree.
- **Checks:** Separate-context `humanizer` + `declaude_lint.py`, built via `ink_figures.py`, `check_handout.py` (`0 findings`), visual inspection at 100 DPI and 240 DPI (fixed leaf box spacing in Figure 2), Python numerical verification on `P1`--`P6`.
- **Cold-Read Rubric (1--6):** PASS (story-first running-text openings with no `qbox`, concrete $40$-student gap and $144$-stop table before formal taxonomy, code blocks aligned cleanly inside `prob` and running text, zero unlinked term/week references, 100/240 DPI verified).

## 2026-12-23: Leinster pass

- Taught from one table and four sentences about it (what would you need to have seen?), and from one data set written as two tables (what is one row?). The former text defined eight terms before using any. All targets, definitions, figures and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
