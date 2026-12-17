# Core-idea audit: m110-w4 (2026-09-21-isomorphisms-products-quotients/handout.tex)

Sources read: Hammond lecture notes (4 Sept 2026) chapters "Isomorphisms [10-11]" and "Products and quotient spaces [11-12]", the course-profile, and the handout. The notes' own framing: "A linear isomorphism is a reversible change of linear description. Two isomorphic vector spaces have the same linear structure, even when their elements look different"; isomorphic spaces are "for most purposes the same", T is a "relabeling"; "dimension will turn out to classify vector spaces up to isomorphism; choosing a basis is precisely the act of identifying an abstract n-dimensional space with F^n". Products "keep several components side by side"; the quotient V/U "treats vectors that differ by an element of U as equivalent", "we are not allowed to look at the y-component, so (1,2) and (1,4) become equal" for U=span((0,1)); these constructions are for "when an operator preserves part of a space and we want to study separately what happens inside that part and what remains after it has been collapsed".

## 1. Core idea and verdict per section

| Section | Core idea in the course's vocabulary | Verdict |
|---|---|---|
| Prerequisites | Recalled facts. | PASS |
| Invertible linear maps and isomorphisms | T is an isomorphism: a reversible relabeling that carries the sums and scalar multiples of V to those of W, so V and W have the same linear structure; T is invertible iff injective and surjective. | FAIL |
| Dimension decides which spaces are isomorphic | V is isomorphic to W iff dim V = dim W; choosing a basis of V is choosing an isomorphism V -> F^n. | PASS (the proof sends basis to basis by the linear map lemma; Example ex-coordinates-isomorphism states "choosing a basis is the same as choosing an isomorphism V -> F^n"). Minor: that sentence belongs in the lead. |
| One-sided inverses | In finite dimensions ST=I iff TS=I; in infinite dimensions (P(R), D and antiderivative) it fails. | PASS |
| Inverting a 2x2 matrix over any field | The "computational aside" of the notes: A adj(A) = (ad-bc)I, so det A != 0 gives A^-1. | PASS |
| Change of basis | The same operator has different matrices in different bases (the notes' central idea: M(T) is a coordinate description of an intrinsic map); the new matrix is A^-1 M(T) A. | FAIL (partial) |
| Products of vector spaces | V1 x ... x Vm keeps the components side by side; dim = sum of dims; the map Gamma(u1,...,um)=u1+...+um from the product to the sum is injective exactly for a direct sum. | PASS (leads with the Gamma count 3=4-1 and rank-nullity, the notes' own Prop. 37 use) |
| Affine subsets and quotient spaces | V/U is V with a coarser "=": v and w are the same element when v-w is in U (for U=span((0,1)) the quotient cannot see the y-component, so (1,2)=(1,4)). | FAIL |

### Reasons for the FAILs
1. **Isomorphisms.** Leads with "T is invertible when Tv=w has exactly one solution for every w" and a polynomial-interpolation computation (p(0),p(1),p(2)). The notes' reason is different: an isomorphism is a relabeling that preserves linear structure, so two isomorphic spaces are the same space with different names. The relabeling idea appears only after Def. 21 (three sentences, "carries every statement about sums and scalar multiples in V to the same statement in W"). The interpolation example is a good example but the idea is stated after the machinery, and the opening sells "unique solutions" instead.
2. **Change of basis.** Opens with the diagonal matrix and "its 100th power is easier to compute". The notes frame the topic as: one operator, many matrices (choosing another basis gives a different matrix describing the same transformation). The handout never states that sentence at the start; the first sentence is the formula M(T,B') = A^-1 M(T,B) A. The 100th-power motivation points forward to diagonalization, which the course reaches in a later week.
3. **Affine subsets and quotient spaces.** Leads with the solution sets of T(x,y)=x, "can the lines be added and scaled without T", the choose-a-point guess and the well-definedness question. That is a valid route, but the course's idea ("vectors that differ by an element of U are treated as the same; U is the part we are not allowed to look at") is stated only in a Caution (zero vector (0,5)+U) after Def. 22 and Def. 24, and in the Prop. 39 sentence. The reader reaches the definition v+U=w+U iff v-w in U without the picture of "collapsing" U, which is the picture the notes give. The translate figure shows the lines but not the identification.

## 2. Outside vocabulary, examples and stories

- "coset" (lines 735, 870, 898, 902, 930, and again in the W5 handout): 0 occurrences in the notes and in math_110_pdf.txt. The course says "affine subset", "affine subset parallel to U". The handout also uses "translate" for v+U: 0 occurrences of "translate" in math_110_pdf.txt and 1 in the notes (not as a term for v+U). Both words are outside the course's vocabulary for this object; the course term is "affine subset v+U parallel to U".
- "natural" and "natural guess" (line 699) used informally: fine; the notes use "natural isomorphism" informally too.
- Polynomial interpolation as the opening example of isomorphisms (line 69 onward, fig-interpolation): not an example of the notes (the notes' isomorphism examples are S and T on P(R), P_2 vs R^3 style coordinate maps, and the 1x2 matrix).
- "Diagonalizing change of basis", "100th power": the notes' week 4 does not motivate change of basis with powers; eigenvalues come later.
- The example F_p = Z/pZ as translates of pZ: not in the notes; it is an addition, and "translates"/"coset" appear there too.
- "shear": not present in W4 (grep found none; it appears in the W5 file as ex-naturality-shear).

## 3. Replacement openings for each FAIL

**Invertible linear maps and isomorphisms (replace the first two paragraphs; the interpolation computation and fig-interpolation can follow as the first example).**
A linear map T: V -> W is a relabeling of V by the elements of W when it can be undone: there is a linear S: W -> V with ST=I_V and TS=I_W. Then every sum and scalar multiple in V corresponds to the same sum and scalar multiple in W, so V and W have the same linear structure even if their elements look different, and we write V is isomorphic to W. Smallest example: P_2(R) -> R^3, a+bx+cx^2 -> (a,b,c), relabels each polynomial by its coefficients, and adding polynomials is adding triples. Another example is T(p)=(p(0),p(1),p(2)): its inverse sends (y0,y1,y2) to the one quadratic through those three values, which is the interpolation formula. This leads to the definition (Def. 21), to uniqueness of S, and to the test that T is invertible iff injective and surjective.

**Change of basis (replace the first paragraph before "Start with a vector").**
A linear operator T on V has no matrix until a basis is chosen, and a different basis gives a different matrix for the same T. For T(x,y)=(2x+y,x+2y), the matrix in the standard basis is [[2,1],[1,2]], and in the basis (1,1),(1,-1) it is [[3,0],[0,1]]: in the second basis T(1,1)=3(1,1) and T(1,-1)=1(1,-1). So the question is how to compute M(T,B') from M(T,B) without recomputing each T u_k. The answer needs the matrix that converts B'-coordinates of a vector into B-coordinates, whose columns are the vectors of B' written in B. This leads to M(v,B)=A M(v,B') and M(T,B')=A^-1 M(T,B) A.

**Affine subsets and quotient spaces (replace the first paragraph and the guess about adding lines; keep the figures and everything from Def. 22).**
For a subspace U of V, the quotient V/U is V with vectors that differ by an element of U treated as equal. Take U=span((0,1)) in R^2: R^2/U cannot see the y-component, so (1,2) and (1,4) are the same element, and each element of R^2/U is a vertical line x=c, namely (c,0)+U. Adding two such lines is adding any points on them, and the vertical line through the sum does not depend on which points were chosen, because a change of point changes the sum by an element of U. This leads to the affine subsets v+U, to the criterion v+U=w+U iff v-w in U (Prop. 39), to the vector space V/U with operations (v+U)+(w+U)=(v+w)+U, and to the isomorphism R -> R^2/U that matches the line x=c with the number c.

## 4. Other findings (not FAILs)
- Replace "coset"/"translate" by the course's term "affine subset v+U (parallel to U)" wherever v+U is named, including the Caution, the Cosets shortcut, the F_p example, and the cross-reference to the next week's file (this is the vocabulary correction asked for in the brief; the reference text above describes where the words are).
- Products of vector spaces: the notes' reason (products keep components side by side; V_i embeds as {0} x ... x V_i x ... x {0}) is present in the proof of Prop. 35; the lead through Gamma and rank-nullity matches the notes' Prop. 37.
