# Writing core

Aaron, 2026-12-12. This page decides what a handout, review or solutions file says and how it says it, in every course. Layout, figures, templates, links and the checks follow handout-standard.md and the LaTeX skill. The earlier prose rules are in `standards/archive/` for reference only; where they disagree with this page, this page wins.

The models for the voice are the reference books of the Putnam course (Evan Chen's OTIS Excerpts, Zeitz's *The Art and Craft of Problem Solving*), BetterExplained and 3Blue1Brown: a concrete question first, a picture that shows the answer, then a short argument in notation.

## A handout tells a story

Each handout starts from what the idea does, shown on the simplest concrete case, and reaches the general result as the answer to a question that case raises. BetterExplained's guide to the Fourier transform is the model: it says first what the transform does (finds how much of each frequency is in a signal), works through the smallest examples by hand, and writes the general formula last, once every term in it has been seen.

Formulas are derived from the problem, never stated first. The Fourier handout takes $f(x)=1+2\cos x-\sin 3x$ and asks how to recover the amounts $1,2,-1$ from $f$; multiplying by $\cos x$ and integrating gives $2$, because different waves are orthogonal; that gives the coefficient formulas for finite sums. The square wave, which is not a finite sum, raises the next question, which sum is closest to $f$; the answer is the orthogonal projection, whose weights are the same integrals. Applications that need the result (heat flow) come after it.

History goes in only when it states the problem more clearly than a direct example does, and every historical claim is checked against a reliable source. Motivation lives in the running text; there are no Motivation boxes.

## Each step: picture, idea, proof

- **Picture first.** When an argument has a picture (a projection triangle, an area counted two ways, a kernel with two halves of area $\frac12$), show it before the algebra; then formalize it. Draw a figure whenever the idea is geometric or a process. A caption states what the figure shows in notation.
- **Idea in notation.** State each step in one to three sentences of mathematics ("Let $S_N$ be the orthogonal projection of $f$ onto $W_N$. Then $\|f-S_N\|\le\|f-g\|$ for all $g\in W_N$."). Everything after it proves, computes or applies it.
- **Proof.** Every result the course uses is proved or derived where it is used, or its proof idea is given and the omitted part named.

## Language

Write as the reference books do: "Let …", "Then …", "Hence …", claims as equations or inequalities, a short reason beside each step. Specifically:

- **No English paraphrase of mathematics.** Do not follow an equation with what it "says" or "means" in words; state the consequence in notation ($u_t<0$ where $u_{xx}<0$). Write $cf$, not "a constant times $f$"; "the decay rate $\beta(n\pi/T)^2$ is proportional to $n^2$", not "fades $n^2$ times as fast as one with a single hump".
- **No personification.** Mathematical objects do not fade, keep, carry, choose, decide, see, ask, collect or evolve on their own. Write the quantity and what it equals or how it changes.
- **Definitions by "Let".** Introduce a variable by defining it ("Let $u(x,t)$ be the temperature at position $x$ and time $t$"), not by a possessive chain ("$u$ is its temperature"). Physical assumptions are stated, not justified in a passing clause ("a rod with insulated sides", not "insulated sides, so heat moves only along it").
- **Comparisons in one sentence.** A method being compared gets one sentence tied to the main idea ("A Taylor polynomial is accurate near one point only"), not a re-teaching.
- **Plain, literal sentences.** No metaphors, no "an X's Y and a Z's W" lists, no "X, not Y" reflexes, no "Let's", no rhetorical question answered by "Yes", no stock phrases. No fixed template: each section, example and solution takes the form its content needs.

## Concise and complete

Keep every result, proof, example, edge case, trick and exercise the course needs, and nothing else: no repeated explanation, no narration of what comes next, no restating a formula in words, no glossing terms the reader knows.

## Process

Before writing or rewriting a handout, write its story line: one line per section giving the problem of that step and its main idea in notation. Aaron approves the story line; the prose follows it. After drafting, reread every sentence against the Language section above.
