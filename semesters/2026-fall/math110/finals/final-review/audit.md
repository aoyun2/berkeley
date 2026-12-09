# Math 110 final review, December 4, 2026

## Coverage

The review uses Hammond's November 30 notes and the December 2 practice final and review questions. Each mock has six questions and 100 points, as on the practice final. The packet marks the starred chapters as extensions. The self-adjoint spectral theorem has the lecture-completion condition recorded in the handout.

## Checks

- Compared the review questions with the instructor's copy, including the conjugation bar in R1. The set of pairs (z, conjugate(z)) has real dimension two and fails closure under multiplication by i.
- Checked the 15 thematic review prompts and their answers, the 20 drill numbers, and the six point values on each mock. The student papers and answer keys are separate.
- Verified the new mock computations with exact matrix arithmetic. Checks included the two Jordan block lists compatible with ranks 4 and 2, singular values and least squares, a weighted projection, quotient powers, evaluation at one, and a repeated-root recurrence.

- **Definition, justification, and motivation (2026-12-08):** The invertibility list now says why finite dimension makes injective, surjective, and invertible the same condition, and why a nonzero constant term of the minimal polynomial produces an inverse. The diagonalizability list now says why an eigenbasis is a diagonal matrix and why a repeated factor of the minimal polynomial is a Jordan block of size greater than 1. `python -B scripts/verify_all.py` on this handout: 0 findings.

- **2026-12-08, section titles.** The sections are Equivalences, Proofs, Worked problems, Problems, Hints, and Review questions. The genre labels are gone.
- **2026-12-08, subject only.** The opening no longer says which problems to attempt, which drills recover which errors, or which sections are starred. The setup states finite dimension, the field, and the inner-product convention, and proposition numbers match Axler. Provenance of the practice final stays in this audit.
- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Wording pass (meta and filler removed).
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.

- Semester check (2026-12-09, after the layout pass): `python -B scripts/verify_all.py semesters/2026-fall` reported "132 packets checked, 0 findings"; `scripts/check_finals.py` passed.


## Content-only pass (2026-12-09)

- Title "Final Review"; the solutions section is "Practice final" (no "Official" or date). Mock finals 1--4: titles "Math 110 --- Mock Final N", candidate box and calculator line removed, solutions subtitle "Solutions".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Semester check after the content-only pass: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`.
