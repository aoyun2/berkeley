# Gate 2 · Math 54 · weeks 12–14 · round 2

Penalties are comprehension / boredom / exam utility. H denotes handout.tex and S denotes solutions.tex.

1. W13 H649, 736 · 6/1/7 · mathematical error. “trajectories with $c_1\neq 0$” allegedly “bend toward the faster direction”. Setting c1=1 and c2=0 leaves the entire trajectory on the slow line. “Near the origin, trajectories with a nonzero component along the slower direction” also appears to cover the saddle in panel (a), whose eigenvalues +1 and −1 have equal absolute value. A mixed saddle trajectory approaches neither endpoint at the origin.
2. W13 H763, 765, 773 · 5/2/5 · wrong hypothesis and undefined notation. “$n$ independent eigenvectors} supplies just one solution” invokes a theorem whose hypothesis fails for this matrix. “Trying $te^{rt}\vv u_1$” changes from 3 and (1,1) to r and u1 without naming the pair. “the two solutions are linearly independent in $\RR^n$” confuses vector functions with their values at zero.
3. W13 S106 · 5/6/4 · undefined symbols and wall of text. “Both rows of that system say $a+b=1$” never identifies a,b as components of u2. “its eigenvectors are the multiples” includes zero and leaves the antecedent ambiguous between A and A−2I. The polynomial, eigenvector, generalized vector, independence test and derivative all occupy one paragraph.
4. W14 H500 · 4/1/6 · unusable shortcut. “positive means counterclockwise, negative means clockwise” drops the negative discriminant condition from lines 356–360. The matrix with rows (1,0),(1,−1) has positive lower-left entry and a saddle.
5. W14 H337, 339 · 4/1/4 · muddy shorthand. “every prescribed distance from zero can be maintained” reads as constant distance, which excludes stable elliptical orbits. The proof uses a bound in both coordinate systems without deriving or linking the fixed length bounds.
6. W13 S44 and W14 S26 · 4/2/3 · wrong references. “the fundamental matrix $X(t)$ below” occurs after X at line 40. “the two columns above” precedes the solution columns at line 31. The columns already visible at line 24 are only initial values.
7. W12 H435, 508 · 3/1/4 · missing hypothesis. “since a solution and its derivative are continuous there” treats the junction as part of a classical solution. The later example says “No classical solution exists on the whole interval.” The recipe omits the distinction between matching C1 pieces and solving the differential equation at a jump.
8. W13 H820, 833 · 3/3/4 · unearned implication and unlinked reference. “So for a triple eigenvalue with a one-dimensional eigenspace, the chain” assumes existence. Lines 806–819 prove only the conditional formula given a chain. “as the caution above shows” has no link.
9. W12 H211, 215, 572, 581 · 3/1/2 · unlinked references. “step~1”, “step~2”, “The induction of step~1” and “step~5” require counting proof steps. H423 “$L[y]=-9t+20e^{3t}$” resumes H389 across a theorem without a link. H366 uses the identical forcing with a different operator.
10. W14 S40, 91 · 3/4/2 · wall of text and unlinked references. “the columns of $X(t)$” embeds two solution formulas between row reduction and a Wronskian calculation. “The origin is a sink, center or source” runs directly into the rotation test without a link to either argument.

## Section openings and block scores

Each row gives the core idea and whether the opening establishes it. Listed opening symbols and nouns are defined or concretely grounded at first use unless flagged above. Prerequisites are prior results, and exercises reuse prior concepts. Each unflagged subordinate block inherits its row score.

- W12 H14 prerequisites 1/2/1. Review the homogeneous solution space. Linked prior notation a,b,c,L,y,p,r and the auxiliary polynomial.
- H56 nonhomogeneous equations 1/1/1. A nonzero forcing requires a particular solution y_p, defined on the cosine and sine example with forcing 10e^(2t).
- H59 undetermined coefficients 1/1/1. Differentiation preserves exponential form, motivating unknown coefficient A in the same example.
- H364 superposition 1/1/1. Linearity combines forcing terms under one operator, defined by L[y]=y''−9y. Later exceptions above.
- H604 and H610 each 1/1/1. Assignment and practice apply the trial forms. S P1–P8 each 1/2/1.
- W13 H18 prerequisites 1/2/1. Recall how invertibility tests initial columns. IMT, n, M, entries m_ij, determinant and vectors c,b are prior notation.
- H75 linear systems and H85 normal form each 1/1/1. Position y(t) and velocity v fix a state, and salt amounts x,y or spring mass m and stiffness k give coupled derivative equations in the opening examples.
- H338 independence 1/1/1. Starting vectors test whether combinations match all initial data. x1,x2 and initial columns are given by the diagonal example before n and R^n.
- H551 eigenvalue method 1/1/1. A common exponential factor reduces the system to scalar growth along eigenvectors. u,r,x,A are grounded by the scalar equation and explicit matrix.
- H762 repeated eigenvalue 5/2/5. A missing independent solution requires correcting the trial function. A,3,I and eigenspace are grounded, r,u1,u2 are premature as above.
- H881 and H889 each 1/1/1. Assigned and practice problems apply normal form and eigenvalue methods. S P1,P2,P4–P6,P8 each 1/2/1. P3 and P7 above.
- W14 H16 prerequisites 1/2/1. Review invertibility for initial data and complex arithmetic. M,c,b and determinant are prior notation.
- H39 complex systems and H42 real solutions each 1/1/1. Split a complex solution into real solutions. The oscillator grounds x1,x2,r,A,i and the complex eigenvector before generalization.
- H320 phase portraits 2/1/2. Repeated turns reveal growth and direction. Phase portrait and arrows are defined, alpha,beta are prior notation and T is introduced through the period. Stability and shortcut exceptions above.
- H503 practice 1/1/1. Apply real solutions and classify motion. S P3,P4,P6–P8 each 1/2/1. P1,P2,P5 above.
