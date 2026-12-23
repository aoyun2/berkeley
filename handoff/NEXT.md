# Next steps (2026-12-22)

Read `CLAUDE.md`, `standards/writing-core.md`, `standards/voice-anchors.md`, `standards/handout-standard.md`, then `handoff/briefs/handout_brief.md`. Commits: author `Aoyun <70720711+aoyun2@users.noreply.github.com>`.

Never commit `course.toml`, `materials/`, `log.md`, `due.py`, textbook PDFs, `.cursor/`, `__pycache__/`, `scripts/exercise_pages/stat20_extras/`, `scripts/exercise_pages/build_cs61a_weekly.py`, `scripts/exercise_pages/cs61a_weekly_problems.py`, or the CS 61A weeks 1-4 `exercises.html`.

Before every push: `python -B scripts/terms.py --check`, `python -B scripts/check_finals.py`, and `python -B scripts/verify_all.py semesters/2026-fall` must all report 0 findings.

## The current work: teach each topic in its own way

Aaron, 2026-12-22: "Every single topic needs a unique methodology for teaching it because the core ideas, the foundational ideas, are unique." `standards/writing-core.md` was rewritten around this, and `standards/topic-notes.md` has an entry for each week.

An earlier pass (audit entries "Leinster pass", 2026-12-23) edited openings and added short exercises in Math 110 and Math 54. It improved many sentences but made the same kind of change everywhere, so those handouts still need the topic-by-topic treatment.

For each folder: read the whole handout; write or correct its topic note; decide what this topic needs and rewrite the text for it, keeping every result, figure, exercise and `\target`; build with `python -B scripts/ink_figures.py`; run `check_handout.py`; look at every page; record what was decided and why in `audit.md`.

`templates/handout.sty` now leaves smaller forced gaps before headings and theorems. A packet picks up the change when it's rebuilt.
