# Course Profile: MATH 53 (Spring 2027)

- **Course:** MATH 53, Multivariable Calculus. The handouts are for self-study, so they must teach the whole course without lectures.
- **Main text:** Apostol, *Calculus*, vol. 1 (2nd edition), chapters 12-14 for vectors, planes and curves, and vol. 2, chapters 8-12 for everything else. A handout follows Apostol: his order of ideas, his definitions and theorems with their names, his proofs, and his exercises. Read every section named in the week plan, with its worked examples and exercises, before writing.
- **Supplement:** Stewart, *Multivariable Calculus: Early Transcendentals* (UC Berkeley edition). It supplies the number and density of routine exercises, and the topics of the department outline that Apostol treats briefly or not at all (last column of the week plan).
- Read both books only. No text or PDF of either one goes into the repository. State definitions and exercises in our own words.
- **Department outline:** chapter 10 without 10.5 and 10.6, chapters 12-16, and one hour of examples of partial differential equations.
- **Exam style:** Auroux's homework, practice midterms and practice final (Fall 2013, Fall 2017), and the finals in the department archive.

## Weeks

The outline column gives Stewart's section numbers, which the department outline and the exams use. A1 and A2 are the two volumes of Apostol.

| Week | Monday | Apostol | Outline | From Stewart and the exams |
| --- | --- | --- | --- | --- |
| 1 | 2026-12-28 | A1 12.1-12.13, 13.9-13.14 | 12.1-12.4 | spheres and regions, forces, torque, drill |
| 2 | 2027-01-04 | A1 13.1-13.8, 13.15-13.17 | 12.5-12.6 | distances, quadric surfaces |
| 3 | 2027-01-11 | A1 14.1-14.15 | 10.1-10.2, chapter 13 | area and tangents of parametric curves |
| 4 | 2027-01-18 | A1 2.9-2.11, 14.16-14.19; A2 8.1-8.5 | 10.3-10.4, 14.1-14.2 | drawing polar curves, limits along paths |
| 5 | 2027-01-25 | A2 8.6-8.15, 8.18-8.23 | 14.3-14.5 | tangent planes, differentials, chain rule trees |
| 6 | 2027-02-01 | A2 8.12, 8.16, 8.17, 9.9-9.13, 9.16 | 14.6-14.7 | extreme values on closed regions |
| 7 | 2027-02-08 | A2 9.14, 9.15, 9.1-9.8 | 14.8, partial differential equations | constraints with inequalities |
| 8 | 2027-02-15 | A2 11.1-11.15, 11.27 | 15.1-15.3 | changing the order of integration, polar regions |
| 9 | 2027-03-01 | A2 11.16-11.18, 11.31, 12.5, 12.6 | 15.4-15.6 | setting up triple integrals |
| 10 | 2027-03-08 | A2 11.26-11.34 | 15.7-15.9 | cylindrical and spherical regions |
| 11 | 2027-03-15 | A2 10.1-10.18 | 16.1-16.3 | drawing vector fields |
| 12 | 2027-03-22 | A2 11.19-11.25, 12.12-12.15 | 16.4-16.5 | flux form of Green's theorem |
| 13 | 2027-03-29 | A2 12.1-12.10 | 16.6-16.7 | flux through graphs, spheres and cylinders |
| 14 | 2027-04-05 | A2 12.11, 12.16-12.21 | 16.8-16.9 | choosing between the theorems |
| 15 | 2027-04-12 | review | chapters 10, 12-14 | |
| 16 | 2027-04-19 | review and practice finals | chapters 15-16 | |

## Sources (public pages; download to a folder outside the repository and never commit them)

- Auroux, Fall 2017: `https://people.math.harvard.edu/~auroux/53f17/` with `hw1.pdf` to `hw13.pdf`, `hw1sol.pdf` to `hw13sol.pdf`, `prac1A.pdf`, `prac1B.pdf`, `prac2A.pdf`, `prac2B.pdf`, `prfinal.pdf` (solutions: `prac1Asol.pdf` and so on), `midterm1sol.pdf`, `midterm2asol.pdf`, `midterm2bsol.pdf`.
- Auroux, Fall 2013: the same names under `https://people.math.harvard.edu/~auroux/53f13/`.
- Department archive of Math 53 midterms and finals: `https://math.berkeley.edu/courses/archives/exams/math-53-exams`. Several finals are scans; read them as images.
- Apostol, vol. 1: `https://archive.org/details/tom-apostol-calculus-vol.-1-one-variable-calculus-with-an-introduction-to-linear-algebra-1975`. Vol. 2: `https://archive.org/stream/calculus-volume-1/Calculus%2C%20Volume%202_djvu.txt`.
- Bergman's supplementary exercises, sorted by Stewart's sections: `https://math.berkeley.edu/~gbergman/ug.hndts/m01-53_JStwrt_exs.pdf`.
- Homework lists with Stewart's section and exercise numbers: Hutchings, Spring 2015, `https://math.berkeley.edu/~hutching/teach/53-2015/schedule.html`.
- Spring 2027: classes.berkeley.edu lists Suncica Canic (LEC 001) and Ko Woon Ohm (LEC 002). As of 2026-12-26 neither has a Spring 2027 course page (Canic's math.berkeley.edu page returns 404; Ohm's page lists only earlier teaching). Check again each week.

## Exercises

Each set has three parts, in this order.

1. **Practice:** many short exercises, sorted by method and by difficulty, of the kinds and in the numbers found in Stewart. Write them ourselves. Every method of the week needs at least eight.
2. **Apostol:** the exercises of the cited sections that teach something new, with section and number, in our own words. Every exercise there is either used, or covered by another exercise of the set, or listed in `audit.md` with the reason why it was left out.
3. **Exam problems:** real Berkeley exams, with the instructor and the term.

`solutions.tex` contains a full solution for parts 2 and 3. For the practice exercises the answer with the decisive step is enough.

## Canonical Notation

| Concept | Canonical LaTeX |
| --- | --- |
| Vectors | `\vv a` (bold, as in Apostol, vol. 2; vol. 1 uses capital letters); components `\ang{a_1,a_2,a_3}` with pointed brackets, as on the exams |
| Unit vectors along the axes | `\vi`, `\vj`, `\vk` |
| Displacement between points | `\overrightarrow{PQ}` |
| Length (norm) | `\nm{\vv a}`, that is `\lVert\vv a\rVert`, as in Apostol and in Math 54 (Stewart and many exams write `\lvert\vv a\rvert`) |
| Projections | `\pro_{\vv b}\vv a` (vector), `\comp_{\vv b}\vv a` (scalar) |
