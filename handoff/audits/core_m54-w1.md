# Math 54 week 1 opening audit

Examined the [handout](../../semesters/2026-fall/math54/handouts/2026-08-24-linear-systems-row-reduction/handout.tex), the [course profile](../../semesters/2026-fall/math54/course-profile.md) and the packet’s [earlier audit](../../semesters/2026-fall/math54/handouts/2026-08-24-linear-systems-row-reduction/audit.md). The private materials were unavailable. Vocabulary judgments are limited to the evidence in the repository. Line numbers refer to the draft before revision.

## Findings

| Heading and original line | Reason to introduce the topic | Verdict and evidence |
|---|---|---|
| 13 · Linear systems and row reduction | Eliminate unknowns while preserving exactly the simultaneous solutions. | FAIL. The title goes directly to applications without posing the common problem. |
| 15 · Systems of linear equations | A solution must satisfy all equations at once. | FAIL. Applications come before the requirement on a solution. |
| 603 · Row reduction and echelon forms | Find a stopping form that identifies the leading variables even when elimination skips columns. | FAIL. The opening asserts uniqueness before a skipped column or a choice of row operations is visible. |
| 1117 · Textbook exercises | Locate practice on consistency and uniqueness. | FAIL. The list starts with bibliographical commentary and two unlinked numbers. |
| 1122 · Exercises | Solve and check systems. | PASS. P1 immediately asks for both steps. |

## Vocabulary and examples

The chemical, curve-fitting and circuit applications can illustrate the same equations after the mathematical motivation. Keep the grain problem as an elimination example. No further outside vocabulary was identified.

## Replacement openings

### 13 · Linear systems and row reduction

How can we simplify equations without changing their solutions? In $x_1+x_2=3$, $x_1-x_2=1$, replace the second equation by the sum $2x_1=4$ and keep the first. Subtracting the first equation from the sum recovers the original second equation. The two systems have exactly the same solutions.

### 15 · Systems of linear equations

A solution of a system is one choice of the unknowns that satisfies every equation. For example, $(3,0)$ satisfies $x_1+x_2=3$ and fails $x_1-x_2=1$. The pair $(2,1)$ satisfies both.

### 603 · Row reduction and echelon forms

How far should row reduction continue? In $x_1+3x_2=1$, $x_3=2$, no equation starts with $x_2$, yet choosing $x_2$ determines the other unknowns. Echelon form allows skipped columns and identifies the leading variables. Reduced echelon form displays every solution without back-substitution.

### 1117 · Textbook exercises

Does a system have a solution? If a solution exists, is the solution unique? The first group asks about the equations and the second uses echelon form to decide both questions.
