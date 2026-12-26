# Course Profile: MATH 52 (Spring 2027)

- **Course:** MATH 52, Calculus II (formerly Math 1B). The handouts are for self-study, so they must teach the whole course without lectures.
- **Main text:** Apostol, *Calculus*, vol. 1 (2nd edition), and vol. 2, sections 15.19-15.21, for numerical integration. A handout follows Apostol: his order of ideas, his definitions and theorems with their names, his proofs, and his exercises. Read every section named in the week plan, with its worked examples and exercises, before writing.
- **Supplement:** Stewart, *Calculus: Early Transcendentals* (UC Berkeley edition). It supplies the number and density of routine exercises, and the topics of the department outline that Apostol treats briefly or not at all (last column of the week plan).
- Read both books only. No text or PDF of either one goes into the repository. State definitions and exercises in our own words.
- **Department outline:** chapter 7 without 7.6, section 8.1, chapter 11, chapter 9, chapter 17. Paulin's exams also ask for the area of a surface of revolution.
- **Exam style:** Paulin's Math 1B practice midterms and finals, and the finals in the department archive. No calculator, no notes, justification required.
- **Prerequisite:** Math 51. Its facts are restated in the first section of a handout when the week uses them.

## Weeks

The outline column gives Stewart's section numbers, which the department outline and the exams use.

| Week | Monday | Apostol (vol. 1) | Outline | From Stewart and the exams |
| --- | --- | --- | --- | --- |
| 1 | 2026-12-28 | 5.7-5.11, 6.23, 6.24 (rational functions of sine and cosine) | 7.1, 7.4, 7.2 | powers of tangent and secant, drill |
| 2 | 2027-01-04 | 6.24-6.26 (trigonometric substitutions, mixed integrals), 14.10-14.13 | 7.3, 7.5, 8.1 | choosing a method, surface area |
| 3 | 2027-01-11 | 10.23, 10.24; vol. 2, 15.19-15.21 | 7.7, 7.8 | midpoint rule, error bounds with numbers |
| 4 | 2027-01-18 | 10.1-10.9, 10.11, 10.13, 10.14 | 11.1-11.3 | remainder estimate for the integral test |
| 5 | 2027-01-25 | 10.12, 10.15-10.20, 10.22 | 11.4-11.7 | choosing a test |
| 6 | 2027-02-01 | 7.1-7.8, 11.6-11.11, 11.13, 11.15, 11.16 | 11.8-11.11 | intervals of convergence, new series from known ones |
| 7 | 2027-02-08 | 8.1-8.7, 8.20-8.28 | 9.1-9.5 | Euler's method, mixing problems |
| 8 | 2027-02-15 | 9.1-9.10, 8.8-8.19, 11.14 | complex numbers, 17.1-17.4 | undetermined coefficients, drill |
| 9 | 2027-02-22 | all of the above | review and practice finals | |

## Sources (public pages; download to a folder outside the repository and never commit them)

- Paulin's practice exams, `https://math.berkeley.edu/~apaulin/<file>`: `1BMidterm1(Practice1).pdf`, `1BMidterm2(Practice1).pdf`, `1BFinal(Practice1).pdf`, each also with `Practice2` and `Practice3`, and with solutions in `...(Practice1)sol.pdf`. Also `1BMidterm2(001).pdf`, `1BMidterm2(002).pdf`, `Final(001).pdf`, `Final(002).pdf`.
- Paulin's course page: `https://math.berkeley.edu/~apaulin/Teaching.html` links it (Spring 2026: `52%20(Spring%202026).html`). Look there for a Spring 2027 page.
- Spring 2027: as of 2026-12-26, Paulin's teaching page lists no Spring 2027 Math 52 page (its newest Math 52 page is Spring 2026). Check again each week.
- Department archive of Math 1B midterms and finals: `https://math.berkeley.edu/courses/archives/exams/math-1b-exams`. Some files are scans; read them as images.
- Apostol, vol. 1: `https://archive.org/details/tom-apostol-calculus-vol.-1-one-variable-calculus-with-an-introduction-to-linear-algebra-1975`. Vol. 2: `https://archive.org/stream/calculus-volume-1/Calculus%2C%20Volume%202_djvu.txt`.
- Bergman's supplementary exercises for Math 1A, 1B and 53, sorted by Stewart's sections: `https://math.berkeley.edu/~gbergman/ug.hndts/m01-53_JStwrt_exs.pdf`.
- Homework lists with Stewart's section and exercise numbers: Tomczak, Math N1B, Summer 2025, `https://math.berkeley.edu/~ltomczak/1B_Summer25/homework/HW1.pdf` (and `HW2.pdf`, ...).

## Exercises

Each set has three parts, in this order.

1. **Practice:** many short exercises, sorted by method and by difficulty, of the kinds and in the numbers found in Stewart. Write them ourselves. Every method of the week needs at least eight.
2. **Apostol:** the exercises of the cited sections that teach something new, with section and number, in our own words. Every exercise there is either used, or covered by another exercise of the set, or listed in `audit.md` with the reason why it was left out.
3. **Exam problems:** real Berkeley exams, with the instructor and the term.

`solutions.tex` contains a full solution for parts 2 and 3. For the practice exercises the answer with the decisive step is enough.

## Canonical Notation

| Concept | Canonical LaTeX |
| --- | --- |
| Differential after an integrand | `\,dx` |
| Natural logarithm | `\ln\lvert x\rvert`, as on the exams (Apostol writes `\log`) |
| Inverse trigonometric functions | `\arcsin`, `\arctan` (not `\sin^{-1}`) |
| Constant of integration | `+C`; coefficients in a decomposition must not reuse `C` in the same formula as the constant |
