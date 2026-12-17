# Continue an interrupted handout rewrite

An earlier writer was rewriting your packet folder and was stopped by a usage limit. Its partial work is in the repo working tree (uncommitted). `git -C the repo root diff HEAD -- <folder>` shows what it changed against the committed original; `git -C the repo root show HEAD:<path>` gives the original file.

1. Read handoff/briefs/ (or handoff/audits/ for core_*.md) handout_brief.md (the full requirements) and follow it.
2. Read the current handout.tex and solutions.tex and the diff. Decide what is finished and what is not. Do not start over: finish the rewrite from its current state.
3. Check that nothing from the committed original was lost: every problem, example, result, proof step and `\target{...}` id in HEAD must still be present (rewritten is fine). Restore anything missing.
4. If your task names a critic findings file, fix every item in it (rethink each point, no word swaps, delete nothing).
5. Build, Gate 3 visual check (render only pages you changed plus a final 100-DPI skim), `python -B scripts/check_handout.py <folder>` must report 0 findings, update the packet audit.md entry.

Efficiency: do not re-read files you already have, do not re-render unchanged pages, no repeated full builds. No git commands. Edit only your folder. Scratch in a scratch folder outside the repo, e.g. ../scratch/<course>-<packet>/.

Final reply: a few lines on what you finished or fixed, check_handout output, anything not done.
