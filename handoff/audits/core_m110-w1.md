# Core-idea audit: m110-w1 (2026-08-31-sets-fields-subspaces/handout.tex)

Sources compared: lecture notes (Hammond, 4 Sept 2026) chapters "Sets and fields", "Vector spaces", "Proofs and how to write them"; Axler 1.x. Handout read in full at section openings and key subsections; nothing edited.

## Per-section core idea and verdict

| Section | Core idea in the course's own words | Verdict |
|---|---|---|
| 1 Proofs (and Direct / Contrapositive / Contradiction / Induction / Counterexamples) | A proof is a finite list of lines, each with a reason (hypothesis, definition, earlier result, rule of logic); written proofs compress the list. The definition does two jobs: it unfolds the hypothesis and tells you the form the conclusion must take. | PASS. Handout opens on exactly this (finite list; cancellation with a reason per line; "definition used twice"). |
| 2 Sets and functions | Language only, plus ONE fact that "returns throughout the course": for finite sets of the same size, injective iff surjective, and dimension will later play the role of size. Destination is the vector-space definition. | FAIL (see 4a). Opener is "x^2=1 is two claims, so every set equality is two inclusions". That is a proof-technique remark, not the course's reason for the chapter. The pigeonhole subsection never says this fact is the reason the section exists or what it turns into; the only forward pointer is one sentence deep in the Subspaces section (line ~1113). |
| 2.1 Images and preimages | Not in the notes' Chapter 1 (the notes use "image" only in passing, "preimage" only in later chapters). Handout adds it as a tool for later weeks. | PASS as supplementary. Flag: no course-given motivation exists, so keep it short. |
| 2.2 Finite sets of equal size | See Sets and functions: the pigeonhole equivalence, with "dimension will be cardinality" as the payoff. | PASS locally (3-element try, figure, proof), but its payoff is not stated here. Covered by 4a. |
| 3 Fields | Fields are the number systems used as coefficients throughout; the axioms to attend to are the inverses (vi), (vii); "do not memorize". Many theorems do not care which field. | PASS. "ax=b has exactly one solution iff inverses exist" is the right idea, and "true over every field at once" is the notes' point. |
| 3.1 Consequences | Uniqueness of 0, inverses, 0a=0 proved from axioms alone (formal-proof viewpoint with axioms on the page). | PASS. |
| 3.2 Field with two elements | Smallest field; tables. The notes only state the tables and that finite fields matter in number theory, algebra, cryptography. | PASS. Parity argument is the handout's own device (not in notes, but the notes use parity elsewhere); acceptable. |
| 3.3 Complex numbers | C enters because it appears INSIDE calculations whose answers are real (Cardano formula for x^3-15x-4=0, Bombelli); it is a larger algebraic world where computation stays coherent. Forward thread: FTA, so operators on complex spaces always have eigenvalues while real ones need not; R vs C will change the structure of operators. | FAIL (see 4b). Cardano/Bombelli story and the conjugate-inverse computation are present and correct, but the section never states the forward reason (algebraic completeness, eigenvalues). It ends as "C is a field". No mention of FTA or eigenvalues anywhere in the file (grep: 0 hits). |
| 4 Vector spaces | A vector space keeps exactly the operations needed to form linear combinations while letting vectors be tuples, functions, sequences, polynomials; the same argument then applies everywhere. Basic example F^n; F^S with F^n the case S={1..n}. | PASS. Opener says this ("rules of arithmetic that lists obey ... true for lists, functions and sequences at once"). |
| 4.1 Consequences | 0v=0, lambda0=0, (-1)v=-v, uniqueness, same proof as for fields. | PASS. |
| 5 Subspaces | A subspace is a subset containing 0 and closed under lambda v+w; it is a vector space in its own right. Examples: continuous/differentiable functions, recurrence space (determined by first two entries; revisited at linear maps). | PASS. Leading with "seven axioms reduce to two checks, only membership can fail" is the notes' idea made precise. |
| 5.1 Functions and sequences | Continuous/differentiable functions and the Fibonacci recurrence space are subspaces. | PASS. Limit rule is flagged beyond scope in one plain sentence, as wanted. |
| 6 Sums and direct sums / 6.1 Intersections and sums | Union of subspaces is not a subspace; the correct analogue of union is the sum; U+W is the smallest subspace containing U and W. | PASS. Opener is "smallest subspace containing both", matches the notes. |
| 6.2 Direct sums | Direct sum = counterpart of disjoint union (U cap W = {0}); equivalent to unique decomposition and to "only trivial way to write 0" (Prop 7). Pairwise direct is not enough for three lines in R^2 (failure of distributivity). | PASS. Leads with unique decomposition and the two-planes failure, then U cap W; the disjoint-union analogy is stated at line ~1479, later than ideal but present. |

## 3. Terms and examples the textbook/notes never use, and outside stories

- "Shear": no occurrence in W1 (grep clean). One occurrence exists in week 5 (2026-09-28-quotients-duality, line 631, example label `ex-naturality-shear` and title text) which is outside this task but is exactly the term Aaron objected to.
- No kernel/rank/pivot/determinant/Vandermonde vocabulary in W1.
- Outside examples/devices (not in notes): the "x^2=1 two claims" opener; the F_2 parity proof; images/preimages subsection; well-ordering of N in the induction proof; the cow induction fallacy is in the notes (OK). The Cardano derivation of a+b with 3ab=p is the handout's own expansion of a story the notes only cite (the notes quote the formula result and (2+i)^3=2+11i); acceptable, it is the course's story.
- Outside story replacing the course's reason: only in Sets and functions (4a).

## 4. Replacement openings for each FAIL

### 4a. Section "Sets and functions" (replace the first paragraph only)

This section fixes the language of sets and functions and proves one fact that will be used all semester. If A and B are finite sets with the same number of elements, then a function f: A -> B is injective if and only if it is surjective. Take A = B = {1,2,3} and try to build f with two equal values: the three inputs then hit at most two outputs, so some output is missed; and if some output is missed, three inputs share at most two outputs, so two inputs have the same value. This is the pigeonhole principle. It fails for infinite sets, since n -> n+1 on N is injective and misses 1. For vector spaces, "number of elements" will be replaced by dimension, and the same equivalence will hold for linear maps between spaces of equal dimension; dimension plays the role of size.

(Keep the rest of the section. The "every set equality is two inclusions" sentence moves to just before the double-inclusion example.)

### 4b. Subsection "Complex numbers" (replace the first paragraph's framing and add the forward reason after the Bombelli example)

Complex numbers did not first appear to solve x^2+1=0. They appeared inside a calculation whose answer is real: the cubic formula for x^3=15x+4 has the real root x=4 but produces sqrt(-121) on the way. Bombelli computed with sqrt(-1) by the ordinary rules of algebra, and the imaginary parts cancelled, leaving 4. So C is a larger number system in which a computation can be carried out even when the question and the answer are both real. Later, C will matter in a second way: every nonconstant polynomial has a root in C (the Fundamental Theorem of Algebra, proved later), so every operator on a finite-dimensional complex vector space has an eigenvalue, while an operator on a real vector space need not. The choice of scalars R or C will change the structure of operators.

(Then continue with the existing Cardano steps, the Bombelli example, the definition of C, and conjugation. Add the FTA/eigenvalue forward sentence at the end of the subsection if the opener is kept shorter.)

### Optional (PASS, tighten only if desired): Direct sums

Move the sentence at line ~1479 ("U cap W = {0} is the counterpart for subspaces of two sets being disjoint") to the end of the opening paragraph, so the notes' picture (direct sum = disjoint union) and the unique-decomposition idea are stated together.
