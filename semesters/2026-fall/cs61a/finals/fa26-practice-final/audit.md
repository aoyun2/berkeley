# Packet audit: fa26-practice-final

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Removed the "Official Fall 2026" box and the study-guide references; title "CS 61A --- Practice Final"; Question 9 renamed "Challenge"; the post-order trace in the solutions is displayed so it no longer runs into the margin; the Gleam advance/match code is split into two listings.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.

- Exam: the fill-in labels read `Fill in (x) (N pt).` with only `Fill in (x)` in bold, so the last blank of a question is not read as a heading at the foot of page 9; `\Needspace` keeps blanks (b)--(d) together. Solutions: the post-order trace is an `align*`.

- Semester check after these fixes: `python -B scripts/verify_all.py semesters/2026-fall` reports `132 packets checked, 0 findings`; the margin, footer and frame-overflow scans over every handout and final PDF report nothing.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Merge and plain-language key (2026-12-11)

- Scope note from the coordinator (an authored hard practice final modelled on fa23/fa24/sp24/sp25) was not applied to this paper: its first version (commit 4dab116) was titled "Fall 2026 Official Practice Final ... updated by CS 61A staff", so it is the course's own practice final, and the handout standard keeps real exams. Its questions are unchanged. A separate authored paper needs a new folder and a change to the paper count in `scripts/check_finals.py`; left for the lead.
- Key: plain headings ("What the code does"), "invariant", "token", "predicate", "lazy", "immutable", "exhaustiveness", "arity", "wildcard" replaced; Q6(b) now says first that `case s, t` needs two-part patterns and why `[], []` is rejected; Q6(c) says what to notice first (`advance` drops `k` items, `zip_map` pairs equal indices).
- Run: 35 doctests; every value matches (the 6 reported differences are the doctest comments `# prints [3]` and the indented `Tree` printout, compared by value); `Student`/`DiscGroup` print the three doctest lines with the exam's `__str__`; Q6 `zip_map` and `match` compiled with Gleam 1.14.0 and gleam_stdlib, all four doctest assertions true; Q8 SQL run in SQLite on the sample rows gives `('tortilla', 3)`, and `big` keeps a discussion with 25 students and drops those with 1--3.
- Commands: `python3 -B scripts/ink_figures.py` on the changed exam and solutions sources; `python3 -B scripts/check_handout.py` on all finals sources; `python3 -B scripts/check_finals.py`. Every page of the rebuilt PDFs rendered at 80 dpi and inspected.
- Code answers: every complete Python answer in the key was executed against the exam's doctests (harness: exam reference classes, then the key's code, then `doctest` on each docstring); the A+ fragments were placed in the exam skeleton and run on the doctest inputs. The Gleam code was not changed in this pass (it was compiled and run in the 2026-12-10 final-review check).

- Result (2026-12-11): check_handout 0 findings on all finals sources. The full `check_finals.py` stops on two problems outside this folder: a missing link target `how-and-or` in the week 2026-08-31 handout, and the file list of the final-review starter ZIP. Run on this folder alone, its checks pass: 127 PDF pages are nonblank and inside the margins, every link resolves, and the question numbers match in all six exam/key pairs.

## Solutions prose (2026-12-11)

- Bold-label steps in solutions.tex replaced by ordinary sentences, and SQL stage labels by sentences naming the clause (prose-tells 16, solutions rules). The answers were not changed or re-verified in this pass. `python -B scripts/check_handout.py solutions.tex`: 0 findings.

## Brief follow-up pass (2026-12-12)

- Solutions: Q5.3 evaluator trace rewritten as sentences (no arrow verbs, no exclamation mark, no "unfold"); "Why:" labels removed from Q5.1 and Q5.4; broken sentence in Q5.5 fixed. Answers unchanged. Rates 0.0/0.0/0.5, 17.1 before; 0.0/0.0/0.5, 16.9 after.
- Checks: `python -B scripts/check_handout.py` on the folder; `python -B scripts/check_prose.py` on each .tex; `python -B scripts/terms.py`; rebuilt with `bash /tmp/wt/build.sh`. The we-rate stays below the dossier's 8 per 1000 for CS 61A (the finished final-review handout is at 4.0): most prose here is rule lists and traces stated about Python, where Composing Programs would also not use "we". Short-sentence share is inflated by the linter counting code fragments. No independent reader pass (skipped per the brief's Economy section); the author re-read headings, boxes and openings against dossier Section 7.
