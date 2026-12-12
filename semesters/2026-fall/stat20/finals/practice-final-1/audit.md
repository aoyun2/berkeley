# Practice final 1

Original questions on claim type, variable type, a $2\times 2$ table, the binomial cdf, expectation, skewness, paired differences, a $p$-value, and a bootstrap percentile interval. The posted Fall 2025 and Spring 2026 finals, and the course quizzes, supplied the skill list. No question text is copied from those sources.

## Check (2026-12-10)

- Questions 1--12 on the exam match Q1--Q12 in the solutions.
- Arithmetic: $12/20=0.60$, $18/40=0.45$, expected payout $0.15\cdot 50+0.05\cdot 200=17.5$.
- `python -B scripts/check_finals.py` after the PDF build.

## Rebuild at the difficulty of the official finals (2026-12-11)

- Model: the official Fall 2025 and Spring 2026 Stat 20 finals and keys (stat20.berkeley.edu/fall-2026/extras/standalone, read with `pdftotext`, not committed). Format copied from them: sections Summarization, Probability, Generalization, Causation, Prediction; single-answer and select-all multiple choice with options (A)-(E); a few short-answer questions (R code, a computed probability as an expression, a short non-technical explanation); no calculator, so every number is chosen to be computable by hand.
- Difficulty: each question takes the hardest form those exams use for its skill and adds one more step (conditioning inside a two-way table built from percentages; SD of a sum of 400 payouts; conditional probability by counting with a condition that removes outcomes; hypergeometric vs binomial R code; a shift-and-scale of a skewed list; which simulations respect a paired design; infer's doubled one-sided tail; power by locating the cutoff in SE units; ATE in a lottery among entrants; parallel trends; coefficient count for a cubic interacted with a 3-level factor; test R^2 with the training-mean baseline; a two-feature logistic boundary; an exact bootstrap SD). No question or context repeats one from the official exams.
- The 12 earlier questions are kept as the hardened Q1-Q5, Q8, Q9, Q12-Q16 (same skill, harder form); 17 questions were added (29 in all). Every key gives the answer, the reasoning step by step, and why each tempting wrong option fails.
- Checks: every number recomputed in Python (`scipy`): Q9 Var = 2068.75, SD(total) = 909.7; Q10 3/27; Q11 1 - dhyper(0) = 0.5985 vs binomial 0.5695; Q14 2 x 18/1000; Q16 SE = 0.0384; Q17 cutoff 0.58225, z = -0.362, power 0.641; Q24 MSE 5.5, baselines 15 (training mean) and 14 (test mean); Q27 plug-in variance 9, SD 1.5; Q28 1/(1 + e^0.8) = 0.310. Student-facing R uses only Fall 2026 course calls. `exam.tex` and `solutions.tex` built twice with pdflatex; `scripts/check_finals.py` question-number check.

## 2026-12-12 solutions voice pass

- Answer lines kept answer-first; working rewritten with "we"/"you" where it reads the reasoning ("If you choose (C) ... you condition on ..."); "\$10" written as "10 dollars".
- Rates: before we 0.0, you 0.0 (683 words measured); after we 9.0, you 3.6 (2221 words), mean 13.5, 28% short ("Answer: X." lines).
- Verified: Q9 SD 909.7, Q11 0.599 / 0.570, Q17 power 0.643, Q25 0.269, Q28 0.310.

Commands: `python -B scripts/check_prose.py` on each changed .tex (rates below), `python -B scripts/check_handout.py <folder>`, `python -B scripts/terms.py --check` (0 findings), `python -B scripts/check_finals.py`, builds with `bash /tmp/wt/build.sh`. Unverified: rates are measured by check_prose's heuristic, which drops prose after an escaped `\$` and counts run-in labels and display lead-ins as short sentences; the short-sentence and mean-length figures that sit outside dossier 7.7 come from those labels, "Answer: X." lines in solutions, and math lead-ins. Solutions have 0 questions by design (answers, not prose).
- Metaphor replaced with the literal statement (Q13: "new samples of runners from that world" -> "from a population in which the null hypothesis is true").
