# Weekly handout rewrite: common instructions

Repository: the repo root (branch main). You rewrite ONE weekly packet folder named in your task: its `handout.tex` and `solutions.tex` (and `exercises.html` only if your task says so). Do not touch git, and do not edit any other folder.

## Read first
- `CLAUDE.md`, `standards/writing-core.md`, `standards/voice-anchors.md`, `standards/handout-standard.md`, `standards/review-rubric.md`, `.claude/skills/packet-3gate/SKILL.md`, `.claude/skills/berkeley-latex/SKILL.md`, and the course's `course-profile.md` (canonical notation table).
- The reference handout, which sets the bar for teaching, voice and layout: `semesters/2026-fall/math110/handouts/2026-10-19-generalized-eigenvectors-jordan/handout.tex` and its `solutions.tex`.
- For figures in other courses, see also:
  `semesters/2026-fall/math54/handouts/2026-11-30-fourier-series/handout.tex` and
  `semesters/2026-fall/stat20/handouts/2026-10-05-expected-value-variance-normal/handout.tex` (the tail-sum / survivor-function part).
- The whole current packet, the packet's `audit.md`, and the previous week's handout (to know what is already defined and named).
- Course source material in `the course materials folder (materials/, private, never committed) ` (lecture notes, homework PDFs, textbooks) where relevant to your week. Never paste copyrighted book or course-site text into the repo: paraphrase.

## The bar (Aaron, verbatim intent)
Everything must be pristine: not a single mistake, not a single questionable decision or sentence, nothing that makes a reader question anything or pause anywhere, and no formatting decision that gives anyone pause. It should read as if it moves the intuition straight into the reader's head. Concretely, beyond the rules below: every cited result, fact or label (K1, W2, Prop. 5, Ex. 3) is a clickable link; no undefined symbol or term, ever; no out-of-scope analysis (no sup, least upper bound, compactness or epsilon arguments in Math 110/54; say in one plain sentence when a step needs real analysis, which is beyond the scope of this course); a topic that is a main idea of the week gets its own section with a heading naming it, not a buried subsection; table headers and labels say exactly what the column holds.

## The core idea comes first (Aaron's correction)
Before writing a section, write down in one or two sentences the core idea of the topic exactly as the course's textbook and notes motivate it (for generalized eigenspaces: not every operator is diagonalizable, but we can still complete a basis by taking the vectors that T - lambda I kills after repeated application). That sentence is the spine of the section: the opening example exists only to make that idea visible, the figure shows that idea, and every result is presented as part of carrying it out. Use only the vocabulary of the course's own textbook and notes; never introduce an outside name for an object the course does not name (Math 110 / Axler never says "shear": write the matrix or the map). An invented story that is not the course's own reason for the idea is a defect even if it is well written.

## What Aaron (the student) requires
The goal is that each idea "clicks" for a reader seeing it for the first time, and that nothing that could appear on the exam is missing.

Teaching and voice
- Follow `standards/writing-core.md`, which is modelled on Tom Leinster's *Galois Theory* notes. The reference handout is Math 110 week 8. Copy its method and voice, not its sentences.
- No meta commentary: nothing about the handout, its sections, what's coming or how to read it. Keep *Prerequisites* as Section 1. Rewrite `thmidea` paragraphs, numbered proof steps and clipped worked examples as prose. Turn long bracketed citations into links on the words of the sentence.
- Add quick exercises (`quickex`, each with a `\target`) and put their answers at the end of `solutions.tex`.

Completeness and correctness
- Include every standard result, definition, worked example and homework problem from the course notes for this week; every trick or shortcut that speeds up exam problems; every confusing edge case of each method (with a worked example and the trap).
- Every claim is derived from first principles, with proofs in paragraphs that give the reason before each unusual step. Prove each part explicitly. Sub-results get descriptive names, not bare "Lemma".
- Never use a term, notation or result before it is defined (no forward references). Every reference to a theorem, definition, example, figure or problem is a clickable `\ilink`/`\xlink` on words that say what it is, or on its number ("Proposition 70"); never cite "part (b)" that is not labeled, never a nickname.
- NEVER delete existing content (problems, examples, results, proofs, targets `\target{...}`): rewrite, reorder, merge, but keep everything. Keep every existing `\target` id so cross-packet links still resolve.
- The handout's exercises are graded homework: the text must never work an exercise's exact example or prove it verbatim, and never cite an exercise as the source of a fact.
- Do not hand-edit the generated "Terms from earlier weeks" block (scripts/terms.py owns it).
- Bold answers, if any, use \boldsymbol, never \mathbf around an expression.
- Hints only for hard problems. Solutions open with what a solver notices first, walk through every step with its reason, and state the answer at the end of each part .
- Verify every number, matrix, computation and code output with python (sympy/numpy/scipy), R (Rscript) or the language itself.
- Math 110 writes `\nul` and `\range`. Math 54 omits variation of parameters, cosine/sine half-range series and the heat equation.

Figures
- Draw a V4 ink figure (templates/figure-ink.sty) wherever an idea is geometric, dynamical, structural or a multi-step state. The figure must SHOW the mechanism (not only the end state), with the most illustrative parameters, readable on its own (no faint colors, labels in math notation, no long caption). The figure goes after the math it illustrates. Do not narrate in prose what the figure shows. Verify figure coordinates by computation.
- No 3+ pages of dense text without a figure when a visual model exists.

Layout
- Stay close to stock evan.sty. Nothing starts on the same line as a box/example title. No inline equation broken across lines where avoidable; no matrix brackets touching; no overfull lines.

## Scratch files
Put every scratch file in your own folder a scratch folder outside the repo, e.g. ../scratch/<course>-<packet-folder-name>/ (never a shared or short name like w2), and delete images when done.

## Process (3-gate loop, from the packet-3gate skill)
1. Gate 1: write the ~15-line spine per section (desire, first guess on a concrete example, the real WHY, edge cases and traps). If you have the Agent tool, have a fresh-context critic attack the spine; otherwise attack it yourself as a skeptical student.
2. Draft the LaTeX.
3. Gate 2: if you have the Agent tool, run a fresh-context Blunt Student critic (the prompt in the skill) on the draft with only writing-core.md, voice-anchors.md and the .tex; fix; at most 2 rounds, round 2 in a brand-new critic. Without the Agent tool, do the same cold read yourself, section by section.
4. Build: from the repo root, `python -B scripts/ink_figures.py <relpath>/handout.tex` (and solutions.tex) for figure-ink packets; plain packets: `TEXINPUTS=.:templates//: pdflatex -interaction=nonstopmode -halt-on-error <f>.tex` twice from the folder, then delete .aux/.log/.out/.toc.
5. Gate 3: render every page with `pdftoppm -r 100` and every changed figure at `-r 240` (crop) into your scratch folder, LOOK at the images, and fix every layout defect. Then `python -B scripts/check_handout.py <folder>` must report 0 findings. Delete scratch images.
6. Append a dated entry to the packet's `audit.md`: what changed, verification commands and results, rubric status.

## Final reply
A few lines: what changed, verification results (check_handout output, what you computed), and anything you could not do. Nothing else.
