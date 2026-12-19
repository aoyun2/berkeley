# Math 54 week 2 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-08-31-vectors-ax-b-solution-sets/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-08-31-vectors-ax-b-solution-sets/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 14 · Prerequisites | Recall why row reduction decides consistency. | PASS. The first item pairs the operation and its inverse. |
| 37 · Vectors and the equation $A\vv x=\vv b$ | Which right sides can fixed columns produce? | FAIL. A bare heading leaves the reason to the next subsection. |
| 39 · Vectors and linear combinations | Read a system by columns to vary the right side. | PASS. The two equations are regrouped before column arithmetic is defined. |
| 376 · The matrix equation $A\vv x=\vv b$ | One matrix and one vector specify a whole linear combination. | FAIL. All indices precede the reason for grouping columns. |
| 617 · Solution sets of linear systems | Separate a particular solution from the changes that preserve the right side. | FAIL. The cost claim is false for simultaneous right sides, and the first sentence presumes free variables. |
| 962 · Textbook exercises | Choose the representation suited to each problem. | PASS. Each exercise group names its linked method. |
| 970 · Exercises | Write a vector as a combination or disprove membership. | PASS. The first exercise asks exactly that question. |
| 1007 · Hints | Use the structure of all solutions in P7. | PASS. The first hint links the needed result. |

## Vocabulary and examples

No outside story or terminology was identified. The number of reductions is not intrinsic to the question because a single row reduction can treat several right sides.

## Replacement openings

### 37 · Vectors and the equation $A\vv x=\vv b$

Fix the coefficients and vary the right side. The equations $x_1=b_1$, $2x_1=b_2$ have a solution exactly when $b_2=2b_1$. Subtracting twice the first equation from the second gives $0=b_2-2b_1$. A row without a pivot in the coefficients can restrict the right side. When is every right side possible?

### 376 · The matrix equation $A\vv x=\vv b$

A single equation $ax=b$ has a solution for every real $b$ exactly when $a\ne0$. What condition replaces $a\ne0$ for a system? In $2(2,1)+3(1,2)=(7,8)$ the two columns stay fixed while the weights can change. Put the columns in a matrix and the weights in a vector.

### 617 · Solution sets of linear systems

Which part of a solution depends on the right side? Both $x_1-2x_2=0$ and $x_1-2x_2=3$ allow any $x_2$. Changing the right side adds $3$ to $x_1$ at each fixed $x_2$.
