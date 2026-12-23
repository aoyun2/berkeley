# Packet Audit: STAT 20 Week 15 — Observational Studies & Impromptu Science (`2026-11-30-observational-studies-impromptu-science`)

- **Scope:** `handout.tex` (8 pages), `solutions.tex` (3 pages), `exercises.html`, `exercises/{README.md,PROMPTS.md,exercises.R,tests.R,data/*.csv}`, `solutions/solutions.R`, `exercises.zip`.
- **Source Alignment:** Online notes on `stat20.berkeley.edu` ("Observational Studies", "Matching", "Impromptu Science") were referenced by topic summary (`Course Web search`, not full local note PDFs). Cross-week links point to Week 13 (`2026-11-16-causation-experiments`) and Review 9--12 (`review-weeks-9-12`).
- **Datasets & Provenance:** All three CSV datasets (`clinic_observational.csv`, $n=72$; `mentorship_match.csv`, $n=32$; `study_habits_obs.csv`, $n=50$) are simulated teaching datasets created via Python for this packet. All handout problems (`P1`--`P7`) and programming tasks (`w1a`--`w4`) are original teaching problems. Under `publish_solutions: false`, `exercises.zip` omits `solutions/solutions.R`.
- **Objectives & Curriculum Mapping:**
  - *Conditional exchangeability, positivity, and ATT stratification:* Subsection 2.1 + `thm-att-id` + Clinic worked example -> `P1`, `w1a`, `w1b`, `Q1.1`--`Q1.2`.
  - *Post-treatment mediators and colliders:* Subsection 2.1 + Figure 1(a) -> `P3`, `P7`, `w3a`, `Q3.1`.
  - *1-to-1 matching, $|\mathrm{SMD}| < 0.1$, and Love plots:* Subsection 2.2 + Figure 2 -> `P2`, `P4`, `w2a`, `w2b`, `Q2.1`--`Q2.2`.
  - *Omitted binary confounder sensitivity:* Subsection 2.2 + `thm-sensitivity` -> `P5`, `w3b`, `Q3.2`.
  - *Impromptu Science 4-question rapid critique:* Subsection 2.3 + Sleep/Alumni worked critiques -> `P6`, `w4` self-review.
  - *Independent transfer:* `w4` (`study_habits_obs.csv`: student selects common-support adjustment/matching without method disclosure).
- **Acceptance Record (2026-11-30):**
  - **Mathematical & Dataset Verification:** Python verification script (`generate_and_verify.py`, `verify_handout_math.py`, `dump_summary.py`) confirmed all dataset means, stratified ATTs (`+6.1971`), SMDs (`+0.8770`, `+0.5790`, `-0.8544` -> `-0.0028`, `+0.3315` -> `0.0000`, `-0.6960` -> `-0.0573`), 1-to-1 matched ATT (`+0.3275`), OLS slopes (`+6.5762`, `+0.3259`, `+0.1974`, `+5.0045`), sensitivity tipping point (`gamma_star = 1.31`), and hand problems `P1`--`P7`.
  - **LaTeX & Visual QC:** Two-pass `pdflatex` exited `0` with `0` `Overfull \hbox` and `0` undefined references on both `handout.tex` and `solutions.tex`; PyMuPDF page-break check confirmed zero trailing-colon cutoffs; all pages and 240 DPI figure renders visually inspected.
  - **JS & Parity Checks:** `node --check` exited `0` on the extracted `<script type="module">` from `exercises.html`; byte-for-byte parity verified between `exercises.zip` and `exercises/`; `EDITORS`/`CHECKS` keys and no-boilerplate header verified on `exercises.html`.
  - **Misconception Checks in `tests.R`:** Rejects non-pooled SMD formulas (`w1b`), duplicate/out-of-stratum matches (`w2b`), omitting `office_hours` in the trap comparison (`w3a`), and naive negative unadjusted difference `-2.01` in `w4`.
  - **Untested / Blocked Locally:** Local `Rscript tests.R exercises.R` / `Rscript tests.R ../solutions/solutions.R` (`not tested` — `Rscript` not installed on this Windows host) and live browser WebR / DOM / `localStorage` execution (`not tested` — no local WebR npm/browser runner executed).

## December 4 packet verification

Removed the expected range from the independent drop-in lab prompt and its download. In study_habits_obs.csv, the treated prior scores range from 50.1 to 81.9. Restricting the data to this interval leaves 42 rows. Least squares on the reference model gives a lab coefficient of 5.00448. This independently checks the numerical result for w4. The desktop R suite was not run.

## Revision 2026-12-05 (Full revision sweep + 10 baseline findings cleared)
- Converted the three orphaned `qbox`es into direct motivating lead-in scenarios without omitting any numerical facts.
- Fixed Figure 1 (spaced DAG vs. common-support strip plot so `Treated (X=1)` clears `Y` and `No control overlap (>65)` clears the `x=65` vertical line) and Figure 2 (removed redundant vertical `x=0` rule inside the `|SMD| < 0.1` shaded band and moved `0.00`, `-0.057`, `-0.003` labels cleanly above the dots, clearing all `label-on-line` findings).
- Switched the R Reference table from `tabular` to `longtable[l]` to eliminate page 5 `blank-space`, and split P7(a)-(b) inline math expressions to clear `inline-computation`.
- Verified two-pass `pdflatex` (`overfull=0` on `handout.tex` and `solutions.tex`), `exercises.html` module JS (`node --check` RC=0), `exercises.zip` parity, and `check_handout.py` (`0 findings`).

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Reworded (W4) so the `lm(...)` call does not overflow.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; the lm model in the mediator check is displayed so it stays inside the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.
- Layout: the mentorship-matching paragraph stays with its first bullet.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Terms, the independence symbol, and the clinic numbers (2026-12-10)

- Removed the parenthetical notes tags from the subtitle and subsection titles. The null hypothesis is named as the null hypothesis; the phrase "chance model" is gone.
- \(U \perp V\) is defined at its first use: knowing one random variable does not change the distribution of the other.
- The clinic averages sit in an example. The Motivation box is the two-sentence question those averages are an instance of.
- Rebuilt with `python -B scripts/ink_figures.py` (3 inked figures, 1871 KB). `check_handout.py` on the handout: 0 findings.

## Course alignment and refinement pass (2026-12-11)

**Sources examined.** Fall 2026 notes "Causal Effects in Observational Studies" (matching) and its R tutorial (`Match`, `love.plot`, `bal.plot`), the Impromptu Science slides, the Causation extra practice, and the Spring 2026 final with key (stat20.berkeley.edu/fall-2026, CC BY 4.0).

**Merge.** Resolved every diff3 conflict in `handout.tex` (4) and `exercises.html` (5); `ex-clinic-gap` kept.

**Notation now matches the course.** Treatment $D$ (was $X$), covariates/confounders $X$ (was $Z$), potential outcomes $Y_c, Y_t$ (was $Y(0), Y(1)$, both names given in W2), $\widehat{\mathrm{ATT}}_{\text{matched}}$ (was $\hat\tau_{\text{matched}}$), predicted outcomes $\hat Y_{t,i}, \hat Y_{c,i}$, sample variance $s^2$.

**Added (course content missing before).** Why randomization is unavailable; observational study and natural experiment definitions; the course's confounder definition and wine/wealth example; the 20-student population (ATE $-8.75$, naive $+0.5$) with a new inked figure of the observed scores by waking pattern; substitute potential outcomes and the theorem "Observing every confounder solves the confounding problem" ($\mathrm{ATE} = \sum_x \mathbb P(X=x)(\dots)$) with proof; non-empirical-claim caution; the identification theorem rewritten as a sum over $x$ with a proof that no longer cites an undefined "law of iterated expectations"; matching, exact matching (with method box and the notes' 10-student example, $-6.67$ vs $-2.08$), scaled Euclidean distance (two-covariate example and new two-panel inked figure showing the nearest neighbor change after scaling), nearest-neighbor matching (method box, GPA example $5.4$, reuse/instability caution with the notes' categorical example $+4.17$), `Match()` code and function table from the tutorial with the $95\%$ CI $[0.028, 0.772]$, the `rec` balance caution; ATT matching and the 20-row count; Impromptu Science rewritten to the course's questions (explicit and implicit claims, plots and summaries) followed by the existing threat and check steps, plus Case C (notifications, from the slides). Exercises P8 (exact matching), P9 (scaled distance), P10 (Spring 2026 final Q33-35 and short answer). Nothing was removed.

**Corrected.** P2's statement (treated $7, 9$; controls $3,5,7,9 \to \{7,9\}$) did not match its solution (which used other numbers); the solution now answers the stated problem: SMD $+0.961$ before, $0$ after. The mentorship R code used `function`, `$`-indexing and `is.na`; it now uses `drop_na(pair)`, `group_by`, `summarize`, `lm`, `coef`. The `pair` column the text described did not exist in `mentorship_match.csv`; it was added (greedy 1-to-1 within `first_gen`, reproducing $+0.3275$ and SMDs $-0.003$, $-0.057$, $0$).

**exercises.html** rebuilt on the shared blank editor with webR 0.4.2 (`dplyr`, `tidyr`, `Matching`), course calls only (the old page used `calc_smd <- function`, `$`, `for`, `which.min`, `match`, `unname`). New case 3 (`Match()` on the tutorial's `grad_job`) and case 5 (reading a headline). `exercises/`, `solutions/solutions.R` (now flagged 0 by `stat20-course-r`, was 9) and `exercises.zip` regenerated for parity; `data/grad_job.csv` added.

**Verification.**
- Python: 20-student ATE $-8.75$, group means, stratified $-8.75$; exact matching $-6.67$; extra practice $17.25$, $6.83$, $5.4$; distances $2.15$, $10.0$, $2.02$, $1.27$, $1.777$; P2 $0.961$; P7 $r=-0.5$; P9 $6$, $1.41$, $1.5$, $2.02$; mentorship pairs and SMDs.
- R with Matching/cobalt: tutorial `Match` gives estimate $0.4$, AI SE $0.18974$, $p = 0.035$; clinic tables, overlap Severe $59.7$ ($n_t = 12$); mentorship regressions $0.3259$, $0.1974$; drop-in overlap regression $5.004$, Match ATE $4.23$, ATT $4.74$, full-data Match $2.28$.
- Checker harness: 8 reference answers pass; wrong grouping, `age < 65`, `sd` for `var`, missing `drop_na`, missing covariates, `Weight = 2`, naive $-2.01$, no-overlap Match $2.28$ and hard-coded $5.0$ fail; overlap Match ATT ($4.74$) is accepted as a valid alternative.
- Fresh unzip: `Rscript tests.R solutions/solutions.R` 8/8; starter 0/8.
- Playwright: R ready in 46 s; 8/8 solutions correct; syntax error shows the "R error" state; wrong answer rejected; edit after pass lowers the score; fixed lines refuse typing; reset, reload, Restart R work; no overflow at 1280/768/390 px in light and dark; no page errors or failed requests.
- `check_handout.py`: 0 findings in handout.tex, solutions.tex and PDFs except `terms-block-stale`.

**Unresolved.** Sensitivity analysis, Mahalanobis/propensity matching, colliders and the $|\mathrm{SMD}|<0.1$ rule are not in the Fall 2026 notes; they were kept (no-deletion rule) after the course material.

## Motivation boxes and solutions to the reference style (2026-12-11)

- Every Motivation box is now one to three sentences stating the need (Aaron's ruling, 2026-12-11; `standards/reference-style.md` 7.3). The numbers, cases and questions that were in the boxes now open the section body, and the `\qlink` back to each box sits where the section meets the need.
- Headings with a colon or clause renamed to topic names (where present). Bold-label list items in solutions (and the bootstrap edge-case list in review-weeks-9-12) became plain sentences; em dashes removed.
- The body prose outside the boxes was not rewritten in this pass; its "we" rate is about 1 per 1000 words, well below the Stat 20 notes' 7–30, which a later pass should raise.
- `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings. Solutions numbers spot-checked in Python (permutation null list, $2\binom{16}{6}/\binom{20}{10} = 0.0867$, SMDs $0.866$ and $0.387$).

## 2026-12-12 rewrite to the reference dossier (Stat 20 notes)

- Motivation boxes kept (already varied and need-first).
- Run-in labels "The two assumptions, stated generally." -> "Conditional exchangeability and positivity."; "When exact matches do not exist." -> "Nearest-neighbor matching."
- Voice and questions added throughout (gap explanation, non-empirical claim, nearest-neighbor scaling, sensitivity, mediator slope).
- Hints: kept only P5 (sensitivity theorem) and P7 (collider correlation); removed the others.
- Solutions: answers rewritten in "we"/"you"; two long sentences split.
- Rates handout: before we 1.5, you 0.0, q 0.3; after we 7.1, you 3.4, q 2.5, mean 20.5, 11% short (labels). Solutions: before we 3.7, you 0.0; after we 10.4, you 3.0.
- Verified: P8 matching estimate 54.67/8 = 6.83.

Commands: `python -B scripts/check_prose.py` on each changed .tex (rates below), `python -B scripts/check_handout.py <folder>`, `python -B scripts/terms.py --check` (0 findings), `python -B scripts/check_finals.py`, builds with `bash /tmp/wt/build.sh`. Unverified: rates are measured by check_prose's heuristic, which drops prose after an escaped `\$` and counts run-in labels and display lead-ins as short sentences; the short-sentence and mean-length figures that sit outside dossier 7.7 come from those labels, "Answer: X." lines in solutions, and math lead-ins. Solutions have 0 questions by design (answers, not prose).
- Later rulings applied the same day: every Motivation box rewritten again as one to three sentences of plain everyday words (no notation, code, numbers or terms the section defines); metaphors and metonyms replaced with the literal statement (e.g. "packs every probability" -> "shows every probability", "stand-in" -> "substitute", "explain away" -> "account for", "the test asks" -> "with a test we can check", "by hand" -> "with pencil and paper" / "without a computer").
- History added to the first Motivation box: John Snow's 1854 comparison of households served by the Southwark and Vauxhall and the Lambeth water companies (Snow, On the Mode of Communication of Cholera, 2nd ed. 1855). Matching box revised to use earlier terms (potential outcome, covariates).

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. Steps lists replaced by part paragraphs, a list for P3, tables for P8(c) and P9; verdict first. P10(d) answers the why question directly. All numbers re-run in python3 (numpy for P7's correlation). Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- Snow's two water companies now show what "as good as random" means, against the hospital visits; adjustment from "compare sick patients with sick patients"; matching from the twin; sensitivity as an answer to the objection about motivation. Question-and-answer sentences removed. Content, theorems, proofs, figures, data, code and exercises kept.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
