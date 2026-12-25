# Next steps (2026-12-23)

Read `CLAUDE.md`, `standards/writing-core.md`, `standards/voice-anchors.md`, `standards/handout-standard.md`, then `handoff/briefs/handout_brief.md`. Commits: author `Aoyun <70720711+aoyun2@users.noreply.github.com>`.

Never commit `course.toml`, `materials/`, `log.md`, `due.py`, textbook PDFs, `.cursor/`, `__pycache__/`, `scripts/exercise_pages/stat20_extras/`, `scripts/exercise_pages/build_cs61a_weekly.py`, `scripts/exercise_pages/cs61a_weekly_problems.py`, or the CS 61A weeks 1-4 `exercises.html`.

Before every push: `python -B scripts/terms.py --check`, `python -B scripts/check_finals.py`, `python -B scripts/verify_all.py semesters/2026-fall` and `python -B scripts/verify_all.py semesters/2027-spring` must all report 0 findings.

## Where things stand

Every handout has been revised under `standards/writing-core.md`, with an entry for each week in `standards/topic-notes.md`.

- On 2026-12-23 the explanatory text of all 58 weekly handouts and the Stat 20 weeks 9-12 review was revised under "The reader follows a search, not a result" in `standards/writing-core.md`. An earlier pass (18 to 22 December) had replaced most questions in the text by announcements. The questions, the attempts and the reasons for each tool are back, in new wording. Results, proofs, figures and exercises did not change.
- Math 110 week 8 was rewritten in full and is the reference for a new math handout.
- The text before 18 December is at commit `c333c1e`.
- The final-review packets contain only problems, so they did not change.

- On 2026-12-24 the titles, headings, box titles, step names and bold labels of all handouts and formula sheets were read as one list, and the ones that were slogans, questions or "label: explanation" were renamed. Clipped questions such as "What goes wrong?" were replaced by statements. The rule is "Titles and labels" in `standards/writing-core.md`, and `check_titles` in `scripts/check_handout.py` finds the common patterns.

No reader other than the author has read the revised text. When a passage is revised later, write or correct the week's topic note first, then read the whole handout before you change it.

## Math 52 and Math 53 (Spring 2027)

Both courses are self-study, without lectures. The text of both is Apostol, and Stewart, the department outline and old Berkeley exams supplement it. Week 1 of each course is the model for the form of the exercises: practice (P1, P2, ...), exercises from Apostol with their section and number (A1, A2, ...), and exam problems, all with solutions. The audit says where each exercise of the Apostol sections went. The week plans and sources are in `semesters/2027-spring/math52/course-profile.md` and `semesters/2027-spring/math53/course-profile.md`. A week counts as done when its folder has a built `handout.pdf` and `solutions.pdf` on `main` and a row in the course's `index.html`. Build every planned week whose Monday is at most nine days away. `\xlink{math52}{...}` and `\xlink{math53}{...}` resolve to the Spring 2027 folder, and all other courses to Fall 2026 (`\hb@semester` in `templates/handout.sty`).

## Formatting notes

- `\inlinecodetextsize` in a handout's preamble gives `\pycd`, `\rcd`, `\sqlcd` and `\gleamcd` the size of the surrounding text. The CS 61A formula sheet uses it too. The CS 61A exams and their solutions keep the smaller size. Inline code does not break across lines, so reword the sentence if the checker reports a right-margin overflow.
- Build with `python -B scripts/ink_figures.py`, then run `check_handout.py` on the PDF and look at every changed page.
- The checks need `pymupdf`, `numpy` and `opencv-python-headless`. `check_handout.py` runs `check_figures.py`, which finds lines that run into labels, shading that ends inside a label and labels that collide. It does not judge whether a figure is good. Make a sheet with `python -B scripts/check_figures.py --sheet out.png handout.pdf` and look at every figure on it.
