# Writing core

Aaron, 2026-12-12. This page decides what a handout, review or solutions file says and how it says it, in every course. Layout, figures, templates, links and the checks follow handout-standard.md and the LaTeX skill. The earlier prose rules are in `standards/archive/` for reference only; where they disagree with this page, this page wins.

The models are Aaron's own proofs (see Language), the reference books of the Putnam course (Evan Chen's OTIS Excerpts, Zeitz's *The Art and Craft of Problem Solving*), BetterExplained and 3Blue1Brown: a concrete question first, a picture that shows the answer, then an argument the reader can follow step by step.

## A handout tells a story

Each section is organized around the real question its idea answers, stated in its general form, and the general result arrives as the answer, with its formula shown to be forced. The section opens with the problem that makes the question worth asking, taken from earlier in the course, and the question follows from it: for Fourier series, linear equations are solved one sine at a time (undetermined coefficients gives $y_p$ for $y''+2y=\sin nt$, and superposition handles sums), a square-wave force has no trial form, and so we want every periodic function written as a sum of sines and cosines. For Fourier series the question is "how can we build any periodic function out of sines and cosines, and why does the Fourier formula come out?": a sum of waves is periodic; the question is the converse; assuming $f=\frac{a_0}{2}+\sum(a_n\cos+b_n\sin)$, multiplying by $\cos\frac{m\pi x}{T}$ and integrating is the inner product with that basis vector, which kills every term but one exactly as for coordinates in an orthogonal basis of $\mathbb R^n$ (an earlier week's theorem, linked), and forces $a_m=\frac1T\int f\cos\frac{m\pi x}{T}$; and the projection argument then shows the same numbers give the closest sum even when $f$ is not such a sum. When an idea repeats one from an earlier week, the section says so and links it, and the derivation is the earlier one carried over. A concrete case (the square wave, $1+2\cos x-\sin 3x$) serves the question, by showing the goal or the mechanism; it is never the question itself.

BetterExplained and 3Blue1Brown are the models for this order: the goal first, the mechanism made visible on a small case, the formula last, once every part of it has been seen to be necessary. Formulas are never stated first.

History goes in only when it states the problem more clearly than a direct example does, and every historical claim is checked against a reliable source. Motivation lives in the running text; there are no Motivation boxes.

## Each step: picture, idea, proof

- **Picture first.** When an argument has a picture (a projection triangle, an area counted two ways, a kernel with two halves of area $\frac12$), show it before the algebra; then formalize it. Draw a figure whenever the idea is geometric or a process. A caption states what the figure shows in notation.
- **Idea in notation.** State each step in one to three sentences of mathematics ("Let $S_N$ be the orthogonal projection of $f$ onto $W_N$. Then $\|f-S_N\|\le\|f-g\|$ for all $g\in W_N$."). Everything after it proves, computes or applies it.
- **Proof (OTIS walkthrough pacing).** Every in-scope proposition or theorem carries an explicit `\begin{proof}...\end{proof}` section (modularizing nontrivial arguments into bite-sized Claims or steps rather than long technical walls of prose). Anything outside the course (an omitted proof, a result from a later course, a constant computed elsewhere) is said in the prose, in one plain sentence: what is omitted, what it needs (for example, real analysis for rigor), and that this is beyond the scope of the course. No labels or markers.

## Language

The voice is Aaron's own, as in his Math 110 proof that $\varphi,\psi$ form a basis of $(\mathbb R^2)'$ if and only if $\operatorname{null}\varphi\cap\operatorname{null}\psi=\{0\}$. An argument reads as a story the reader can follow step by step, because every sentence says where the argument is going and what moves it there:

- **The goal comes first, then the reduction.** "It suffices to show that if $v\in\operatorname{null}\varphi\cap\operatorname{null}\psi$, then $v=0$." "Since $\dim(\mathbb R^2)'=2$ and we already have two functionals, it suffices to prove that $\{\varphi,\psi\}$ is linearly independent." "We aim to prove that $c_1=c_2=0$." The reader always knows what is left to show.
- **Each step names its reason at the front.** "By the Riesz Representation Theorem, …", "Since $v\in\operatorname{null}\varphi\cap\operatorname{null}\psi$, we have …", "Because $\{\varphi,\psi\}$ is a basis, …", "By Rank–Nullity, …".
- **Choices are made for the goal, and say so.** "So choose a nonzero vector $v\in\operatorname{null}\psi$", which makes equation (1) collapse to one term; "picking the convenient functional $h(x)=\langle x,v\rangle$ finishes, as $h(v)=\langle v,v\rangle=0$ forces $v=0$."
- **The steps are joined by logic words:** so, since, because, hence, it follows that, this is equivalent to, taking the contrapositive yields, for the converse, reuse the same argument, and we are done.
- **Key equations are displayed and numbered when a later step refers back to them**, and an intermediate fact the argument needs is stated as a lemma at the moment it is needed.
- **"We" and imperatives ("suppose", "choose", "write") carry the reader along.** The register is conversational and exact at once; there are no jokes or asides in the handouts.

A finished proof like Aaron's leaves out the thinking that found it, and a handout is for learning, so it fills that in, in the same voice: before each move it says what we want at that point, what is in the way, and why the move it makes is the natural thing to try ("we need an operation on $f$ that returns $2$; it must remove $1$ and $-\sin 3x$ and keep $2\cos x$; multiplying by $\cos x$ and integrating does that"). When the move repeats an earlier week's idea, it says so ("we solved this problem for vectors; recall the argument"). When an argument has a gap, it names the gap and closes it ("we assumed $f$ is such a sum; for the square wave we do not know that yet, so we drop the assumption").

The same voice runs through explanations that are not proofs: a section says what it wants to find, why the course needs it, what reduces the question to something known, and then does it.

The full catalog of AI writing patterns is in `standards/prose/humanizer.md` and the declauding register (`standards/prose/declauding-register.md`, with `declauding-exceptions.md` for the cases a shape is earned); every handout must be free of them. Also:

- **No English paraphrase of mathematics.** Do not follow an equation with what it "says" or "means" in words; state the consequence in notation ($u_t<0$ where $u_{xx}<0$). Write $cf$, not "a constant times $f$"; "the decay rate $\beta(n\pi/T)^2$ is proportional to $n^2$", not "fades $n^2$ times as fast as one with a single hump".
- **No personification.** Mathematical objects do not fade, keep, carry, choose, decide, see, ask, collect or evolve on their own. Write the quantity and what it equals or how it changes.
- **Definitions by "Let".** Introduce a variable by defining it ("Let $u(x,t)$ be the temperature at position $x$ and time $t$"), not by a possessive chain ("$u$ is its temperature"). Physical assumptions are stated, not justified in a passing clause ("a rod with insulated sides", not "insulated sides, so heat moves only along it").
- **Each sentence readable on its own.** "The first", "the second", "the other", "both", "this", "it" and "they" refer only to something named earlier in the same sentence; otherwise repeat the noun or the symbol ("the independent case", "$S_N$"). The same goes for everything else a sentence leans on: an example reused from another subsection restates its data ("the weighted die, with $P(1),\dots,P(6)=0.1,0.3,0.1,0.2,0.1,0.2$"); "the table above", "the argument above" and "Section 3.1" become a named link; a "which" clause attaches to one noun, not to a whole clause; no dangling "-ing" modifiers; no example named that the handout never introduces; a comparison labels both numbers ("$P(\{1,6\})=\frac13$ for the fair die against $0.3$ for the weighted die"); every abbreviation is spelled out at first use in each section.
- **Comparisons in one sentence.** A method being compared gets one sentence tied to the main idea ("A Taylor polynomial is accurate near one point only"), not a re-teaching.
- **Plain, literal sentences.** No metaphors, no "an X's Y and a Z's W" lists, no "X, not Y" reflexes, no rhetorical question answered by "Yes", no stock phrases. No fixed template: each section, example and solution takes the form its content needs.

## Concise and complete

Keep every result, proof, example, edge case, trick and exercise the course needs, and nothing else: no repeated explanation, no narration of the document (what a section or figure will do; saying what the argument still has to prove is the voice above, not narration), no restating a formula in words, no glossing terms the reader knows.

## Process

Claude settles each handout's design itself, choosing the framing a careful teacher would pick by the rules above: the general question each section answers, the earlier week's result it reuses, the derivation that forces the formula, the concrete case that shows the mechanism, and the traps past exams test. Aaron is asked only when a choice is genuinely contested and the rules do not decide it; otherwise he reviews the finished handout.

These choices are the handout's story line, recorded in the packet audit: for each section, the general question, the derivation that forces the answer, and the concrete case and what it shows. After drafting, the prose gets a humanizer pass in a separate context (a subagent that did not write the draft, since a writer misses its own patterns): it reads `humanizer.md`, the declauding register and this page, runs `scripts/prose/declaude_lint.py` on the extracted prose, edits the LaTeX prose in file mode without changing any mathematics, code or claim, and lists what it changed. The drafter then checks the diff for lost facts. This process applies to every course, in every semester, and to the Putnam course.
