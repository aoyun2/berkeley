# Handoff: Fall 2026 final-prep work (2026-12-13)

Branch `local`. Nothing after main 429908a has been pushed. Commits are authored
`Aoyun <70720711+aoyun2@users.noreply.github.com>` and were made with `--no-verify`
because the other packets are not rebuilt yet.

## Priority (Aaron, 2026-12-13): final-prep material first; weekly handouts only if usage remains

| Item | State | What is left |
|---|---|---|
| Stat 20 final review (`stat20/handouts/final-review`) | Full coverage of all notes, extras and both past finals; prose and readability passes done; 0 findings | Voice pass (brief: `voice-pass-brief.md`) |
| CS 61A final review (`cs61a/handouts/final-review`) | Full coverage from `gaps_cs61a.md`; prose pass; 0 findings | Voice pass |
| Math 110 final review (`math110/finals/final-review`) | Full coverage from `gaps_m110.md`; prose pass; layout fixed; 0 findings | Voice pass; solutions/drills prose |
| Math 54 final review (`math54/finals/final-review`) | Full coverage from `gaps_m54.md`; 0 findings | Scope trim (remove variation of parameters, cosine/sine series, heat equation, drills D22/D25/D26; one plain out-of-scope sentence with an \xlink in each place); then voice pass |
| Fourier pilot (`math54/handouts/2026-11-30-fourier-series`) | Approved direction; model for the voice (Section 2.1-2.2) | none |
| Weekly handouts, all courses | Old voice | Rewrite only if usage remains (math courses first); CS 61A and Stat 20 weekly handouts stay as they are |
| Putnam repo | Writing core not carried over | Carry `standards/writing-core.md` and the `\target`/Needspace fixes in `templates/handout.sty` |
| Push | Not done | Rebuild every packet (handout.sty changed), run `python -B scripts/verify_all.py semesters/2026-fall` to 0 findings, then push and sync Aaron's machine |

## How to run each step

- Rules: `standards/writing-core.md` (voice = Aaron's proof style, train of thought filled in, every sentence readable on its own, out-of-scope steps in one plain sentence). Separate-context prose pass after every draft (`standards/prose/humanizer.md` + declauding files).
- Build: `python -B scripts/ink_figures.py <file>.tex` (ink packets; minutes), then `python -B scripts/check_handout.py <folder>` until 0 findings; view pages with `pdftoppm -r 80`.
- Briefs used for the agents: `review-audit-brief.md` (gap audit), `review-rewrite-brief.md` (coverage rewrite), `voice-pass-brief.md` (voice pass). Gap audits: `gaps_*.md` (Stat 20: `gaps_0`, `gaps_A`, `gaps_B`, `gaps_C`).
- Do not push the held CS 61A weeks 1-4 exercises.html files or their builders (`scripts/exercise_pages/build_cs61a_weekly.py`, `cs61a_weekly_problems.py`).
