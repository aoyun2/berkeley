# Next steps (2026-12-17)

Read `CLAUDE.md`, `standards/writing-core.md`, `standards/voice-anchors.md`, `standards/handout-standard.md`, then `handoff/briefs/handout_brief.md` (the bar every handout must meet). Commits: author `Aoyun <70720711+aoyun2@users.noreply.github.com>`.

Never commit `course.toml`, `materials/`, `log.md`, `due.py`, textbook PDFs, `.cursor/`, `__pycache__/`, `scripts/exercise_pages/stat20_extras/`, `scripts/exercise_pages/build_cs61a_weekly.py`, `scripts/exercise_pages/cs61a_weekly_problems.py`, or the CS 61A weeks 1-4 `exercises.html`.

Before every push: `python -B scripts/terms.py --check`, `python -B scripts/check_finals.py`, and `python -B scripts/verify_all.py semesters/2026-fall` must all report 0 findings.

## The rule driving the current work

Each section opens with the core idea of its topic, as the course's textbook and lecture notes motivate it, in the course's own vocabulary. Example: generalized eigenspaces. Not every operator is diagonalizable, but a basis can still be completed with vectors that $T-\lambda I$ sends to 0 after repeated application. Terms the textbook never uses ("shear" in Math 110, "coset", "fiber") and outside stories are defects.

## Done

- Math 110 weeks 8, 13, 14: rewritten under this rule.
- Math 110 weeks 1-14 and Math 54 weeks 1-10: rewritten and critic-reviewed.

## In progress when the session ended

1. **Math 110 weeks 1-7, core-idea fixes.**
   - The audits with FAIL lists and replacement openings are `handoff/audits/core_m110-w1.md` … `core_m110-w7.md`.
   - Apply each FAIL's replacement opening, replace the outside vocabulary, and delete nothing.
   - Week 5: use `ex-naturality-matrix` for the naturality example in every reference.
   - Keep Gershgorin disks in week 7, since they are in Axler 4e section 5D.
   - Some of these fixes may already be on `main`. Check each FAIL against the `.tex` first.
2. **Math 54 week 11** (`math54/handouts/2026-11-02-symmetric-svd-second-order`): finish the rewrite per `handout_brief.md`, then run a critic pass (`critic_brief.md`) and fix what it finds.

## Not started

3. Core-idea audits (`handoff/briefs/coreidea_brief.md`) for Math 110 weeks 9-12 and Math 54 weeks 1-10, then fix every FAIL.
4. Math 54 weeks 12-14 (undetermined coefficients, the eigenvalue method for systems, complex-eigenvalue systems): write, critic, fix. The Fourier-series week is the model.
5. Stat 20 and CS 61A weekly handouts: same pipeline, following each course's own code conventions (Stat 20: `df |> summarize(...)`, never `df$col`).
6. Lower the template's `\Needspace` before sections (now 20 lines) and before theorems and subsections (now 14), which leaves quarter-page gaps. Rebuild every packet and check for stranded headings.

Build a folder with `python -B scripts/ink_figures.py <folder>/handout.tex` (and `solutions.tex`), then run `python -B scripts/check_handout.py <folder>` and `python -B scripts/verify_all.py <folder>`. Look at every changed page.
