# Berkeley Study Materials Workspace Rules

## Authoritative Standards
Before creating or editing course files, follow [CLAUDE.md](CLAUDE.md), [standards/writing-core.md](standards/writing-core.md), [standards/voice-anchors.md](standards/voice-anchors.md), [standards/course-standard.md](standards/course-standard.md) (Worst-Case Finals Blueprint), [standards/handout-standard.md](standards/handout-standard.md), [standards/programming-exercise-standard.md](standards/programming-exercise-standard.md), [standards/prose/humanizer.md](standards/prose/humanizer.md), and the declauding guides in `standards/prose/`. When prose rules conflict, [standards/writing-core.md](standards/writing-core.md) and [standards/voice-anchors.md](standards/voice-anchors.md) win.

## Course & Template Conventions
- **Pink vs. Formula Sheets:** Weekly handouts, Finals Practice compendia, and exams use the default Pink theme with rounded `pinkproblem` boxes for `\begin{prob}` (solution PDFs stay unboxed automatically). Formula Sheets (`finals/cheat-sheet-guide/handout.tex`) stay compact and non-Pink via `\usepackage[nopink]{handout}`.
- **Three-Layer Finals Architecture:** Keep Finals organized into (1) compact non-Pink Formula Sheets, (2) compact Pink Finals Practice problem compendia (`final-review/`), and (3) Practice & Mock Finals (`finals/*-final/`), rather than 70–100 page theory monoliths.
- **Math 110 Notation & Coverage:** Always write `\nul` and `\range` (never `\ker` or `\im`). Include $\det T = \prod_{i=1}^m \lambda_i^{d_i}$ and $|\det T| = \prod_{j=1}^n s_j$ on eigenvalue/determinant formula summaries, and never cite undefined results (such as Leibniz or Vandermonde formulas) without defining them in-course.
- **Math 54 Scope:** Omit variation of parameters, cosine/sine series, and the heat equation.

## Build, Verification & Git Hygiene
- **Pre-push gate:** `python -B scripts/verify_all.py semesters/2026-fall` must exit with `0 findings` before pushing. Run `python -B scripts/terms.py` after terminology/section updates.
- **Windows execution:** Run Python verification/build tools and write git commands with appropriate working-directory permissions (`TEXINPUTS` with `.` and `templates/` when invoking LaTeX directly).
- **Commit author:** `Aoyun <70720711+aoyun2@users.noreply.github.com>`.
- **Never commit:** `course.toml`, `materials/`, `log.md`, `due.py`, textbook PDFs, Python `__pycache__`, or the held CS 61A weeks 1–4 `exercises.html` pages and their builder scripts (`scripts/exercise_pages/build_cs61a_weekly.py`, `scripts/exercise_pages/cs61a_weekly_problems.py`).
