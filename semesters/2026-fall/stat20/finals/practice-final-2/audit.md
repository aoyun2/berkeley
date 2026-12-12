# Practice final 2

Original questions on $R^2$, a change of currency, overfitting, precision, study design, Simpson's paradox, difference-in-differences, matching, and common support. The posted Fall 2025 and Spring 2026 finals, and the course quizzes, supplied the skill list. No question text is copied from those sources.

## Check (2026-12-10)

- Four training rows $(1,2),(2,3),(3,5),(4,6)$. Slope $7/5=1.4$, intercept $0.5$, residual sum of squares $0.20$, total sum of squares $10$, $R^2=0.98$.
- Difference-in-differences: $(36-30)-(42-40)=4$.
- One-to-one matching of 8 treated students uses 8 of 30 untreated students and leaves 16 rows.
- Questions 1--12 on the exam match Q1--Q12 in the solutions.

## Rebuild at the difficulty of the official finals (2026-12-11)

- Model and format as in practice final 1: the official Fall 2025 and Spring 2026 finals and keys; five sections; single-answer and select-all multiple choice with (A)-(E); four short-answer questions (ggplot2 code, a dplyr pipeline, test R^2 and RMSE, a logistic probability and boundary); hand-computable numbers.
- The 12 earlier questions are kept as hardened Q1-Q12 on the same skills: R^2 of a line that is not refit on a new row (negative), unit changes in both x and y, choosing a degree by test MSE and why the chosen test MSE is optimistic, the flag-everything classifier, what must change when the cutoff is lowered, a lottery among applicants, a coin-flip offer with non-attenders, matching on a measured vs an unmeasured confounder, Simpson's paradox with computed overall means, difference-in-differences with a pre-period that breaks parallel trends, matching with replacement (distinct rows, weights, ATT), no common support. Added Q13-Q26 on summarization, probability, and generalization. No question or context repeats one from the official exams.
- Checks (Python): Q1 RSS 12.45, TSS 10, R^2 = -0.245 (refit line 1.9 + 0.7x, R^2 0.49); Q9 overall means 86.67 and 72.75; Q15 0.5 + 0.4 - 0.7 = 0.2 = 0.5 x 0.4; Q16 0.8^3 x 0.2 = 0.1024; Q17 E = 810, SD = 9; Q18 112/220; Q22 P(X >= 21 | Binomial(50, 0.3)) = 0.0478; Q26 h = 0.5, boundary 30 km. `exam.tex` and `solutions.tex` built twice with pdflatex.

## 2026-12-12 solutions voice pass

- "An honest number" (candour tell) rewritten; Q4 ending no longer a moral; working rewritten with "we"/"you".
- Rates: before we 0.0, you 0.0; after we 7.4, you 3.2, mean 14.8, 26% short ("Answer: X." lines).

Commands: `python -B scripts/check_prose.py` on each changed .tex (rates below), `python -B scripts/check_handout.py <folder>`, `python -B scripts/terms.py --check` (0 findings), `python -B scripts/check_finals.py`, builds with `bash /tmp/wt/build.sh`. Unverified: rates are measured by check_prose's heuristic, which drops prose after an escaped `\$` and counts run-in labels and display lead-ins as short sentences; the short-sentence and mean-length figures that sit outside dossier 7.7 come from those labels, "Answer: X." lines in solutions, and math lead-ins. Solutions have 0 questions by design (answers, not prose).
- Metaphors replaced with the literal statement (e.g. "pushes the ratings up" -> "makes the ratings too high"; "the RMSE tells us" -> "from the RMSE").
