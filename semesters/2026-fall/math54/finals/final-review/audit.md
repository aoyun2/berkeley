# Math 54 final review, December 4, 2026

## Coverage

The instructor's bCourses announcement includes the course calendar except section 10.4. Approximately half the exam covers material since Midterm 2. The differential equations portion follows Nagle 4.2–4.5, 9.1, 9.4–9.6, and 10.3. Ed clarifies that defective systems and uniform convergence are outside the final. Repeated roots of a second-order scalar equation remain in scope.

## Checks

- Checked the 35 true-or-false prompts and 20 drills against their separately numbered answers. The packet links to a separate key for the instructor's nine-question practice final and additional practice questions. Use the instructor's copy for the original exam.
- Checked the four mock exams against their keys. All four include second-order scalar equations and full-period Fourier series. Week 14 now derives two real solutions from one complex eigenvector using a concrete matrix.
- Used symbolic differentiation and substitution to test the new scalar ODE solutions, including initial values when specified. Integrated the first five harmonics of six Fourier coefficient formulas independently.

## Definition, justification, and motivation (2026-12-08)

The pointwise convergence statement now says why the sum is the average of the one-sided limits, and why termwise differentiation needs a continuous periodic extension while integration does not. The SVD subspace sentence no longer ends a page on a colon. `python -B scripts/verify_all.py` on this handout: 0 findings.


## Prose and link pass (2026-12-09)

- Subtitle states the content only.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Needspace before the Symmetric Matrices section; saddle panel redrawn with exact trajectories.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.

- Semester check (2026-12-09, after the layout pass): `python -B scripts/verify_all.py semesters/2026-fall` reported "132 packets checked, 0 findings"; `scripts/check_finals.py` passed.


## Content-only pass (2026-12-09)

- Title "Final Review"; removed the exam-scope paragraph and "in-scope regimes"; self-check boxes titled "Check"; section and table headers describe content; solutions parts no longer say "Official". Mock finals 1--4: titles "Math 54 --- Mock Final N", removed the name box, grading table and notes-sheet rules.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Mock finals 1--4: Question 1 starts on the cover page now that the name box and grading table are gone; the True/False marks use a `\tfmark` macro (TeXbook right-flush idiom), so a wrapped `[ T F ]` moves as one unit to the right margin instead of splitting across lines. Mock 4 (h) defines piecewise smooth inline.

- Semester check after these fixes: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`; the margin, footer and frame-overflow scans over every handout and final PDF report nothing.
