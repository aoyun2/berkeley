# Repository instructions

Read [the course standard](standards/course-standard.md) before creating or revising course material. For handouts and figures, also follow [the handout standard](standards/handout-standard.md). For code exercises, follow [the programming-exercise standard](standards/programming-exercise-standard.md). These documents are the authoritative requirements; do not duplicate their detailed rules here.

## Required workflow

1. Establish the course, week, source material, learning objectives, prerequisites, and applicable assignment rules. Record missing evidence rather than inventing coverage.
2. Preserve required mathematical and programming detail. Keep every course self-contained (define outside concepts on first use and name every cited result instead of bare `LADR`/`Nagle` numbers), follow the course's `course-profile.md` canonical notation table, keep Section 1 lean, and avoid AI writing tics, structural preview-and-recap narration, course-calendar leakage, or compliance filler (see handout-standard Sections 2 and 4).
3. Draw a V4-inked figure whenever an idea is geometric, dynamical, structural, or multi-step-state (never 3+ dense text-only pages when a visual model exists). Use `templates/figure-ink.sty` and [the LaTeX skill](.claude/skills/berkeley-latex/SKILL.md). Inspect every changed figure at both 240 DPI tight-crop zoom and 96–110 DPI full-page reading zoom.
4. Run `python -B scripts/verify_all.py` on every changed packet (and across `semesters/2026-fall` before finishing — `0 findings` required, also enforced automatically by `.githooks/pre-commit` and `.github/workflows/pages.yml` before deploy). Complete an independent cold-read pass against [the review rubric](standards/review-rubric.md) and record commands, rubric status, and results in the packet audit. Executing code without errors does not establish that an answer is correct.
5. Check the student-facing artifact for answer leakage and inspect the actual publication bundle. Apply the assignment restrictions in handout-standard section 5b; a hidden HTML element is still published content.
6. For packets using `figure-ink`, build with `python -B scripts/ink_figures.py <file>.tex` (and for plain packets, compile LaTeX twice with `.` first in `TEXINPUTS`: PowerShell `$env:TEXINPUTS = ".;$repoRoot\templates;"`). Inspect pages and remove compilation scratch files.
7. Review the diff and commit only task files. Do not treat this document as authorization to push, deploy, or publish solutions; follow the user's requested scope.
