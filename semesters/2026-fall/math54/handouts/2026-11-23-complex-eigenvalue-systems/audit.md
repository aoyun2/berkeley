# Packet Audit: MATH 54 Week 14 — Systems with Complex Eigenvalues (`2026-11-23-complex-eigenvalue-systems`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf`, `solutions.pdf`.
  - Primary textbook verified directly via PyMuPDF against `math 54.pdf` (Lay–Nagle–Saff–Snider, 2nd Custom Edition for UC Berkeley), **Nagle Section 9.6** (PDF pp. 750–754, book pp. 534–538).
  - Separate lecture notes and homework syllabus sheets for Week 14 were not present in the repository; no unverified homework numbers were invented. Per `standards/handout-standard.md` Section 5b and Week 14's past-due review status, complete worked solutions are authored in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Extract two linearly independent real solutions from a complex conjugate eigenpair $r=\alpha\pm i\beta$, $\vv z=\vv a\pm i\vv b$ via Euler's formula, and prove linear independence on $(-\infty,\infty)$ (Theorem + Proof, Nagle 9.6 Eqns. (6)--(7) & Prob. 15; `P1`, `P2`).
  2. Solve $2\times 2$ and $3\times 3$ constant-coefficient IVPs and build real fundamental matrices (Worked Ex. 1 = Nagle 9.6 Ex. 1; Worked Ex. 2 = Nagle 9.6 Prob. 14; `P2`, `P3`, `P4`).
  3. Set up coupled mass--spring systems in normal form and compute angular and normal frequencies (Nagle 9.6 Ex. 2; `P6`).
  4. Classify $2\times 2$ phase portraits (center, spiral sink, spiral source) via $\alpha=\frac{1}{2}\tr A$ and determine rotation direction via $A\vv e_1=(a_{11},a_{21})^{\mathsf T}$ (Figure 2, Worked Ex. 4; `P1`, `P5`).
  5. Apply complex eigenpairs to Cauchy--Euler systems and asymptotic stability criteria (`P7` = Nagle 9.6 #18; `P8` = Nagle 9.6 #23b, #24).
- **Prerequisites & Cross-Week Links:** Links to Weeks 4–5 (invertibility/determinants), Week 8 (`thm-lay-5-9`, complex eigenpairs of real matrices), Weeks 11–12 (`lemma-nagle-4-2`, Euler's formula & real/imaginary splitting), and Week 13 (`thm-nagle-9-2`, `thm-nagle-9-3`, `thm-nagle-9-5`, normal form and eigenvalue method).
- **Verification Record (2026-11-30):**
  - SymPy symbolic verification: all eigenvalues, complex eigenvectors, real fundamental solutions ($\vv x'=A\vv x$), Wronskians, IVPs, coupled-spring biquadratic roots, and Cauchy--Euler solutions checked (`0` discrepancies).
  - LaTeX two-pass compile (`pdflatex -interaction=nonstopmode -halt-on-error`) and visual/PyMuPDF page-break inspection recorded after compilation.
