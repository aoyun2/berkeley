# Rewriting a final review handout (common instructions)

Repository: /home/claude/sync (branch local). Do not commit or touch git.

Read first, in full: standards/writing-core.md (binding: story, picture/idea/proof, language, out-of-scope sentences in plain prose), standards/handout-standard.md, the course's course-profile.md (notation table is binding), the current review handout, and the gap audit file named in your task.

Goal: the final is days away. The review must contain everything that can be tested on the final: every definition, theorem with its proof or proof idea, formula, procedure (taught step by step), standard example type, edge case, trick and shortcut, and every trap the official exams test. Every item in the gap audit marked missing or partial must end up fully covered. Keep all existing content (examples, figures, theorems, drills); you may reorganize and rewrite it, but never drop a result, example or figure. Mark nothing as out of scope unless it is; when the review uses a result whose proof is beyond the course, say so in one plain sentence in the prose.

Writing: each section opens with the problem that makes its idea needed (taken from the course itself), then the general question, then the derivation that forces the answer, with a picture first when there is one. Mathematics in notation, not English paraphrase. No metaphors, no personification of mathematical objects, no "Let's", no rhetorical questions answered by the next sentence, no "X, not Y" reflex, no narration of what comes next, no meta commentary about the course, the exam or the handout. Every term defined before use; every cited result is a clickable \ilink/\xlink to its \target. Verify every computation with python (sympy) before writing it.

Figures: use templates/figure-ink.sty as the existing figures do; add a figure where a picture shows the idea; verify figure data by computation.

Build and check: work in a copy of the review folder at <course>/finals/_tmp_<yourname>/ (or <course>/handouts/_tmp_<yourname>/ for CS 61A, same depth as the original so relative template paths work). Build with `bash /tmp/wt/build.sh <relpath to the copy's handout.tex>` from /home/claude/sync (ink builds take minutes) and run `python -B scripts/check_handout.py <copy folder>`; fix every finding; view the rendered pages (pdftoppm -r 80, Read) and fix layout defects. When clean, copy the finished handout.tex (and any changed solutions/drills .tex) back over the originals, copy the built handout.pdf too, and DELETE the _tmp folder.

Final reply: list of sections, number of gap items covered out of the total, any gap item you could not cover and why; nothing else.
