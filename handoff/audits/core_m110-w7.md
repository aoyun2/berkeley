# Core-idea audit: m110-w7 (2026-10-12-diagonalization-minimal-polynomial)
Sources: lecture notes ch. 12-13 (Defs 33-36, Props 59-68, Ex. 53-60), HW7. Handout read: all section openings, Defs 34-36, Prop 62, 65, sections 5-7 and 9 openings.

## 1. Core idea per section and verdict
| Section | Core idea in the course's words | Verdict |
|---|---|---|
| 1 Upper-triangular | Triangular form = a nested chain span(v1) in span(v1,v2) in ... of invariant subspaces; asked for when an eigenbasis may not exist (N=[[0,1],[0,0]]). | PASS. Opens with eigenbasis -> diagonal, N has none, "ask for less": T v_j in span(v1..vj). Matches the notes. |
| 2 Diagonalizable operators | Can the whole space be written as a direct sum of eigenlines? T is then n independent scalar actions; test = dim E(l1)+...+dim E(lm)=dim V. | PASS. Lead states the count; eigenspaces never overlap so failure means too few eigenvectors. |
| 3 Powers: eigenmodes | In an eigenbasis T^k v = sum a_j l_j^k v_j; modes with |l|<1 decay, =1 persist, >1 grow. Explains Ex. 33's limit and rate. | PASS. Opens with the formula and the Markov example it explains. |
| 4 Minimal polynomial | On finite-dimensional L(V), I,T,T^2,... must become dependent, so some p(T)=0; the monic one of least degree packages repeated application and gives eigenvalues and diagonalizability tests. | PASS (weak). The lead states consequences and the A^2=4A-3I example before the dependence argument (3rd paragraph). |
| 5 Diagonalizability from m_T | diagonalizable iff m_T has distinct linear factors: one factor per eigenvalue; N needs two steps (e2 -> e1 -> 0). | PASS. diag(2,3) vs N, mechanism shown on the example. |
| 6.1-6.4 Further properties (blocks/lcm, one vector at a time, real vs complex, repeated roots, odd-dimensional real) | Notes only give: restrictions and quotients of diagonalizable operators are diagonalizable (Ex. 60), p and p' share no root (Ex. 59), deg m_T <= dim V (Prop. 67). | PASS on framing; scope flag below. |
| 7 Computing m_T | Eigenvalues first, then exponents k_i with sum <= n. | PASS. |
| 8 Gershgorin disks | No counterpart in notes, HW5-7, or the Axler text file. | Scope flag, not a framing FAIL. |

No section is a FAIL. Whole-handout gap: the notes close the week by saying that when ordinary eigenspaces do not span V, the null spaces of (T-lambda I)^k supply the missing directions (generalized eigenvectors, ch. 14). The handout shows N and Ex. 55 as non-diagonalizable but never states that the next week completes the basis with vectors killed by repeated application of T-lambda I.

## 2. Outside vocabulary / outside stories
- "lcm", "gcd" (F4, F9), "companion matrix" (computing section), "cyclic vector" (F7; only HW6 optional uses "cyclic subspace"): not in the notes; "similarity" and "block diagonal" are.
- Gershgorin section (about 100 lines, own prerequisites): 0 hits in notes, homework, Axler text file; an outside topic. Odd-dimensional real spaces (F10) and "real vs complex" (F8): not in the notes' text (the notes only say diagonalizability depends on the field, Ex. 56).
- "spectral gap", "bottleneck": in the notes. "eigenmode": in the notes. No "shear" in this handout.
- Spectral-gap figure/example is the notes' own.

## 3. Replacement openings
None required (no FAIL). Optional one-sentence addition at the end of Section 2, before Example 55: "When the eigenspaces do not fill V, the null spaces of T-lambda I, (T-lambda I)^2, ... still supply further vectors; completing an eigenbasis this way (generalized eigenvectors) is the next week's topic." 
