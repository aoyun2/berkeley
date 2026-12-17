# Core-idea audit: m110-w6 (2026-10-05-eigenvalues-pagerank)
Sources: lecture notes ch. 11 (Defs 30-32, Props 52-58, Ex. 48-50), HW6. Handout read: all section/subsection openings, definitions, Props 53-58, Google matrix.

## 1. Core idea per section and verdict
| Section | Core idea in the course's words | Verdict |
|---|---|---|
| 1.1 Invariant subspaces, eigenvectors | Break V into pieces T preserves; an eigenline is the smallest piece, where T is only multiplication by a scalar (so T^k v = lambda^k v). A stationary distribution is a direction left fixed, i.e. an eigenvector for 1. | PASS. Opens with exactly this, then A=[[2,1],[1,2]] on its two lines vs the 90-degree rotation. |
| 1.2 Polynomials | Roots of polynomials exist over C even with no formula (FTA); over R factorization stops at quadratics. Needed to factor p(T). | PASS (weak). The lead previews "every operator satisfies a polynomial equation" before p(T) is defined; the R^2+I=0 example carries it. |
| 1.3 Existence of eigenvectors | v,Tv,...,T^n v are dependent; factor the relation over C; (T-lambda I) kills q(T)v. Fails over R (rotation) and in infinite dimensions (p -> xp). | PASS. Opens with the rotation and the dependence argument. |
| 1.4 Computing eigenvalues | Eigenvalues of T = eigenvalues of M(T); 2x2 via det(tI-A); direct computation without a matrix. | PASS. |
| 2 PageRank (intro) | Four questions about P^k p: existence, uniqueness, convergence, rate; all are questions about the eigenvalues of P. | PASS. Opens with the two questions and ties both to eigenvalue 1 and |lambda|. |
| 2.1 Ranking equation | "A page is important when important pages link to it" becomes P r = r. | PASS. |
| 2.2 Iteration | P^k p -> pi; error p^(k)-pi is multiplied by P each step. | FAIL (minor): opens with a 1998 operation-count story (n^3 elimination, "tens of millions" of pages), which the notes do not use; the course's reason is the convergence/rate question already posed. |
| 2.3 Eigenvalues of a stochastic matrix | Every eigenvalue has |lambda| <= 1, so the eigen-components of the error cannot grow. | PASS. Opens with error = P(error), then the l1 size. |
| 2.4 Damping, PageRank equation | Modify the chain (follow a link with probability alpha, else jump to v) so a distinguished stationary state is unique and the iteration contracts. | PASS. |
| 2.5 Google matrix | PageRank equation becomes the eigenvector equation G r = r; R^n = span(r) + H with H = {1^T x = 0} invariant, G = alpha P on H: one fixed direction, deviations shrunk by alpha. | FAIL: machinery first. Opens with "S is not linear, v 1^T has columns v", the whole picture (span(r) + H) appears only in the proposition and the paragraph after its proof. |

## 2. Outside vocabulary / outside stories
- "stretched direction" (Example finding invariant lines): not course vocabulary; say "invariant line" / "eigenvector direction".
- "prevents coordinates from mixing" (1.1 opening): informal, not in notes; the notes say "pieces on which T is simpler".
- The 1998 cost-of-elimination story (2.2): outside.
- "random surfer", "dangling page", "damping parameter", "Google matrix", "l1 norm": all appear in the notes. "Brin and Page" appear in the notes' historical note. No "shear" in this handout.
- Not in the notes: the undamped-failures example is the handout's own, but it is built from Ex. 33 of the course.

## 3. Replacement openings for FAIL
**2.2 Computing a stationary distribution by iteration.** Starting from a probability vector p^(0), the chain gives p^(k)=P^k p^(0). If pi is stationary, then p^(k+1)-pi = P(p^(k)-pi), so each step applies P to the error. Whether the error goes to 0, and how fast, depends on the eigenvalues of P other than 1, because an eigenvector x with Px=lambda x satisfies P^k x = lambda^k x. This is the convergence and rate question asked above, and it is answered by the eigenvalues, not by solving (P-I)pi=0. Result: every eigenvalue of a stochastic matrix has |lambda| <= 1 (Prop. 57), and damping makes every eigenvalue except 1 of modulus at most alpha.

**2.5 The Google matrix.** The PageRank equation r = alpha P r + (1-alpha) v looks affine, but on probability vectors it is the eigenvector equation G r = r for the matrix G = alpha P + (1-alpha) v 1^T, since 1^T x = 1 there. The picture is one fixed direction and one damped complement: the subspace H = {x : 1^T x = 0} of total-mass-zero changes is invariant under G, G acts on H as alpha P, and R^n = span(r) + H (direct sum). Small example: two pages that link only to each other, P=[[0,1],[1,0]], v=(1/2,1/2): r=(1/2,1/2), H=span((1,-1)), and G(1,-1)=-alpha(1,-1), so any deviation along H shrinks by alpha each step. Result: E(1,G)=span(r), and every other eigenvalue of G equals alpha times an eigenvalue of P, so has modulus at most alpha.
