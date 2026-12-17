# Core-idea audit: m110-w2 (2026-09-07-bases-dimension/handout.tex)

Sources compared: lecture notes (Hammond, 4 Sept 2026) chapters "Linear independence and span" and "Dimension"; Axler Ch. 2. Handout read at every subsection opening and the key propositions; nothing edited.

## Per-section core idea and verdict

| Section | Core idea in the course's own words | Verdict |
|---|---|---|
| Prerequisites (W1-W3) | Recall of subspaces, sums, direct sums, 0-product. | PASS (recall list; not a concept section). |
| 1 Span, independence, bases | A finite list describes a whole space only if (a) every vector can be built from it and (b) the description is unique. Span gives existence, independence gives uniqueness, a basis is where they meet and gives coordinates. Packaged as Phi: F^m -> V: Phi surjective iff spans, injective iff independent, so basis = bijective Phi, inverse = coordinates. | PASS. Opens with "describe each v by a list of numbers", works the plane P in R^3 where one vector gets two coefficient lists and another gets none, then states Phi and "surjective/injective" exactly as the notes do. |
| 2 Polynomial spaces, monomial basis | P(R) has basis 1, x, x^2, ...; a polynomial is zero iff all coefficients are zero. | PASS. Opening question (can two coefficient lists give the same function) is the notes' content. Flag: handout restricts to F = R or C and notes the F_2 failure; notes Example 15 says "dim P_r(F) = r+1" for any F, which is false over finite fields. The handout is right; just be aware it departs from the notes. |
| 3 Testing independence and span | Write the defining equation with unknown scalars and solve (computational method). | PASS (method section; notes have no separate motivation). |
| 4 Reducing a spanning list to a basis | Linear Dependence Lemma: in a dependent list, take the largest j with nonzero coefficient; v_j is in the span of the earlier vectors and can be deleted without changing the span. Repeating this extracts a basis from any finite spanning list: "keep removing redundancy". | PASS. Opens with the claim and the plane P example, explains which vectors can be deleted and why the largest index. |
| 5 Independent lists no longer than spanning lists | Replacement mechanism "one new e goes in, one unused f goes out": spanning lets e_k be written in the current list, independence forces that expression to use an unreplaced f, so f is exchanged for e_k; after m replacements the list still spans. Also gives basis extension and Example 11 (no 3 independent vectors in F^2; three lines in R^2 never form a direct sum). | PASS. Handout runs the exchange on P (f1,f2 -> u1,u2) with a figure, then states the general mechanism. |
| 6 Infinite sets | Optional remark: linear combinations are finite, so an infinite basis still uses finite sums; monomials are a basis of P(R), e_k are independent but not spanning in F^infinity; Zorn for existence. | PASS. Opener ("combinations are finite sums") is the notes' point. |
| 7 Dimension | Any two bases have the same length (from the length bound in both directions); dimension measures how many independent directions a space has, as cardinality measures how many elements a finite set has. Counting principle: d independent vectors in a d-dimensional space leave "no room" for another direction, so they span; d spanning vectors have no redundancy, so they are independent. For U in V: dim U = dim V implies U = V, as A subset B, |A|=|B| implies A=B. | FAIL, minor (see 4a). All results are present, but the opening sentence is "we can attach a single coordinate count to each space", and "dimension = number of independent directions / the cardinality analogy" is stated only in the paragraph before Prop 13, after Prop 12 and the standard dimensions. The notes make it the section's main idea. |
| 8 Dimension of a sum | To relate dim(U+W) to dim U, dim W and dim(U cap W): choose compatible bases (start with a basis of U cap W, extend inside U and inside W). A basis of U cap W is hard to find directly, so the formula computes it from the three easy numbers. For direct sums dimensions add; there is no inclusion-exclusion for three subspaces (three lines in F^2). | PASS. Handout opens with the formula, the failed guess dim U + dim W, the overlap in R^3, then compatible bases. The "hard to find directly" point is stated. |

## 3. Terms and examples the textbook/notes never use, and outside stories

- "Shear": not used in W2 (grep clean).
- No outside vocabulary found (checked kernel, null space, isomorphism, rank, pivot, row reduction, matrix, determinant, Vandermonde, Lagrange): none appear in the body; "axiom of choice" appears in the infinite-dimensional remark and the notes use it the same way.
- Mild departures from notes' reasons (not outside stories):
  - Section 1 and the exchange section use the plane P = {2x - y + z = 0} as the running example. The notes use F^n, F^S and arithmetic sequences. P is a concrete picture of exactly the notes' existence/uniqueness idea, so it stays.
  - The F_2 caution about polynomial functions (G1 false over finite fields) is not in the notes, but is correct and relevant to "P_m(F) has dimension m+1".
- No outside story replaces the course's reason anywhere in W2.

## 4. Replacement opening for the FAIL

### 4a. Subsection "Dimension" (replace the first paragraph only)

A finite set A has a size |A|, and the facts about sizes are counting facts: d distinct elements of a d-element set are all of it, and a function between two d-element sets is injective exactly when it is surjective. For a vector space, the number of independent directions plays the role of size. The length bound (Prop. 10) shows that this number does not depend on the basis: an independent list is never longer than a spanning list, so two bases are each no longer than the other. The common length of all bases is dim V. Once dim V = d is known, a list of d vectors has no room for one more independent direction and no redundancy to remove, so it only has to be checked for one of the two properties (Prop. 13), and a subspace of dimension d is the whole space (Prop. 14).

(Then the existing proof of Prop 12 and the standard dimensions follow. The later paragraph "The model is a finite set A with d elements..." before Prop 13 can then be shortened to a back-reference to this opening.)
