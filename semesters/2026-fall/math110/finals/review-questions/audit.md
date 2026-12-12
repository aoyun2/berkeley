# Math 110 review questions and standard proofs

The fifteen review questions R1--R15 and four standard proofs B1--B4 are the instructor's review sheet of 2 December 2026 (Aaron's copy; the PDF is not committed). `questions.tex` restates every question with the same mathematics, numbering and part letters. Wording changed only where the repo's checker asks for it: second person ("Justify your answer", "You may use") is rewritten impersonally, "Bookwork" is called "Standard proofs", and R11(a) and B2(b) name the identity or formula they refer to. The sheet's opening paragraph on scope and how to use it is left out; its two conventions (reasons required, course theorems may be quoted; inner products linear in the first entry, standard inner products by default) are the conventions box.

`solutions.tex` is new: every part is worked in numbered steps with an idea line, a caution where a common wrong move exists (R1(b), R2(c), R3, R8, R12(c), B1, B4(b)), and checks. Cited results link to the weekly handouts.

## Checks (2026-12-11)

- Every numerical answer recomputed with sympy: R3 matrix $\begin{psmallmatrix}0&1&-1\\2&0&2\end{psmallmatrix}$, $\nul T=\spn(1-x-x^2)$, $T(2-x+3x^2)=(6,10)$ with $\mathcal C$-coordinates $(-4,10)$; R4(d) $(5/3,-4/3,-1/3)$, norm $\sqrt{42}/3$; R5 Lagrange basis and $p'(0)=\frac12(\varphi_+-\varphi_-)$; R6 eigenvectors; R7 $T^{-1}=\frac12(3I-T^2)$ on a $3\times3$ example; R9 $T(E_{ij})$; R10 minimizer $(6,3,2)/11$, minimum $6/11$; R11 $T^*(y)=(y_1+y_2,(y_1-y_2)/2)$ (from the Gram matrix $\operatorname{diag}(1,2)$); R13 $Nb_j=b_{j-1}$ and the identity $\binom{x+m}3=\binom x3+m\binom x2+\binom m2x+\binom m3$; R14 $A^{-1}$ and minimal polynomial; R15 eigenvalues $1,-\frac12,\frac14$ and $p_n$ against $P^np_0$ for $n=0,\dots,4$.
- R8 block lists $(3,2,1)$ and $(2,2,2)$ checked by enumerating the partitions of 6 into three parts at most 3.
- Both files built twice with pdflatex (plain packets, no ink figures): exam 5 pages, solutions 10 pages, 0 overfull boxes, no undefined references. `check_handout.py` on both: 0 findings. Every page viewed at 60--70 dpi.

The question sheet is `questions.tex` (`questions.pdf`), not `exam.tex`: `scripts/check_finals.py` treats every `finals/*/exam.tex` in Math 110 as a six-question, 100-point mock final, and this sheet is neither. The course page links `questions.pdf`.


## 2026-12-11: solutions rewritten to the no-fixed-template rule

Idea lines merged or deleted; each problem now takes the form its content needs (sentences, display chains, tables, case lists, numbered steps only for multi-step proofs). solutions.tex: single-item step lists folded into paragraphs; R6 as a field table; R8 cases as a list; Needspace of parts and R8, R13 lowered to clear blank-space and split-list findings. Commands: `python -B scripts/check_handout.py <folder>` (0 findings on the solutions file), `python -B scripts/check_prose.py <file>` (remaining candidates are math-collapsed cadence hits and repeated theorem-name link texts), `bash /tmp/wt/build.sh <file>` (rc=0), pages inspected at 40--70 dpi.
