# Next steps (2026-12-22)

Read `CLAUDE.md`, `standards/writing-core.md`, `standards/voice-anchors.md`, `standards/handout-standard.md`, then `handoff/briefs/handout_brief.md`. Commits: author `Aoyun <70720711+aoyun2@users.noreply.github.com>`.

Never commit `course.toml`, `materials/`, `log.md`, `due.py`, textbook PDFs, `.cursor/`, `__pycache__/`, `scripts/exercise_pages/stat20_extras/`, `scripts/exercise_pages/build_cs61a_weekly.py`, `scripts/exercise_pages/cs61a_weekly_problems.py`, or the CS 61A weeks 1-4 `exercises.html`.

Before every push: `python -B scripts/terms.py --check`, `python -B scripts/check_finals.py`, and `python -B scripts/verify_all.py semesters/2026-fall` must all report 0 findings.

## The current work: how ideas are introduced

The standing rules in `standards/` are the base. From Tom Leinster's *Galois Theory* notes (arXiv:2408.07499) take only the useful habits: the reader reaches an idea by a calculation before the definition; one sentence on how to think of a new symbol; the natural wrong guess, tested and repaired; the reason before an unusual proof step; quick exercises; links on the words of a sentence. Do not take his commentary, asides or chattiness. Prerequisites stay in Section 1, and long proofs keep numbered steps.

**Done:** Math 110 week 8 (`2026-10-19-generalized-eigenvectors-jordan`), the reference handout.

**Not started:**
1. The other thirteen Math 110 weekly handouts.
2. The fifteen Math 54 weekly handouts.
3. The Stat 20 weekly handouts, with Stat 20's code conventions (`df |> summarize(...)`, never `df$col`).
4. The CS 61A weekly handouts.

The mathematics in Math 110 and Math 54 was audited against each course's core ideas in December (`handoff/audits/`), so those rewrites change the exposition and keep the content.

## For each folder

1. Read the whole handout. List its targets, results, examples and figures.
2. Fix each opening that announces its idea, and each proof that hides its reasons. Leave what already works. Keep the figures, exercises and every `\target`.
3. Compare the lists. Nothing may be missing.
4. Build with `python -B scripts/ink_figures.py <folder>/handout.tex` (and `solutions.tex`).
5. Run `python -B scripts/check_handout.py <folder>`, and look at every page.
6. Add an entry to `audit.md`, and commit only that folder.

`templates/handout.sty` now leaves smaller forced gaps before headings and theorems. A packet picks up the change when it's rebuilt.
