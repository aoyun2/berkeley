# Math 54 week 3 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-09-07-independence-linear-transformations/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-09-07-independence-linear-transformations/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 15 · Prerequisites | Use pivot positions to decide existence and uniqueness. | PASS. The first prerequisite names and links both questions. |
| 52 · Linear independence | Determine whether the weights representing a vector are unique. | PASS. Two sets of weights give the same vector before the zero relation is introduced. |
| 388 · Linear transformations | Regard a matrix product as a function to study all inputs and outputs. | PASS. The map sending $(x_1,x_2)$ to $(x_1+x_2,x_2)$ is explicit. |
| 684 · The matrix of a linear transformation | Reconstruct a linear transformation from the images of the standard basis. | PASS. The two images give a quarter-turn. |
| 1003 · One-to-one and onto transformations | Separate existence for every output from uniqueness for each output. | FAIL. The two questions have linked examples. Asking if any output has two inputs reverses the second property when followed by the claim that both properties fail. |
| 1193 · Textbook exercises | Choose the appropriate column test for a question about a transformation. | FAIL. The attribution precedes the mathematical purpose. |
| 1201 · Exercises | Test independence with a specific matrix. | PASS. P1 asks directly about the columns. |
| 1249 · Hints | Use linearity to combine the images. | PASS. The hint begins with the relation on the three images. |

## Vocabulary and examples

Keep the horizontal shear and the terms image and standard matrix. The shear illustrates the action on the unit square in this course. No outside story was identified.

## Replacement openings

### 1003 · One-to-one and onto transformations

Which outputs occur, and can different inputs give the same output? For $T\colon\RR^2\to\RR^2$ with $T(x_1,x_2)=(x_1,0)$, the output $(0,1)$ never occurs. The inputs $(1,0)$ and $(1,1)$ both give $(1,0)$. We can ask separately whether every output occurs and whether each occurs at most once.

### 1193 · Textbook exercises

Can a vector have two different lists of weights? Can every vector in the codomain occur as an output? For a standard matrix, the first question concerns pivots in the columns and the second concerns pivots in the rows.
