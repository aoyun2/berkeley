# Handoff: Fall 2026 final-prep work (2026-12-13)

Everything below is on `main` (Claude's versions; the ChatGPT commits of 2026-12-12/13 were replaced wholesale).
Commits are authored `Aoyun <70720711+aoyun2@users.noreply.github.com>`.

| Item | State | What is left |
|---|---|---|
| Stat 20 final review (`semesters/2026-fall/stat20/handouts/final-review`) | Full coverage of every weekly note, extra-practice page and both past finals; prose and readability passes; 0 findings | Voice pass. A partial, unverified attempt is in `partial-voice-stat20_handouts_final-review.diff` (3 checker findings when applied) |
| CS 61A final review (`semesters/2026-fall/cs61a/handouts/final-review`) | Full coverage; prose, readability and voice passes; 0 findings | none |
| Math 110 final review (`semesters/2026-fall/math110/finals/final-review`) | Full coverage; prose pass; layout fixed; 0 findings | Voice pass on handout, solutions and drills-solutions. Partial, unverified attempt: `partial-voice-math110_finals_final-review.diff` (29 findings when applied) |
| Math 54 final review (`semesters/2026-fall/math54/finals/final-review`) | Full coverage; 0 findings | 1) Scope trim: remove subsection 7.4 (variation of parameters, Nagle 4.6), 9.4 (cosine/sine series, Nagle 10.4), 9.5 (heat equation), drills D22, D25, D26 with hints and solutions; renumber; leave one plain sentence with an \xlink to the weekly handout in each place; delete the sentence in Problems that says which PDF holds which key; one line in audit.md. 2) Voice pass; the Fourier section must open like the week-15 pilot. Partial attempt: `partial-voice-math54_finals_final-review.diff` (54 findings when applied) |
| Fourier pilot (`semesters/2026-fall/math54/handouts/2026-11-30-fourier-series`) | Approved model of the voice (Sections 2.1-2.2) | none |
| Weekly handouts | Old voice | Only if time remains, math courses first; CS 61A and Stat 20 weekly handouts stay as they are |
| Putnam repo (`aoyun2/putnam-course`) | Writing core not carried over | Copy `standards/writing-core.md` and the `\target`/Needspace fixes from `templates/handout.sty` |
| Known template bug | `templates/handout.sty`: when an example box opens directly with a code block, the first `\item` of a later itemize loses its bullet | Fix in the template, or open such boxes with a sentence |

The partial diffs are optional starting points; it is fine to redo the pass from the committed file instead.
