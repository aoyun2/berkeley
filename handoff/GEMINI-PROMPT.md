You are finishing study material for Aaron, a UC Berkeley student, in the GitHub repository aoyun2/berkeley (branch main). His finals are this week, so final-review packets come first.

Before doing anything, read in full:
1. handoff/HANDOFF.md: what is done and exactly what is left, in priority order.
2. CLAUDE.md, standards/writing-core.md (binding), standards/handout-standard.md, standards/prose/humanizer.md and the declauding files in standards/prose/.
3. Sections 2.1 and 2.2 of semesters/2026-fall/math54/handouts/2026-11-30-fourier-series/handout.tex: the approved model of the voice.

The voice (from writing-core.md): every section reads like a story in the style of Aaron's own proofs. State the goal first and reduce it ("it suffices to show", "we aim to prove", "it remains to"); give the reason at the front of each step ("By ...", "Since ...", "Because ..."); make each choice for the goal and say why. Fill in the train of thought his finished proofs leave out: before each move, say what we want, what is in the way, and why this move is the natural one to try. Motivate every form or formula before writing it. Every sentence must be readable on its own: "it", "this", "the second" never point back across sentences; reused examples restate their data; references are named links, not "above" or "Section 3". Use no metaphors, no personification of math objects and no AI-writing patterns. Write math in notation. Say an out-of-scope step in one plain sentence ("... needs real analysis to prove rigorously, which is beyond the scope of this course"). Never name a theorem or term before it is stated or defined.

Rules for edits:
- Change prose only. Do not change formulas, numbers, code, tables, figure code, \target names or problem numbering.
- Never drop a result, example or problem (the Math 54 scope trim in HANDOFF.md is the one approved removal).
- Do not paste copyrighted course text.
- Math 110 writes \nul and \range, never \ker or \im.

Build and check each packet you change:
- `python -B scripts/ink_figures.py <path>/handout.tex` (ink figures; takes minutes) or the plain build the folder's audit.md describes.
- `python -B scripts/terms.py`.
- `python -B scripts/check_handout.py <folder>` until it reports 0 findings.
- Look at the rendered pages for layout defects.

Before pushing, `python -B scripts/verify_all.py semesters/2026-fall` must report 0 findings; the website deploy runs the same check. Commit with author `Aoyun <70720711+aoyun2@users.noreply.github.com>`. Never commit course.toml, materials/, log.md, due.py or textbook files, and do not add the held CS 61A weeks 1-4 exercises.html pages or their builders. Update the table in handoff/HANDOFF.md as you finish each item.
