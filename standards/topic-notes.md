# Topic notes

For each week: the idea, what is difficult about it, and the kind of teaching that follows. These are working notes for whoever writes the handout. Nothing in them may be copied into a handout, and a handout never says what people get wrong. Correct an entry when writing shows it was wrong. See [the writing core](writing-core.md).

## Stat 20

- **Week 1, claims and data.** A claim is judged by what you would have to observe to check it. One table can be quoted in four sentences, each needing something the table lacks more and more badly. People classify claims by their grammar ("all", "because") instead. *Teach by* holding one small table fixed and changing only the sentence, asking each time what else you would need to have seen. The second idea, the unit of observation, is the question "what is one row?", and it shows itself when the same facts are written as two different tables.
- **Week 2, summaries.** For categorical data everything is the choice of denominator: 36 people are 36%, 60% or 72% depending on who is being divided. *Teach by* using one number, 36, throughout. For numerical data a center is the answer to "which single number is closest to all of these?", and the meaning of *closest* decides between mean and median. Slide a guess along the number line and count who it moves toward: the median needs only counting, and that is why an outlier cannot move it.
- **Week 3, plots and pipelines.** `aes()` is a statement about columns; anything outside it is a statement about ink. In a pipeline, every verb takes a table and gives back a table, so the way to read or debug one is to look at the table after each line. *Teach by* showing the actual rows after every verb, and by predicting what a wrong program does.
- **Week 4, correlation and the line.** Correlation comes from the sign of a product: points to the upper right and lower left of the center of the data agree, the others disagree. Dividing by the SDs only removes units. *Teach by* building $r$ from five points, and by the fact that the line of means is flatter than the SD line, which surprises people and is regression to the mean.
- **Week 5, probability.** Conditioning is throwing away the outcomes that did not happen and counting again. Independence says the proportion did not change after throwing them away. Counting formulas are all "how many times did I count the same thing?". *Teach by* listing small outcome spaces and crossing out.
- **Week 6, random variables.** A random variable replaces outcomes by numbers, and its distribution forgets which outcome gave the number. The named distributions are the same box with a different stopping or drawing rule. *Teach by* asking what is fixed and what is random: number of draws, number of successes, replacement.
- **Week 7, expectation, variance, normal.** Expectation is linear with no condition, variance only adds when draws do not influence each other; most errors confuse the two. The SE of a sum grows like $\sqrt n$, the average's shrinks like $1/\sqrt n$. *Teach by* two dice against one die doubled, which have the same mean and different spread.
- **Week 8, confidence intervals.** The parameter does not move, the interval does. "95%" describes the procedure. *Teach by* simulating many intervals around one fixed line and asking what is true of the one you happen to hold.
- **Week 9, bootstrap and tests.** The bootstrap treats the sample as the population because it is the best picture of it available. A test asks how the data would look if nothing were going on. Both are resampling; they differ in what is imitated (the world as observed, or the null world). *Teach by* doing the two side by side on one data set.
- **Week 10, wrong by design.** Accepting a 5% false alarm rate is a decision made before the data. Power is about the alternative. *Teach by* two overlapping histograms and one cut line that is moved.
- **Week 11, prediction and overfitting.** A model that can bend enough will describe the noise, and the training error cannot reveal it. *Teach by* fitting degree 1, 2 and 10 to the same points and then showing new points.
- **Week 12, logistic regression.** Probabilities are trapped between 0 and 1, odds are not trapped above, log-odds are not trapped at all; so the line goes there. *Teach by* walking one probability through the three scales.
- **Week 13, causation and experiments.** The effect on one person is a difference of which only one term is ever seen. Random assignment makes the missing terms average out. *Teach by* a table with question marks in it.
- **Week 14, observational studies.** Comparing like with like: a confounder is a reason the groups differed before anything happened. *Teach by* a comparison that reverses when it is made within groups.

## CS 61A

- **Functions, environments.** A name means whatever the first frame that has it says, and the frame's parent is where the function was *defined*. *Teach by* prediction, then the diagram that settles it.
- **Control, higher-order functions.** A function is a value you have not called yet. The difference between `f` and `f()` is most of the topic. *Teach by* writing three near-identical functions and removing what differs.
- **Lambda, currying.** Same rules as `def` with no name; the value of a lambda expression appears without its body running. *Teach by* what is printed, and when.
- **Recursion.** Trust the smaller call. People try to unroll it. *Teach by* stating what the function returns in words, and using that sentence inside its own body. Tree recursion is a question with two answers (use it or do not), added.
- **Sequences, containers.** Slicing makes a new list; elements that are lists are not copied. *Teach by* box-and-pointer drawings.
- **Linked lists, trees.** The data is defined recursively, so the code has the same shape. *Teach by* writing the class and the function next to each other.
- **Mutation, classes.** Two names, one object. *Teach by* the program whose output surprises.
- **Attributes, inheritance, iterators.** Attribute lookup is instance, class, parent class, and methods bind `self`. An iterator is a position in a sequence that moves only forward.
- **Generators, efficiency.** `yield` pauses a frame. Order of growth is a statement about what happens when the input doubles. *Teach by* doubling $n$ in a table.
- **Scheme, ADTs.** The program is a list. An abstraction barrier is a promise not to look.
- **Interpreters.** Eval looks at the expression and asks what kind it is, apply runs the body; they call each other. *Teach by* tracing one nested call.
- **Browsers, SQL, testing, tracing.** SQL describes the rows wanted, not the steps; `group by` changes what a row is. A test is an example chosen because a wrong program would fail it.

## Math 54

- **Row reduction.** Every step can be undone, so nothing is lost; the pivots are what the choices cannot change.
- **Vectors, $A\mathbf x=\mathbf b$, solution sets.** The same numbers read by rows are planes meeting and read by columns are a recipe. Which $\mathbf b$ is a question about the columns.
- **Independence, linear maps.** A map that respects combinations is known once it is known on a basis; that is why there is a matrix.
- **Matrix algebra, inverses.** Multiplication is composition, and the strange rule is forced. For a square matrix, counting pivots makes onto and one-to-one the same thing.
- **Determinants, vector spaces.** One number for how area changes; row replacement slides a side along itself. A vector space is whatever lets the old proofs run unchanged.
- **Bases, dimension, rank.** Too few vectors miss something, too many repeat; the exact number does not depend on the basis. Columns are either pivots or free, and that count is the Rank Theorem.
- **Coordinates, eigenvalues.** The vector stays, its address changes. An eigenvector is an input whose output is on the same line.
- **Diagonalization, complex eigenvalues.** In the right coordinates the map does one number at a time. When no real line is kept, the map is turning.
- **Orthogonality, projection.** The closest point is where the error is perpendicular. With perpendicular axes each coordinate can be found alone.
- **Gram–Schmidt, least squares.** Remove the part already accounted for. A system with no solution still has a nearest one.
- **Symmetric matrices, SVD, second-order equations.** Every matrix takes some perpendicular axes to perpendicular axes. For $ay''+by'+cy=0$, position and velocity are the two free numbers, so two solutions are enough.
- **Undetermined coefficients.** Guess a family closed under differentiation, and match. If the guess is already a homogeneous solution it produces $0$, which is why $t$ appears.
- **Linear systems of ODEs.** On an eigenvector direction the system is $u'=ru$.
- **Complex eigenvalue systems.** A real system has real solutions inside the complex one.
- **Fourier series.** Projection again, with functions as vectors and waves as perpendicular axes.

## Math 110

- **Fields, subspaces.** Closure under the two operations is all that is ever used.
- **Bases, dimension.** Exchange: an independent list can never be longer than a spanning one.
- **Linear maps, matrices.** A linear map is a free choice of images for a basis.
- **Isomorphisms, products, quotients.** A quotient declares the vectors of $U$ to be $0$ and keeps whatever still makes sense.
- **Duality.** Functionals are measurements; a map turns measurements on $W$ into measurements on $V$, so the arrow reverses.
- **Eigenvalues, PageRank.** $I,T,T^2,\dots$ must become dependent; factoring the relation gives an eigenvalue. That argument explains why $\mathbb C$ is needed.
- **Diagonalization, minimal polynomial.** $m_T$ is the shortest equation $T$ satisfies, and its factors split $V$.
- **Generalized eigenvectors, Jordan form.** Eigenvectors may not fill $V$; vectors that $T-\lambda I$ kills after several applications always do.
- **Trace, inner products.** Trace does not see the basis. An inner product is what must be added to a vector space to speak of length.
- **Orthogonality, projections, Riesz.** Perpendicular bases decouple coordinates; every functional is "inner product with something".
- **Adjoints, spectral theorem.** $T^*$ is $T$ moved to the other side of the inner product. Self-adjoint operators behave like real numbers, normal ones like complex numbers.
- **Positive operators, isometries, SVD.** The analogy with $z=e^{i\theta}|z|$ is the content of polar decomposition.
- **Complexification.** Solve over $\mathbb C$, then use conjugation to find what was real.
- **Determinant.** There is only one way, up to scale, to measure oriented volume; so $T$ changes every such measure by the same factor.

## Math 52

- **Parts, rational functions, trigonometric powers.** (Apostol 5.9, 6.23, 6.24.) There is no formula for the integral of a product, so every method changes one integral into another. The difficulty is seeing which change makes it easier. *Teach by* trying a choice that makes the integral harder beside one that makes it easier, by asking who could have produced a given rational function by adding fractions, and by giving many integrals to practice on. Parts also gives bounds for integrals that cannot be evaluated, and u = tan(x/2) comes from lines through one point of the unit circle.
- **Trigonometric substitution, choosing a method, arc length, surface area.** (Apostol 6.24, 14.10-14.12.) A root of a quadratic is not removed by naming it, as Week 1 removed a root of a linear expression, because $x$ is then the root of a quadratic in the new variable. The circle is already parametrized by the angle: $\sqrt{1-x^2}$ is the second coordinate of the point of the unit circle whose first coordinate is $x$, so $x=\sin t$ removes the root, and the antiderivative of $\sqrt{1-x^2}$ is visibly a sector plus a triangle. The other two quadratic forms use the other two forms of Pythagoras. The difficulty is the way back to $x$: the range of $t$, the triangle, and the sign of the root when $x<-a$. Choosing a method is classification by what the integrand contains. *Teach by* families of integrals that differ in one symbol and need different methods, and by integrals that have no elementary antiderivative. Arc length: a curve has no length until one is defined. Inscribed polygons only grow when points are added, and each side is at most the integral of the speed over its piece, so the least upper bound exists, and the arc-length function has the speed as its derivative because it is squeezed between a chord and that integral. *Teach by* polygon lengths of the parabola approaching the number found by substitution and $\sec^3$. Exam curves are made so that $1+f'^2$ is a square; the ellipse gives an integral with no elementary antiderivative. A surface of revolution is measured by bands of slant width $ds$ at radius $f$; a zone of a sphere has area $2\pi Rh$, which depends only on its height.

## Math 53

- **Vectors, dot and cross product.** (Apostol 12.1-12.14, 13.9-13.13.) A drawing of space does not show true lengths and angles, so they must come from the coordinates. The dot product is the number that must be 0 when the theorem of Pythagoras holds for the triangle on two vectors. Projections, the Cauchy-Schwarz inequality and then the angle follow from it, and all of this is true in n-space. The cross product is the solution of two perpendicularity equations, and its components are areas of projections. *Teach by* asking for a right angle, a part of a force or an area first and letting the product appear in the answer. Cramer's rule is one use of a vector perpendicular to two others.
- **Lines, planes, quadric surfaces.** (Apostol 13.1-13.8, 13.15-13.17.) A line is the set of points reached from one point by multiples of one direction, and a plane by combinations of two. Both descriptions produce points. The opposite question, whether a given point is on the set, needs a test. In 3-space one perpendicular vector gives that test for a plane: $X$ is on it when $(X-P)\cdot n=0$, and written out this is $ax+by+cz=d$. So the coefficients of a linear equation are a normal vector, and every distance is a component along a normal: point to plane, parallel planes, and skew lines via the cross product of their directions. The difficulty is that each object has two forms, the parametric one that generates points and the Cartesian one that tests them, and each question is easy in one form and hard in the other. Parameters are also not unique. *Teach by* eliminating the parameters of a plane by hand, then getting the same equation in one line with the cross product. Show one picture of distance as a projection onto the normal. A surface that cannot be drawn is read from its slices: hold $x^2+y^2-z^2=k$ fixed and change $k$ from $1$ to $0$ to $-1$, so the narrowest circle shrinks to a point and the surface splits in two. Then count the signs of the squares.
