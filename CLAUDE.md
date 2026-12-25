# Repository instructions

This repository holds Aaron's Berkeley study materials across all semesters. Follow the four core standards below on every future course and packet so the quality is reproducible without micromanagement:

1. [Writing core](standards/writing-core.md) + [voice anchors](standards/voice-anchors.md): each topic is taught in the way its own central idea requires. Work out the topic first in [the topic notes](standards/topic-notes.md); there is no standard shape for a handout. Checked with [the 3-gate skill](.claude/skills/packet-3gate/SKILL.md) (Spine Lock $\to$ Blunt Student $\to$ Visual Razor).
2. [Programming-exercise standard](standards/programming-exercise-standard.md): the *USACO Guide* thinking/teaching model, `assets/site.css` Palatino monochrome styling inside the `.workbook`/`.code-cell` interactive layout, collapsible problem tables, and live Pyodide/WebR verification.
3. [Course standard](standards/course-standard.md): the **Finals & Exam-Prep Blueprint (Worst-Case Exam Standard)** — three-layer finals suites (`[nopink]` Formula Sheet + Pink Finals Practice + Pink Practice/Mock Finals) audited 1-to-1 against every weekly topic, trick, and edge case in `audit.md`.
4. [Handout standard](standards/handout-standard.md): Pink vs `[nopink]` templates, V4 ink figures, exam formatting, and anti-cutoff guards.

These documents are the authoritative requirements; do not duplicate their detailed rules here.

## Required workflow

1. Establish the course, week, source material, learning objectives, prerequisites, and applicable assignment rules. Record missing evidence rather than inventing coverage.
2. Preserve required mathematical and programming detail. Keep every course self-contained (define outside concepts on first use and name every cited result instead of bare `LADR`/`Nagle` numbers), follow the course's `course-profile.md` canonical notation table, keep Section 1 lean, and avoid filler and course-calendar leakage (see the writing core).
3. Draw a V4-inked figure whenever an idea is geometric, dynamical, structural, or multi-step-state (never 3+ dense text-only pages when a visual model exists). Use `templates/figure-ink.sty` and [the LaTeX skill](.claude/skills/berkeley-latex/SKILL.md). Attach shading, arrows and braces to named matrix cells and node anchors, never to guessed coordinates. Before the packet ships, open every sheet of `python -B scripts/check_figures.py --sheet <folder outside the repository>/fig.png <file>.pdf` and answer the questions in the handout standard ("Look at every figure before it ships"); a clean checker run does not replace this.
4. Run `python -B scripts/verify_all.py` on every changed packet (and across `semesters/2026-fall` before finishing — `0 findings` required, also enforced automatically by `.githooks/pre-commit` and `.github/workflows/pages.yml` before deploy). Complete an independent cold-read pass against [the review rubric](standards/review-rubric.md) and record commands, rubric status, and results in the packet audit. Executing code without errors does not establish that an answer is correct.
5. Check the student-facing artifact for answer leakage and inspect the actual publication bundle. Apply the assignment restrictions in handout-standard section 5b; a hidden HTML element is still published content.
6. For packets using `figure-ink`, build with `python -B scripts/ink_figures.py <file>.tex` (and for plain packets, compile LaTeX twice with `.` first in `TEXINPUTS`: PowerShell `$env:TEXINPUTS = ".;$repoRoot\templates;"`). Inspect pages and remove compilation scratch files.
7. Review the diff and commit only task files. Do not treat this document as authorization to push, deploy, or publish solutions; follow the user's requested scope.
