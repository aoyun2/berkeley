# Packet Audit: MATH 54 Week 15 — Fourier Series; Cosine and Sine Series (`2026-11-30-fourier-series`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf`, `solutions.pdf`.
  - Primary textbook verified directly via PyMuPDF against `math 54.pdf` (Lay–Nagle–Saff–Snider, 2nd Custom Edition for UC Berkeley), **Nagle Sections 10.3–10.4** (PDF pp. 787–808, book pp. 571–592).
  - Separate lecture notes and homework syllabus sheets for Week 15 were not present in the repository; no unverified homework numbers were invented. Complete worked solutions for the authored problem set are included in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Prove and use orthogonality of $\{1,\cos\frac{n\pi x}{T},\sin\frac{n\pi x}{T}\}$ on $[-T,T]$ to derive Euler--Fourier formulas (Prop. + Proof, Nagle 10.3 Ex. 2 & Def. 1; `P1`).
  2. Compute Fourier series using even/odd symmetry shortcuts and direct integration by parts (Worked Ex. 1 = Nagle 10.3 Ex. 4; Worked Ex. 2 = Nagle 10.3 Exs. 3 & 5; `P2`, `P3`, `P4`).
  3. Apply Pointwise Convergence (Nagle 10.3 Thm. 2) and Uniform Convergence (Nagle 10.3 Thm. 3) to evaluate jump midpoints, endpoint limits, and infinite series sums (`P2`, `P3`, `P4`).
  4. Apply Termwise Differentiation and Integration (Nagle 10.3 Thms. 4–5), including the discontinuous-extension counterexample $f(x)=x$ (`P5`).
  5. Construct half-range Fourier cosine and sine series on $[0,T]$ via even/odd $2T$-periodic extensions, contrast boundary behavior at $0$ and $T$, and apply to the heat equation (Worked Ex. 3 = Nagle 10.4 Eqns. (2)--(3); Worked Ex. 4 = Nagle 10.4 Exs. 1–2; Figure 2; `P6`, `P7`, `P8`).
- **Prerequisites & Cross-Week Links:** Links to Week 9 (`thm-lay-6-5`, `name-best-approximation-theorem`) and Week 10 (`thm-lay-6-16`) for function inner products and $L^2$ projection, plus Nagle 10.2 separation-of-variables context.
- **Verification Record (2026-11-30):**
  - SymPy symbolic verification: all orthogonality integrals, Euler--Fourier coefficients, half-range series, Basel/alternating sums, and heat-equation coefficients checked (`0` discrepancies).
  - LaTeX two-pass compile (`pdflatex -interaction=nonstopmode -halt-on-error`) and visual/PyMuPDF page-break inspection recorded after compilation.
