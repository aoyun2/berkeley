# Core-idea audit: m110-w5 (2026-09-28-quotients-duality)
Sources: lecture notes ch. 8-10 (Defs 22-29, Props 38-51), HW5. Handout read in full.

## 1. Core idea per section (as the notes motivate it) and verdict
| Section | Core idea in the course's words | Verdict |
|---|---|---|
| 1 Quotient map, First Iso. | V/U is V with "=" made coarser: v,w are the same when v-w in U (R^2/span(0,1): "not allowed to look at the y-component"). Every T collapses the parallel translates of null T to single points of range T, so V/null T = range T; surjective maps are quotients as injective maps are subspaces. | PASS. Opens with T(x,y)=(x+y)(2,1) collapsing the lines x+y=c, then the guess, then the theorem. Gap: the notes' one-sentence idea ("same set, coarser equality") is never stated; only the definition in W5. |
| 2 Maps between quotients | A rule on V/U1 must not depend on which representative is used; T(U1) in U2 is exactly that. | PASS. Leads with x-y vs x on R^2/span(1,1) and a figure. |
| 3 Second/Third Iso. | Second iso is the dimension formula dim(U+W)=dim U+dim W-dim(U∩W) made into one natural isomorphism; third is "quotient of a quotient", used for induction. | PASS. Opens with the dimension formula and the R^2 picture. |
| 4 Dual space | V' = all linear "measurements" of vectors; the dual basis is the coordinate measurements; functionals on F^n are rows. | PASS with gap. Leads with coordinates as two fixed linear functions (course's Ex. 44/Prop. 45 route). The word and idea "linear measurement" (notes' lead sentence) is absent from the whole handout. |
| 5 Double dual | A vector is determined by the values of all measurements (phi(v)=phi(w) for all phi implies v=w); j_V turns v into "evaluate at v", needs no basis, unlike V->V', which depends on a basis. | FAIL (minor): the determined-by-all-measurements idea appears only after the proof (right after Prop. 46), and the opening states j_V and "uses no basis" as a claim. The two-bases-two-isomorphisms paragraph is good. |
| 6 Dual map | T' = phi∘T reverses direction; in dual bases it is the transpose (measurements pulled back along T). | PASS. Leads with why composition only works from W' to V', then rows times A. |
| 7 Annihilators | U^0 = measurements that vanish on U = linear equations U satisfies; null T' = (range T)^0, range T' = (null T)^0. | PASS. Opens with the null-space question for T'. |
| 8 Dual map of a Markov chain | Distributions move by P, reward functionals move by the dual map; the dual map fixes the constant reward (notes: "Distributions and observables"). | PASS. |

## 2. Outside vocabulary / outside stories
- "coset" and "representative": not in the notes or LADR; the course says "translate", "affine subset", "parallel to U", "v+U". The handout uses "coset" throughout (W5 header even titles Def. 22 "Translates (cosets)"). Replace by "translate"/"affine subset".
- "shear": not in visible text, but the internal target id is `ex-naturality-shear` (line 631) for the example T(x,y)=(x+y,y). Rename the id (e.g. `ex-naturality-matrix`) so the word cannot surface in links or logs.
- "level set / level line" (annihilator section, fig): not in the notes; say "the set where phi(v)=c" or drop.
- "covector", "naturality", "natural", "well defined", "inclusion": all in the notes, fine.
- Outside story: none replaces a course reason. Section 8 opens with the web-ranking forward reference (Week 6), which is the course's own application.

## 3. Replacement openings for FAIL
**Section 5 (double dual).** A linear functional is a linear measurement of a vector, and a vector is completely determined by the results of all possible measurements: if phi(v)=phi(w) for every phi in V', then v=w. So there is a natural way to turn v into a measurement of measurements: j_V(v) takes a functional phi and reports phi(v), with no basis and no inner product involved. Compare V -> V': every map we can write down needs a basis (the basis (1,2),(0,1) and the standard basis send v=(1,2) to different functionals), so there is no canonical identification of V with V'. The result is that j_V is injective, an isomorphism when dim V is finite, and it commutes with every linear map T.

**Optional gap fixes (not FAIL).** Section 1, one sentence after the first paragraph: "In V/U, two vectors are equal when they differ by an element of U: R^2/span((0,1)) means we may not look at the y-coordinate, so (1,2) and (1,4) are the same." Section 4, first sentence: "A linear functional is a linear measurement of vectors in V; the dual space V' is the space of all of them, and the coordinate functions of a basis are the first examples."
