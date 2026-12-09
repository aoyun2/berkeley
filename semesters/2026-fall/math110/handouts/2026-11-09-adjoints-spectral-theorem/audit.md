
## Proof layout, December 4

The eigenvalue proof now compares the dimensions of the two kernels. A displayed rank-nullity calculation gives the finite-dimensional step. A separate display shows where the conjugate enters. The neighboring proofs state the adjoint identities in words and equations. The original line-wrapped equivalence chain has been removed.

## Section 0 prose, `qbox`, and solutions pass, December 6

- Reduced `qbox`/`\revisit` wrappers from 5 to 2 genuinely illuminating puzzles (non-orthonormal adjoint $D^*$ in §2.1 and complex normal diagonalization in §2.5), replacing the three forced wrappers in §2.2–§2.4 with direct concrete-before-abstract motivating prose preserving 100% of verified theorems, proofs, examples, and problem targets (`\target{prob-...}`).
- Upgraded `solutions.tex`: converted `O6` to a full-sentence `\begin{steps}` derivation with counterexample sanity check, and added complete `\begin{steps}` solutions (verified in Python/SymPy) for `Check 1`–`Check 3` (`prob-check-1`–`prob-check-3`).
- Verified two-pass `pdflatex` (`0` overfull boxes, `0` undefined refs) and `python -B scripts/check_handout.py` (`0 findings`).

## 2026-12-08 visual-pass repair

- Replaced "the inner-product identity" with the equation $\langle Tv,w\rangle=\langle v,T^*w\rangle$, named as the equation defining the adjoint $T^*$.
- No figure added. `python -B scripts/ink_figures.py handout.tex`, then `python -B scripts/verify_all.py handout.tex`: `verify_all: 1 packets checked, 0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Homework labels (HWn) removed from visible text; problem targets unchanged.
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Repeated-eigenvalue example writes $A=I+J$ in words instead of a displayed matrix so it fits after the how-to box.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.
