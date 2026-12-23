# Packet Audit: MATH 54 Week 14 — Systems with Complex Eigenvalues (`2026-11-23-complex-eigenvalue-systems`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (7 pp.), `solutions.pdf` (3 pp.).
  - Primary textbook verified against `math 54.pdf` (Lay–Nagle–Saff–Snider, 2nd Custom Edition for UC Berkeley), **Nagle Section 9.6** (PDF pp. 750–754, book pp. 534–538).
  - Separate lecture notes and homework syllabus sheets for Week 14 were not present in the repository; complete worked `\begin{steps}` solutions with verification checks for `P1`–`P8` are in `solutions.tex`.
- **Learning Objectives & Coverage Mapping:**
  1. Extract two linearly independent real solutions from a complex conjugate eigenpair $r=\alpha\pm i\beta$, $\vv z=\vv a\pm i\vv b$ via Euler's formula, and prove linear independence on $(-\infty,\infty)$ (`thm-nagle-9-6-complex`; `P1`, `P2`).
  2. Solve $2\times 2$ and $3\times 3$ constant-coefficient IVPs and build real fundamental matrices (Worked Ex. 1 = Nagle 9.6 Ex. 1; Worked Ex. 2 = Nagle 9.6 Prob. 14; `P2`, `P3`, `P4`).
  3. Set up coupled mass--spring systems in normal form and compute angular and normal frequencies (Nagle 9.6 Ex. 2; `P6`).
  4. Classify $2\times 2$ phase portraits (center, spiral sink, spiral source) via $\alpha=\frac{1}{2}\tr A$ and determine rotation direction via $A\vv e_1=(a_{11},a_{21})^{\mathsf T}$ (Figure 2, Worked Ex. 4; `P1`, `P5`).
  5. Apply complex eigenpairs to Cauchy--Euler systems and asymptotic stability criteria (`P7` = Nagle 9.6 #18; `P8` = Nagle 9.6 #23b, #24).
- **Pedagogical, Prose & Figure Revision (2026-12-05):**
  - Replaced un-revisited `qbox` in Section 2.1 with direct motivating prose presenting $A_1, A_2, A_3$; removed inline-matrix and mid-sentence display splits in `solutions.tex`, added derivative checks in `P1` and `P3`, and balanced `P4`–`P6` layout to eliminate `solutions.pdf:2 blank-space`.
  - Fixed Figure 1 lower-envelope `domain=0.78:2.20` (clearing `handout.pdf:3 label-on-line` `'d'×2`), adjusted Figure 2 circle radii `{0.62, 0.92, 1.62}`, spiral domain `±3.4`, `position 0.125/0.625` mid-curve arrowheads, and `$0$` / `$A\vv e_1$` anchor placement (clearing `handout.pdf:5 label-on-line` `'A'×2`, `'0'×3`, and `short-arrow-shaft`), and upgraded all sub-`0.5pt` strokes and `<8pt` labels.
- **Verification Record (2026-12-05):**
  - SymPy symbolic verification of Worked Exs. 1–2 and `P1`–`P4`, `P6`, `P7` passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - Visual inspection at 96 DPI and 240 DPI completed; `python -B scripts/check_handout.py`: `0 findings`.
- **Figure Addition (2026-12-06):**
  - Added 3-panel hand-inked **General elliptical complex-eigenvalue phase portrait gallery** in §2.1 (p. 6) showing clockwise elliptical trajectories for $\lambda=\alpha\pm i\beta$ ($\beta>0$): (a) spiral sink ($\alpha<0$), (b) closed ellipses spanned by $\vv a, \vv b$ ($\alpha=0$), and (c) spiral source ($\alpha>0$), complementing the circular $A_1,A_2,A_3$ figure. Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.

- **Clarity rewrite of the opening (2026-12-09):** The question box and the "test this on our rotation matrix" paragraph are replaced by: a motivation paragraph (real matrices can have complex eigenvalues; the eigenvalue method gives complex solutions; we need real ones); a proposition with a three-step proof that the real and imaginary parts of a complex solution of \(\vv x'=A\vv x\) are solutions when \(A\) is real; the rotation-matrix check with Euler's formula expanded entry by entry; the general multiplication \(e^{\alpha t}(\cos\beta t+i\sin\beta t)(\vv a+i\vv b)\) written out; the theorem stated once with its four-step proof (solution, real parts, reduction to independence of \(\vv a,\vv b\), independence of \(\vv a,\vv b\)); and why one eigenvalue of each conjugate pair suffices. The caution that sat between the theorem and its proof now follows the argument. Mixed real/complex independence is stated and proved without a rhetorical question. The phase-portrait section opens with a prose motivation, proves the ellipse claim (rotation matrix acting on \((c_1,c_2)\) in the \(\vv a,\vv b\) coordinates), and the rotation-direction test is prose with the reason each test works. (W1)–(W5) carry `\target`; uses are `\ilink`; cross-week links name the result. Captions state facts. Section titled Exercises. Commands: `python -B scripts/ink_figures.py .../handout.tex` (3 inked figures synced), `python -B scripts/check_handout.py .../handout.tex`: 0 findings; pages 2–3 inspected at 100 DPI.


## Content-only pass (2026-12-09)

- Section heading names the topic.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Refinement pass (2026-12-11)

- Both subsections now open with a Motivation box (real solutions for the rotation matrix; reading spiral/center and turning direction from $A$), each resolved with a qlink.
- Example titles no longer say "Worked Example N"; they carry targets (ex-complex-2x2, ex-complex-3x3, ex-normal-frequencies, ex-classify-spiral), and the classification example and P8(b) link to the spiral example.
- Removed "(Figure~9.5 in Nagle)"; the spring layout is described in words.
- Replaced the unproved "energy is conserved, so the eigenvalues are purely imaginary" with a proof: $A\vv y=r\vv y$ forces $B\vv v=r^2\vv v$, and $B$ has $\tr B<0$, $\det B>0$, positive discriminant, so $r^2<0$. "Biquadratic" replaced.
- Solutions: link text "Theorem~(Complex Eigenvalues)" replaced by the result name; P8(b) merged back into P8's box.
- Verified with sympy: both worked IVPs, P1--P7 solutions (substitution into $\vv x'=A\vv x$ or $t\vv x'=A\vv x$), both characteristic polynomials $r^4+8r^2+11$, $r^4+9r^2+16$ and the frequencies $0.211, 0.397, 0.249, 0.408$ Hz.

- Build and checks (2026-12-11): built with `scripts/ink_figures.py` (handout; drills-solutions and cheat sheet as plain 2-pass) and `pdflatex` twice for solutions; `python3 -B scripts/check_handout.py` on every .tex in this folder: 0 findings (excluding terms-block-stale, regenerated by the lead). Changed pages viewed at 70--75 dpi; no overflow, collisions or split boxes found.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

- `solutions.tex`: each problem written in the form it needs (paragraph, display chain, case list or numbered steps); `\idea` lines and the closing check on every problem removed; every intermediate matrix and value kept. No answer changed.
- Verified every stated number with sympy against the handout problem statements.
- `python -B scripts/check_handout.py` on this folder: 0 findings. `bash build.sh` rc=0; pages inspected at 70 dpi.
- `python -B scripts/verify_all.py semesters/2026-fall`: 136 packets, 0 findings.

## 2026-12-18 revision

Derive real solution pairs and justify stability and rotation tests.

Rebuilt both PDFs with `python -B scripts/ink_figures.py` and inspected the rendered pages. Both `python -B scripts/check_handout.py` and `python -B scripts/verify_all.py` reported 0 findings for this folder.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 2 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
