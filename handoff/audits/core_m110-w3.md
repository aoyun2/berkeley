# Core-idea audit: m110-w3 (2026-09-14-linear-maps-matrices/handout.tex)

Sources read: Hammond lecture notes (4 Sept 2026) chapters "Linear maps [6-8]" and "Matrices [8-10]", the course-profile, and the handout. The notes' own framing: linear maps are the maps that preserve vector-space structure; "a linear map is determined by what it does to a basis"; null space and range "record what information is lost and what information survives"; rank-nullity = an adapted basis "separates the directions that are lost from the directions that survive"; a matrix is a coordinate description of an intrinsic map, "the jth column records where the jth basis vector is sent", matrix multiplication records composition; stochastic matrices describe repeated evolution of probability distributions.

## 1. Core idea and verdict per section

| Section | Core idea in the course's vocabulary | Verdict |
|---|---|---|
| Prerequisites (W1-W5) | Recalled facts only. | PASS |
| Linear maps (sec-linear-maps) | Linear maps are the functions that respect linear combinations, so T(c1 v1+...+cn vn)=c1 Tv1+...+cn Tvn, so a basis determines the map. | FAIL (partial) |
| Adding and composing | Maps can be added, scaled, composed; L(V,W) is a vector space, so S^2=S+I is an equation between maps. | PASS |
| A linear map from its values on a basis | A basis fixes a linear map, and any assignment of values on a basis gives one (Prop. 21). | PASS |
| Null space and range | null T records which input directions T loses; range T records what survives. | FAIL |
| Rank-nullity | Extend a basis of null T to a basis of V: the added vectors map to a basis of range T, so lost directions + surviving directions = dim V. | PASS (adapted-basis split is shown with D and fig-adapted-basis before the theorem) |
| Consequences of rank-nullity | Linear pigeonhole principle: dim replaces cardinality. | PASS (same analogy as the notes) |
| The matrix of a linear map | M(T) records where each basis vector goes: column j = coordinates of T v_j. | PASS (opens with exactly that count and a worked 3x2 example) |
| Computing Tv from the matrix | M(Tv)=M(T)M(v): the matrix is a faithful coordinate description. | PASS |
| Composition and the matrix product | Matrix product is defined so that M(ST)=M(S)M(T); entrywise product is wrong because columns mean "images of basis vectors". | PASS |
| Rank: columns and rows | Not in the notes or in the course materials folder (materials/, private, never committed) math_110_pdf.txt (no hit for "column rank"/"row rank"). The handout motivates it by counting solutions of Ax=0. | PASS on intuition; flagged below as outside the course text |
| Linear systems | Solutions of Ax=b are x0 + null A (apply the earlier Tv=w proposition to L_A). | PASS |
| Stochastic matrices and Markov chains | Notes: a stochastic matrix is applied repeatedly to evolve a probability distribution; its columns say what it does to the standard basis vectors; total probability is preserved. | FAIL (partial) |

### Reasons for the FAILs
1. **Linear maps.** Opens with "the equations of this course have the form Tv=w" (system, differential equation, recurrence). That is an equation-solving story; the course introduces linear maps as structure-preserving maps and then says the principle "a linear map is determined by a basis". The property T(lambda u+v)=lambda Tu+Tv appears only after three examples, and the sentence "linear maps are the maps that preserve the vector space structure" never appears. The basis-determination idea (T(3,-2) from two values) is correct and well placed; the opening is not.
2. **Null space and range.** Leads with "Tu=Tv iff T(u-v)=0" and the two questions about solving Tv=w. The course's reason for these two subspaces is what T loses and what T keeps. The handout never says that; "lost"/"survive" do not occur in the text. The fiber figure (fig-fibers) draws the right picture, but the opening does not tell the reader what the picture shows.
3. **Stochastic matrices.** Opens with a surfer clicking random links on web pages A, B, C. The notes introduce Markov chains as repeated application of a stochastic matrix to a probability vector; the random surfer appears only later, in the PageRank section. Outside story replacing the course's own reason.

## 2. Outside vocabulary, examples and stories

- "fiber" (lines 494, 551, 1222; the label of fig-fibers): not in the notes or the textbook; the notes say "solution set", "affine subset".
- "coset" appears in the W4 file; in W3 there is none. (See W4.)
- "kernel", "image": in Def. 14 of the notes ("null(T) = ker(T)", "range(T) = im(T)"); allowed.
- "random surfer / web page / click" (lines 1259, 1278, 1281): the surfer story is the notes' PageRank material, introduced later; it is not the motivation of Markov chains in the notes.
- "outer product" and "rank-one": not used in W3 (grep found none). "shear": not present in W3 (grep found none).
- Row rank = column rank section: the result and its factorization proof are not in the notes; the handout's motivation (count null A by columns or by rows) is its own. Keep it, but it is outside what the notes teach, so it must not be presented as the course's reason.
- The Tv=w equation story (opening of Linear maps and Null space and range): not the course's reason.

## 3. Replacement openings for each FAIL

**Linear maps (replace the first paragraph and the three bullets; keep the T(3,-2) computation and everything after).**
Vector spaces have two operations, addition and scalar multiplication, so the maps worth studying are the ones that respect them: T is linear when T(lambda u + v) = lambda Tu + Tv, that is, T sends every linear combination to the same linear combination of the images. Differentiation on P(R), the shift on sequences, and a map x -> Ax are examples, and (a+1, b) on R^2 is not. The first consequence: if T(1,0)=1+x and T(0,1)=x^2 for a linear T: R^2 -> P_2(R), then T(3,-2)=3(1+x)-2x^2, and in the same way T(a,b)=a(1+x)+b x^2 for all (a,b). Two values fix T everywhere, because every vector is a combination of a basis. The picture is the grid of fig-linear-grid: Tv is built from Te1 and Te2 by the same coefficients as v is built from e1 and e2. This leads to the definition and to the Linear map lemma (Prop. 21).

**Null space and range (replace the first two paragraphs and the bullets; keep the definition, the proposition on Tv=w and fig-fibers).**
A linear map T: V -> W can lose information: different inputs can have the same output. Take T(x,y)=x on R^2. The whole line {(0,y)} is sent to 0, so T cannot see the y-direction, while the outputs fill R. The two subspaces that record this are null T = {v : Tv=0} (the directions T loses) and range T = {Tv : v in V} (the part of W that survives). Two inputs have the same output exactly when their difference lies in null T, since Tu-Tv=T(u-v), so T is injective iff null T={0}, and surjective iff range T=W. This leads to the definition of null T and range T, the solution set v0 + null T of Tv=w, and, by counting the directions lost and the directions that survive, to rank-nullity.

**Stochastic matrices and Markov chains (replace the surfer paragraph; keep the graph, which can be relabeled as three states A, B, C).**
A system has three states A, B, C, and p = (p_A, p_B, p_C) is the probability distribution over them. Column j of a matrix P records where state j goes: P e_j is the distribution one step later when the system is certainly in state j. By linearity the distribution after one step from any p is Pp = p_A Pe_A + p_B Pe_B + p_C Pe_C, and after k steps it is P^k p. In the example, column A says that from A the system stays in A with probability 1/2 and moves to B with probability 1/2. This is the matrix-of-a-map idea applied to one operator that is applied again and again, and it leads to the definition of a stochastic matrix, to the proof that Pp is again a probability vector, and to P^k p0.

## 4. Other findings for the handout (not FAILs)
- The matrix section should say once, before the first example, that M(T) depends on the chosen bases and that the same T has different matrices in different bases (the notes' central idea of the chapter). The handout says it only in a Caution after the non-standard-basis example.
- Rank-nullity: add one sentence in the course's words, "the added basis vectors are the directions that survive, the basis of null T the directions that are lost".
