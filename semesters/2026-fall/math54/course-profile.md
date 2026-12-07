# Course Profile: MATH 54 (Fall 2026)

- **Term:** Fall 2026
- **Course:** MATH 54 — Linear Algebra and Differential Equations
- **Textbooks:** Lay, Lay, & McDonald, *Linear Algebra and Its Applications*; Nagle, Saff, & Snider, *Fundamentals of Differential Equations*.
- **Topic Sequence in Repo:**
  - Weeks 1–10 (`2026-08-24` to `2026-10-26`): linear systems, row reduction, vectors, independence, linear transformations, matrix algebra, determinants, vector spaces, bases/dimension/rank, coordinates/eigenvalues, diagonalization/complex eigenvalues, orthogonality/projections, Gram–Schmidt/least squares.
  - Weeks 11–15 (`2026-11-02` to `2026-11-30`): symmetric matrices & SVD, second-order ODEs, undetermined coefficients & superposition, first-order linear systems (real & complex eigenvalues), Fourier series & cosine/sine expansions.
  - Finals prep (`finals/`): Final Review packet + Mock Finals 1–4.
- **Policy rule (`handout-standard.md` Section 5b):** No solutions or problem-specific hints for assigned homework exercises that are not yet past due.

## Canonical Notation

| Concept | Canonical LaTeX | Avoid |
| --- | --- | --- |
| Vectors and zero vector | `\vv v`, `\vv x`, `\vv 0` | mixing `\vec{v}` and `\mathbf{v}` |
| Transpose | `A^{\mathsf T}` | `A^T` vs. `A'` |
| Fundamental subspaces | `\Col A`, `\Row A`, `\Nul A`, `\spn\{\dots\}`, `\rank A` | `\ker A`, `\operatorname{im} A` |
| Orthogonal projection | `\proj_W \vv y` | `\mathrm{pr}_W` |
| Inner product and norm | `\ip{f}{g}`, `\|\vv x\|` | `<f,g>` |
| Complex numbers and conjugate | `\CC`, `\bar z`, `\operatorname{Re} z`, `\operatorname{Im} z` | `\Re`, `\Im` |
| Linear ODE operator | `L[y]`, time variable `t` (`y(t)`, `\vv x(t)`) | switching `t` and `x` mid-ODE |
| Fourier half-period | `T` on `[-T, T]` (full period `2T`; note Nagle uses `L`) | mixing `L` and `T` in one derivation |
