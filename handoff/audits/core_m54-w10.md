# Math 54 week 10 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-10-26-gram-schmidt-least-squares/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-10-26-gram-schmidt-least-squares/audit.md). Checked the Berkeley second custom edition of Linear Algebra and Differential Equations, sections 6.4–6.7. Private lecture notes were unavailable. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 16 · Prerequisites | Recall how to subtract a projection. | PASS. W1 gives the formula. |
| 81 · The Gram–Schmidt process | Construct perpendicular directions without changing the span. | FAIL. The opening implies that every method of finding a closest point requires an orthogonal basis. |
| 96 · The third vector | Subtract the component in the entire previous plane. | PASS. Three explicit vectors invite a test of a single subtraction. |
| 218 · The general process | Preserve every successive span by repeating the plane construction. | PASS. The earlier calculation supplies the induction step. |
| 271 · The QR factorization | Record the original columns in the resulting orthonormal basis. | FAIL. Abstract advantages of two factors precede their origin. |
| 342 · Least-squares problems | Find an attainable output as close as possible to the data. | FAIL. The opening leaves the meaning of best unspecified. |
| 346 · The normal equations | Use perpendicularity of the error to get equations for the weights. | PASS. The inconsistent three-point fit leads to the equations. |
| 476 · When the solution is unique | Separate a unique fitted vector from unique coefficients. | FAIL. The criterion comes before a counterexample. |
| 515 · Faster methods: orthogonal columns and QR | Avoid solving coupled equations when orthogonality separates the weights. | FAIL. The general entry precedes a pair of columns. |
| 567 · Fitting other curves | Fit nonlinear curves using linear dependence on the unknown coefficients. | PASS. The parabola is a concrete instance and each row is explained. |
| 601 · Inner product spaces | Define a distance that measures error on an entire interval. | FAIL. A general aim precedes the approximation problem. |
| 605 · From vectors of values to integrals | Explain why a finite sample can miss a nonzero function. | PASS. The sine example exposes the problem. |
| 701 · Examples of inner products | Test that the proposed length detects nonzero vectors. | FAIL. A checklist starts before any candidate formula. |
| 767 · Projection and Gram–Schmidt in an inner product space | Use inner products to subtract a component in a function space. | FAIL. A proposition precedes the use for approximation. |
| 921 · The Cauchy–Schwarz and triangle inequalities | Bound a projection by the original length. | PASS. A right triangle motivates the bound. |
| 985 · Textbook exercises | Practice construction and approximation. | PASS. Problems are grouped by technique. |
| 992 · Exercises | Find an orthogonal basis. | PASS. P1 asks for both forms of the basis. |

## Vocabulary and examples

Keep least-squares solution and residual. Sampled products need a domain on which the samples distinguish functions. The example of a fit to measured data agrees with the linear models section. No outside story was found.

## Replacement openings

### 81 · The Gram–Schmidt process

How can we use the projection formula when our basis is $(1,0),(1,1)$? Keep $(1,0)$ and subtract the projection of $(1,1)$ onto its span. The remainder $(0,1)$ is perpendicular to $(1,0)$, and adding $(1,0)$ back recovers the original vector. We have changed the basis and preserved its span.

### 271 · The QR factorization

Where do the coefficients from Gram--Schmidt go? For the columns $(1,0)$ and $(1,1)$, the orthonormal vectors are $\vv q_1=(1,0)$ and $\vv q_2=(0,1)$. The original columns are $\vv q_1$ and $\vv q_1+\vv q_2$. Their coordinate columns form an upper triangular matrix because the first column needs only $\vv q_1$.

### 342 · Least-squares problems

When $x=1$ and $x=3$ are incompatible, how should we choose $x$? The squared distance from $(x,x)$ to $(1,3)$ is $(x-1)^2+(x-3)^2=2(x-2)^2+2$. The closest output is $(2,2)$. For a matrix $A$, the possible outputs form $\Col A$.

### 476 · When the solution is unique

Can two choices of weights give the same closest point? If both columns of $A$ equal $(1,1)$, then $(2,0)$ and $(1,1)$ both give the output $(2,2)$. For data $(1,3)$ each choice minimizes the error. Their difference belongs to $\Nul A$.

### 515 · Faster methods: orthogonal columns and QR

When do the normal equations separate? For columns $(1,1)$ and $(1,-1)$ the cross terms vanish because the dot product is zero. Both squared lengths are $2$, so $A^{\mathsf T}A=2I$.

### 601 · Inner product spaces

Which line best approximates $t^2$ on $[0,1]$? The line $y=t$ agrees at both endpoints, but at $t=1/2$ the error is $1/4$. We want a measure of error that takes the whole interval into account.

### 701 · Examples of inner products

What can go wrong if a coordinate receives weight zero? The rule $\ip{\vv x}{\vv y}=x_1y_1$ on $\RR^2$ gives $(0,1)$ length zero. Giving each coordinate a positive weight removes that defect. We must also check the algebraic rules.

### 767 · Projection and Gram–Schmidt in an inner product space

How much of $t$ lies along the constant function $1$ on $[0,1]$? With $\ip{f}{g}=\int_0^1 f(t)g(t)\,dt$, the weight is $\ip{t}{1}/\ip{1}{1}=1/2$. The remainder $t-1/2$ has integral zero, so the remainder is orthogonal to $1$.
