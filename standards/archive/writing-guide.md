# Writing guide

No locked formats, in any course (Aaron, 2026-12-11: "i dont want ANYTHING to be constrained to a specific, or even a finite number of locked formats"). Write each Motivation box, section opening, example and solution in the form its own content needs. The rules here and in the reference dossier describe what good writing does and what to avoid; they are not templates or a menu of shapes to rotate through. How to write the prose of a handout so that it teaches. No metaphors or metonyms: say the literal thing (Aaron, 2026-12-11; prose-tells 14a). **The governing references are the ones Aaron named, and the prose is hard-aligned to them:** Composing Programs for CS 61A, the Stat 20 notes for Stat 20, 3Blue1Brown and BetterExplained for Math 54 and Math 110. [The reference style dossier](reference-style.md) records how each one writes, measured from its full pages; follow its Section 7 rules, and read the specimens for the course before writing. [Prose tells](prose-tells.md) lists what makes prose read as machine-written (from the humanizer and declauding skills, kept in `standards/prose/`); every sentence a reader sees follows both files. The other standards say what a handout must contain; this one says how to write it. It is drawn from how BetterExplained (Kalid Azad), 3Blue1Brown (Grant Sanderson), *Composing Programs* (the CS 61A text) and the Stat 20 notes present ideas, and from Aaron's feedback that the earlier rules produced prose that was stiff, abstract and still read as machine-written.

## 1. What good teaching prose does

1. **Start with something the reader can picture or compute.** A roof that rises 1 foot for every 3 feet across; three Python functions that differ in one line; a student who took aspirin and lost a headache. Small numbers, real objects, code with its output.
2. **Let the reader feel the problem before you name the tool.** Try the obvious approach on the example and show, with a number or an output, where it breaks. Composing Programs shows three nearly identical `sum_*` functions before it says "higher-order function". 3Blue1Brown has you watch most vectors get knocked off their span before it names the few that stay on it.
3. **Name the idea after the example, then gloss it in one plain sentence.** "A *regression test* is a test written from a bug report before the bug is fixed." The term comes after its example, except a small CS 61A mechanism, which Composing Programs defines in its first sentence (dossier 7.9.3). Mark the term at its defining use (`\vocab`), not with bold in running prose.
4. **Say why at every step.** Each computation line, each proof step, each code change carries its reason next to it, in words a classmate would use.
5. **Predict the confusion and break it with a case.** Name the tempting wrong model ("adding 3 looks linear because its graph is a line") and show the number where it fails ("double the input and the output does not double").
6. **End a section with the payoff.** What the reader can now do that they could not before, or the question the next section answers. Not a summary of what was just said.

## 2. Voice

- Talk to the reader. Use "you" for what the reader does, sees or tries ("you would expect", "try it with 12"), and "we" for steps you take together ("we add the two equations"). All four references do this; the impersonal passive voice is what makes prose feel generated.
- Write the way a strong TA explains at a whiteboard: direct, concrete, a little informal. Contractions are fine.
- Short paragraphs: one idea, usually one to four sentences. A one-sentence paragraph is fine for the key point.
- Plain verbs. People and procedures act; abstractions do not ("the test catches the bug", not "the partition sees the bug").

## 3. The Motivation box

The box answers "why does this exist?": the intuition and the reason the idea was created. Research where the idea came from (who introduced it and what problem they were trying to solve) and use that history when it gives the clearest reason; check each historical fact against a reliable source before stating it, and do not force history into every box (Aaron, 2026-12-11). A Motivation box boils the section down to its barebones idea in plain words, so that a student who knows the earlier material can follow it before reading the section (Aaron, 2026-12-11). Simplify in the context of the material, not below it: the box may use the terms, results and theorems the reader already knows (name them; in math, short familiar notation is fine), but it leaves out implementation details, code identifiers such as method names, computations, and the new terms the section is about to define. Example: "Some recursive functions solve the same small problem over and over. If we save each answer the first time, we never have to compute it again." A Motivation box (`qbox`) is one to three plain sentences saying what we want to be able to do and why we need something new for it (Aaron, 2026-12-11). Example for environment diagrams: "We want some way to represent what Python is actually doing on the inside, so that we can map out the process of a program step by step." Example for memoization: "Tree-recursive functions such as `fib` compute the same values over and over. We want a way to remember results we have already computed, so each one is computed only once." Boxes must not share one structure; each is written for its own idea (Aaron, 2026-12-11: identical structure is "terribly boring and repetitive"). It names the need, not the answer; it holds no code, no worked numbers and no puzzle. The reason given is the real one: what the idea lets us do, with its main uses named, taken from how the governing reference motivates it (3Blue1Brown's "why care" passages, Composing Programs' opening problems, the Stat 20 notes' questions). Example for eigenvectors, following 3Blue1Brown: "The columns of a matrix A tell us where the standard basis vectors land, but that description depends on the coordinates we happened to choose. We want the directions that A only stretches, where it acts like multiplication by a single number: they describe what A does without reference to coordinates, they give the axis of a rotation in space, and they turn a power such as A^100 into the 100th power of a number." The example, the code and the measurements come right after it in the section, and the section links back to it with `\qlink` where the new idea meets the need.

Before (a puzzle, not a motivation):

> The program below has three variables named `state` … when its body runs `state[0] -= 1`, Python has to use one of the three bindings.

After:

> We want some way to represent what Python is actually doing on the inside, so that we can map out the process of a program step by step.

## 4. Examples

- Choose numbers that make the pattern visible and the arithmetic easy (3 and 4, a 90° turn, a list of three items).
- Put the example before the rule when the rule is new, and after the rule when it checks the rule.
- Reuse one running example across a section and add one idea at a time (the Stat 20 notes grow a two-row table into a six-student table).
- Show the output: the REPL line, the table, the value.

## 5. What to avoid

These make prose read as machine-written. `scripts/check_handout.py` flags many of them.

- Filler and inflated words: "crucially", "delve", "leverage", "it is worth noting", "the key insight is", "not just … but".
- Abstractions as actors: "the partition sees", "the determinant kills", "the projection forgets".
- Stacked qualifiers and em-dash asides in place of a sentence.
- Meta-commentary about the handout, the course calendar or the instructor.
- Definitions that arrive before the reader has a reason to want them.
- Jargon wrappers: "a principled strategy", "a canonical construction" — say what the strategy is.
