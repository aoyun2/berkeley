# Packet audit: fa24-final

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- MissDict solution code split into two listings so the first part fits on its page; `return s  # (j)` comment completed so the line reads as code, and `Answers and trace of produce(12)` kept with its list (Needspace). Truthy defined in one sentence.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Scheme questions (2026-12-10)

Compared with the posted Fall 2024 final. All 9 questions are present. Question 7 is A Pair of Schemes, converted to Gleam, with parts (a), (b), and (c). Question 9(a) is the Scheme A+ question, converted to Gleam.

## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.

## Fall 2026 names (2026-12-10)

- `products` tests a leaf with `is_leaf(t)`. The Gleam multiple-choice line uses `list.zip` where it previously named `list.all`. The solutions use `is_leaf(branch)`.
- Rebuilt both PDFs with `python -B scripts/ink_figures.py`. `python -B scripts/check_handout.py` on the exam and the solutions: 0 findings.

## Merge and plain-language key (2026-12-11)

- Merge: title "CS 61A Final, Fall 2024"; instructions keep the exam's sentence and mention `is_leaf` (from the local side); the "practice exam adapts ... converted to Gleam" sentence removed.
- Key: plain headings and table headers; Q1 traces state what `this` holds after each step and how the nested generators of `paste` hand values up; Q2 says why `list(log).append` changes nothing; Q3 defines prefix sum and says why going over 10 cannot be recovered; Q4 explains the parent chain of `Counter` and the f-string blank; Q5 explains each slice, why `promotions` tries every copy of `t[0]`, and why `promote_link` moves values instead of relinking nodes; Q6 says why `n % t.label` must be tested before `//`; Q7 defines the patterns, `|>`, constructors as functions, and `use`, with a counterexample for recursing on `rest`.
- Run: 26 of 30 doctests passed directly; the other 4 are two `tens` lines whose expected value is written as a comment (`# True`, `# False`; the code returns True and False) and the two A+ `make_tens` lines: `make_tens` with blank `repromote(s[:j] + s[j+1:], k - min(1, j))` returns both doctest lists.
- Commands: `python3 -B scripts/ink_figures.py` on the changed exam and solutions sources; `python3 -B scripts/check_handout.py` on all finals sources; `python3 -B scripts/check_finals.py`. Every page of the rebuilt PDFs rendered at 80 dpi and inspected.
- Code answers: every complete Python answer in the key was executed against the exam's doctests (harness: exam reference classes, then the key's code, then `doctest` on each docstring); the A+ fragments were placed in the exam skeleton and run on the doctest inputs. The Gleam code was not changed in this pass (it was compiled and run in the 2026-12-10 final-review check).

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.

## Parity and correctness audit (2026-12-16)

- Exam and key match 1-to-1; all 28 doctests pass; Q1 WWPD, Q2 diagram values, Q5(c)v trace and the Q8 SQL (sqlite3) reproduce the key.
- Fixed in our explanations: Q1 caution said `-4` is yielded because it is a true value (it is the `0` after it that is yielded for that reason); Q8 caution said every `COUNT(*)` is 2 without `region = place` (each count is at least 2; `enforcer` is 4); Q9(b) used the non-word "perchange" (now "reordering", the exam's word).
- Rebuilt with `python -B scripts/ink_figures.py`; `check_handout.py` 0 findings; `check_finals.py` passes.
