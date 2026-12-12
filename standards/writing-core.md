# Writing core

Aaron, 2026-12-11. This page decides what a handout, review or solutions file says and how it says it, in every course. Layout, figures, templates, links and the checks follow handout-standard.md and the LaTeX skill. The earlier prose rules are in `standards/archive/` for reference only; where they disagree with this page, this page wins.

## A handout tells a story

Each handout follows the ideas the way they were found. It starts from the problem the people who created the idea were actually working on, follows their investigation (the first special cases they could solve, the question those cases raised, the trick that answered it), and reaches the general result as the conclusion of that investigation. The Fourier handout starts with Fourier's rod: heat flow, the sine profiles that keep their shape and only decay, the question whether every starting temperature is a sum of such sines, the integral trick that finds the coefficients, and from there the series for every periodic function, its meaning as an orthogonal projection, and the question of when it converges.

The motivation is part of this story and lives in the running text; there are no Motivation boxes. Research the history of each idea, use what the researchers were really thinking, and check every historical claim against a reliable source.

## Each step of the story: picture, idea, proof

- **Picture first.** When an argument has a picture (a projection triangle, an area counted two ways, a kernel whose two halves each carry weight $\frac12$, a mode decaying in time), show it before the algebra, so the reader sees why the statement is true; then formalize it. Draw a figure whenever the idea is geometric or a process. The text beside a figure states the one idea; the figure carries the detail.
- **Main idea in mathematics.** State each step's idea in notation, in one to three sentences ("$S_N$ is the orthogonal projection of $f$ onto $\operatorname{span}\{1,\cos\frac{n\pi x}{T},\sin\frac{n\pi x}{T}:n\le N\}$, so it is the closest such sum in mean square, and $\|f-S_N\|\to0$"). Everything after it proves, computes or applies it.
- **Formal proof.** Every result the course uses is proved or derived, with each step's reason, right where it is used.

## Language

- Mathematics in notation: $cf$, not "a constant times $f$"; $b_n=O(1/n)$, not "coefficients of size $1/n$"; the boundary term $f(T^-)-f(-T^+)$, not "a jump blocks the cancellation". A short sentence says why.
- A method being compared gets one sentence tied to the main idea ("a Taylor polynomial minimizes the error near one point; $S_N$ minimizes $\int_{-T}^T(f-S_N)^2\,dx$ over the interval"), not a re-teaching.
- Plain, literal sentences: no metaphors, no "an X's Y and a Z's W" lists, no "X, not Y" reflexes, no stock phrases. No fixed template: each section, example and solution takes the form its content needs.

## Concise and complete

Keep every result, proof, example, edge case, trick and exercise the course needs, and nothing else: no repeated explanation, no narration of what comes next, no restating a formula in words, no glossing terms the reader knows.

## Process

Before writing or rewriting a handout, write its story line: one line per section giving the step of the story and its main idea. Aaron approves the story line; the prose follows it.
