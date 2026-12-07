# Course Profile: MATH 110 (Fall 2026)

- **Term:** Fall 2026
- **Course:** MATH 110 — Abstract Linear Algebra
- **Textbook:** Axler, *Linear Algebra Done Right* (4th ed., LADR) and course lecture notes (numbered Definitions/Propositions).
- **Topic Sequence in Repo:**
  - Weeks 1–14 (`2026-08-31` to `2026-11-30`): sets/fields/subspaces, bases/dimension, linear maps/matrices, isomorphisms/products/quotients, duality, eigenvalues/PageRank, diagonalization/minimal polynomial, generalized eigenvectors/Jordan form, trace/inner products, orthogonality/projections, adjoints/spectral theorem, positive operators/isometries/SVD, complexification/real normal operators, determinants.
  - Finals prep (`finals/`): Final Review packet + Mock Finals 1–4.
- **Policy rule (`handout-standard.md` Section 5b):** Homework is ungraded (course grading is quizzes and exams), so homework solutions are included.

## Canonical Notation

| Concept | Canonical LaTeX | Avoid |
| --- | --- | --- |
| Scalar field | `\FF` (`\RR` or `\CC`) | `K`, `\mathbb{K}` |
| Space of linear maps | `\LL(V, W)`, `\LL(V)` | `\operatorname{Hom}(V,W)` |
| Matrix of a linear map | `\MM(T)`, `\MM(T, (v_1,\dots,v_n))` | `[T]_\mathcal{B}` |
| Null space and range | `\nul T`, `\range T`, `\spn(\dots)` | `\ker T`, `\operatorname{im} T` |
| Direct sum and quotient | `U \oplus W`, `V / U` | inconsistent `+` when direct |
| Eigenspace / generalized eigenspace | `E(\lambda, T)`, `G(\lambda, T)` | `V_\lambda`, `K_\lambda` |
| Minimal & characteristic polynomials | `m_T(z)`, `\chi_T(z) = \det(zI - T)` | `p_T(x)` without defining |
| Inner product and norm | `\ip{u}{v}` (linear in 1st slot, conjugate-linear in 2nd), `\|v\|` | `<u,v>`, `(u,v)` |
| Orthogonal complement & projection | `U^\perp`, `P_U` | `\proj_U` |
| Adjoint and positive square root | `T^*`, `\sqrt{T}` | `T^\dagger`, `T^H` |
