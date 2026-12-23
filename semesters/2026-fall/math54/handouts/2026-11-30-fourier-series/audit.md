# Packet Audit: MATH 54 Week 15 — Fourier Series; Cosine and Sine Series (`2026-11-30-fourier-series`)

- **Scope & Sources Verified:**
  - `handout.tex`, `solutions.tex`, `handout.pdf` (9 pp.), `solutions.pdf` (4 pp.).
  - Primary textbook verified against `math 54.pdf` (Lay–Nagle–Saff–Snider, 2nd Custom Edition for UC Berkeley), **Nagle Sections 10.3–10.4** (PDF pp. 787–808, book pp. 571–592).
  - Separate lecture notes and homework syllabus sheets for Week 15 were not present in the repository; complete worked `\begin{steps}` solutions for `P1`–`P8` are in `solutions.tex`. (Note: half-range series in Section 2.2 / Nagle 10.4 are marked optional outside the bCourses final-exam scope.)
- **Learning Objectives & Coverage Mapping:**
  1. Prove and use orthogonality of $\{1,\cos\frac{n\pi x}{T},\sin\frac{n\pi x}{T}\}$ on $[-T,T]$ to derive Euler--Fourier formulas (`prop-trig-orthogonality`, `def-fourier-series`; `P1`).
  2. Compute Fourier series using even/odd symmetry shortcuts and integration by parts (Worked Ex. 1 = Nagle 10.3 Ex. 4; Worked Ex. 2 = Nagle 10.3 Exs. 3 & 5; Figure 1; `P2`, `P3`, `P4`).
  3. Apply Pointwise Convergence (`thm-nagle-10-2`) and Uniform Convergence (`thm-nagle-10-3`) to evaluate jump midpoints, endpoint limits, and infinite series sums (`P2`, `P3`, `P4`).
  4. Apply Termwise Differentiation and Integration (`thm-nagle-10-4`, `thm-nagle-10-5`), including the discontinuous-extension counterexample $f(x)=x$ (`P5`).
  5. Construct half-range Fourier cosine and sine series on $[0,T]$ via even/odd $2T$-periodic extensions, contrast boundary behavior at $0$ and $T$, and apply to the heat equation (`def-half-range`, Worked Ex. 3 = Nagle 10.4 Eqns. (2)--(3), Worked Ex. 4 = Nagle 10.4 Exs. 1–2, Figure 2; `P6`, `P7`, `P8`).
- **Pedagogical, Layout & Figure Revision (2026-12-05):**
  - Replaced both formulaic `qbox` wrappers (Sections 2.1 and 2.2) with direct motivating prose; removed mechanical mid-sentence display splits across `handout.tex` and `solutions.tex`; added `\Needspace{22\baselineskip}` before `\section{This week}` (clearing `handout.pdf:1 heading-at-bottom`) and positioned Figure 2 cleanly before Worked Ex. 3 (clearing `handout.pdf:6` & `solutions.pdf:3 blank-space`).
  - Inspected both `tikzpicture` figures at 96 DPI and 240 DPI: bumped axis, tick, and hairline strokes (`0.35pt`–`0.42pt`) to `0.50pt`–`0.52pt` and upgraded `<8pt` diagram labels to `\footnotesize` (keeping neutral `inkslate` shading and horizontal `ylabel`).
- **Verification Record (2026-12-05):**
  - SymPy verification of `P2`–`P4`, `P6`–`P8` integrals and Fourier coefficients passed (`0` discrepancies).
  - Two-pass `pdflatex` compile: `0` Overfull boxes in `handout.tex` and `solutions.tex`.
  - Visual inspection at 96 DPI and 240 DPI completed; `python -B scripts/check_handout.py`: `0 findings`.
- **Figure Addition (2026-12-06):**
  - Added 2-panel hand-inked **Half-range extensions & partial sums on $[-T,T]=[-\pi,\pi]$** figure in §2.2 (p. 7) for $f(x)=x$ on $(0,\pi)$, contrasting (a) even extension $f_e(x)=|x|$ with uniformly converging cosine partial sum $C_3(x)$ and (b) odd extension $f_o(x)=x$ with jump discontinuities at $\pm\pi$ and sine partial sum $S_3(x)$. Recompiled two-pass `pdflatex` (`0` Overfull boxes, 10 pp.), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

- **Definition, justification, and motivation (2026-12-08):** The pointwise, uniform, and termwise theorems now say, immediately after the statement, what forces the conclusion. Partial sums are averages that concentrate at the point; a jump gives the two sides equal weight, including the glue point of the periodic extension. Uniform convergence is the $O(1/n^2)$ decay from integration by parts once the boundary terms cancel, so the tail is bounded by a comparison sum that does not depend on $x$. Termwise differentiation is the Fourier series of $f'$ when that cancellation holds, and the square wave shows the differentiated terms failing to tend to $0$. The opening says what the series is for. Repeated differentiation isolates \(k!\,c_k\). The square wave is the function the series has to follow on $(-\pi,\pi)$. It jumps at \(0\), and a Taylor series only makes sense for a continuous function. The series has to have period \(2\pi\) because \(f\) does; a shift by \(2T\) adds \(2n\pi\) to the angle of \(\cos(n\pi x/T)\) and \(\sin(n\pi x/T)\). The coefficient is the orthogonal-projection formula (W1). The packet uses \(T\) and does not mention Nagle's \(L\). `python -B scripts/verify_all.py` on this handout: 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.

- **Opening and heat-equation rewrite (2026-12-09):** Section 2.1 now opens with what the series is for (sums of simple functions that equal \(f\) on a whole interval, used for the heat equation), then the Taylor attempt in connected sentences: \(k\) derivatives leave \(k!\,c_k\) at \(t=0\), so \(c_k=f^{(k)}(x_0)/k!\) and every coefficient comes from the single point \(x_0\). The square wave is the obstacle in one sentence (Taylor series only make sense for continuous functions; a power series is continuous where it converges). The building blocks \(1,\cos(n\pi x/T),\sin(n\pi x/T)\) are chosen because they have period \(2T\) and follow \(f\) on the whole interval; the inner product of (W1) is the isolating operation, orthogonality is proved next, and the coefficients are the projection weights; \(S_N\) is the best mean-square approximation by the Best Approximation Theorem. (W1)–(W3) have `\target` on the prerequisite items and every use is `\ilink`; cross-week links name the result. The square-wave and Taylor-table captions state the fact (no colour tour). The heat-flow subsection now derives \(u_t=\beta u_{xx}\) from Fourier's law and conservation of heat on \([x,x+h]\); the separation-of-variables time factor is \(G(t)\) so it no longer collides with the half-period \(T\). Half-range subsection opens with why it is needed (rod data on \([0,T]\)). Exercise section titled Exercises; exercise cross-references are links. Commands: `python -B scripts/ink_figures.py .../handout.tex` (8 inked figures synced), `python -B scripts/check_handout.py .../handout.tex`: 0 findings; pages 2–4 inspected at 100 DPI. `verify_all.py` across the semester not rerun for this entry.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Section heading names the topics; three coefficient displays in the solutions split over two lines so they stay inside the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Solutions: problems are no longer wrapped in unbreakable minipages (each starts with `\Needspace{10\baselineskip}`), so the longer two-line displays no longer leave a half-empty page 2; the P5 integration is an `align*` over two lines.

- Semester check after these fixes: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`; the margin, footer and frame-overflow scans over every handout and final PDF report nothing.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Refinement pass (2026-12-11)

- First subsection opens with a Motivation box on the function $\cos x$ / $2$ with a jump at $0$; the forward link to the heat section was removed. New example "The function with a jump from the opening question" (target ex-opening-jump) computes its series ($a_0/2=1$, $a_1=\frac12$, $b_n=\frac4{\pi n}$ odd, $-\frac{2n}{\pi(n^2-1)}$ even); its convergence values ($\frac32$ at $0$, $\frac12$ at $\pm\pi$) are stated after the convergence theorem, not before.
- Half-range subsection opens with a Motivation box (a rod temperature known only on $[0,\pi]$), resolved after the half-range definition.
- Corrected a false claim: the termwise derivative of the square-wave series does not diverge everywhere (all terms vanish at $x=\pi/2$); it diverges at $x=0$, where the true derivative's series is $0$.
- Table rows cite the theorems by name and link, not "Thm.~2--5". Fixed the garbled separation-of-variables sentence.
- New Shortcuts box: any interval of length $2T$, finite trigonometric sums read off directly, symmetry, $a_0/2$ as average, values at jumps, $\sin\frac{n\pi}2$/$\cos\frac{n\pi}2$ cycles.
- Solutions: P4 series written through $n=7$; P5 cites termwise differentiation by name, proves divergence of $\sum(-1)^{n+1}\cos nx$ at every $x$, links P3.
- Verified with sympy: every Euler--Fourier coefficient in the handout and solutions (opening function, square wave, ramp, $|x|$, P2, P3, P4, tent, P6, P7, P8), $\sum 1/(2k+1)^2=\pi^2/8$.

- Build and checks (2026-12-11): built with `scripts/ink_figures.py` (handout; drills-solutions and cheat sheet as plain 2-pass) and `pdflatex` twice for solutions; `python3 -B scripts/check_handout.py` on every .tex in this folder: 0 findings (excluding terms-block-stale, regenerated by the lead). Changed pages viewed at 70--75 dpi; no overflow, collisions or split boxes found.

## 2026-12-11: solutions rewritten to the no-fixed-template rule

- `solutions.tex`: each problem written in the form it needs (paragraph, display chain, case list or numbered steps); `\idea` lines and the closing check on every problem removed; every intermediate matrix and value kept. No answer changed.
- Verified every stated number with sympy against the handout problem statements.
- `python -B scripts/check_handout.py` on this folder: 0 findings. `bash build.sh` rc=0; pages inspected at 70 dpi.
- `python -B scripts/verify_all.py semesters/2026-fall`: 136 packets, 0 findings.

## 2026-12-23: Leinster pass

- Openings, connecting prose and proofs revised after `standards/writing-core.md`.
- Link targets compared before and after: none lost. 1 quick exercises with answers at the end of `solutions.tex`. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
