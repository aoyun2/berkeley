# Voice pass on a final review (common instructions)

Repository: /home/claude/sync. Edit the review named in your task in place. Do not commit or touch git.

Read in full first: standards/writing-core.md (binding; the Language section describes Aaron's own proof voice and the rule that a handout fills in the train of thought his finished proofs leave out), standards/prose/humanizer.md, standards/prose/declauding-register.md, standards/prose/declauding-exceptions.md, and the course's course-profile.md. Then read pages 2-5 of semesters/2026-fall/math54/handouts/2026-11-30-fourier-series/handout.tex (Section 2.1 and 2.2 prose, not the figures): that is the approved model of the voice.

The review's content is complete and checked; this pass changes how it reads, not what it says. Rewrite the prose of every section (theorem statements, proofs, explanations, worked examples, cautions, captions) so it reads like the model:
- Each section opens with what we want and why the course needs it, and every formula or form is motivated before it appears (never state a specific form, such as a general series or a model equation, before the reader has seen why it has that shape).
- Arguments say the goal first and reduce it ("it suffices to show", "we aim to prove", "it remains to"), each step leads with its reason ("By ...", "Since ...", "Because ..."), and each choice is made for the goal and says why ("so choose ..., which makes (1) collapse to one term").
- Fill in the train of thought: before each move, what we want at that point, what is in the way, and why this move is the natural thing to try; when a move repeats an earlier week's idea, say so with an \xlink; when an argument has a gap, name it and close it.
- Every sentence readable on its own (no "it/this/the second/both" pointing across sentences; reused examples restate their data; "above"/"Section N" become named \ilink links; "which" attaches to one noun; no dangling modifiers; comparisons label both numbers; abbreviations spelled out at first use in each section).
- No AI patterns from the humanizer and declauding files; no metaphors; mathematics in notation; out-of-scope steps said in one plain sentence ("... needs real analysis to prove rigorously, which is beyond the scope of this course"); a theorem or term is never named before it is stated or defined; no notation the course has not defined (e.g. sup, inf, epsilon-delta) unless the review defines it.
Hard constraints: do not change any formula's value, number, code, table data, figure code, \target, \ilink target, or problem numbering; do not drop any result, example, trap or problem.

Build with `bash /tmp/wt/build.sh <relpath of the handout.tex>` from /home/claude/sync (ink builds take minutes), run `python -B scripts/check_handout.py <folder>` until 0 findings, and look at every page at 70-80 dpi (pdftoppm, Read) for layout defects. Rebuild any companion .tex you change.

Final reply: sentences changed per section, ten representative changes old -> new, anything you were unsure about, and the final checker line; nothing else.
