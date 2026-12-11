# Fall 2023 final

## Scheme questions (2026-12-10)

Compared with the posted Fall 2023 final. All 9 questions are present. Questions 5, 6, and 7 are the Scheme questions, converted to Gleam, including every lettered part and the unscored `bigger_first` blank. Question 9(a) is the Fibonacci stream, converted to Gleam.

## Fall 2026 Gleam names (2026-12-10)

- `panic` is gone. An empty `WaitList` head is `0`, and its tail is `fn() { Empty }`. An empty list in `first_elem` is `0`. The multiple-choice line uses `list.zip` where it previously named `list.prepend`.
- Rebuilt with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on `exam.tex` and `exam.pdf`: 0 findings.
