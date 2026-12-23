# Next steps (2026-12-23)

Read `CLAUDE.md`, `standards/writing-core.md`, `standards/voice-anchors.md`, `standards/handout-standard.md`, then `handoff/briefs/handout_brief.md`. Commits: author `Aoyun <70720711+aoyun2@users.noreply.github.com>`.

Never commit `course.toml`, `materials/`, `log.md`, `due.py`, textbook PDFs, `.cursor/`, `__pycache__/`, `scripts/exercise_pages/stat20_extras/`, `scripts/exercise_pages/build_cs61a_weekly.py`, `scripts/exercise_pages/cs61a_weekly_problems.py`, or the CS 61A weeks 1-4 `exercises.html`.

Before every push: `python -B scripts/terms.py --check`, `python -B scripts/check_finals.py`, and `python -B scripts/verify_all.py semesters/2026-fall` must all report 0 findings.

## Where things stand

Every handout has been revised under `standards/writing-core.md`, with an entry for each week in `standards/topic-notes.md`.

- Stat 20 weeks 1-14, the weeks 9-12 review, and CS 61A weeks 1-15: openings and explanatory paragraphs were rewritten around the week's own problems and programs.
- Math 54 and Math 110: the general announcements ("In this section we ...") were replaced by sentences about the topic. Results, proofs, figures and exercises did not change. Math 110 week 8 was rewritten in full and is the reference for a new math handout.
- The final-review packets contain only problems, so they did not change.

No reader other than the author has read the revised text. When a passage is revised later, write or correct the week's topic note first, then read the whole handout before you change it.

## Formatting notes

- `\inlinecodetextsize` in a handout's preamble gives `\pycd`, `\rcd`, `\sqlcd` and `\gleamcd` the size of the surrounding text. The CS 61A formula sheet uses it too. The CS 61A exams and their solutions keep the smaller size. Inline code does not break across lines, so reword the sentence if the checker reports a right-margin overflow.
- Build with `python -B scripts/ink_figures.py`, then run `check_handout.py` on the PDF and look at every changed page.
