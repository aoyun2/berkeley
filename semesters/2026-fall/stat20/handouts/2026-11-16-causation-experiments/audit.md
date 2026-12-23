# Packet Audit: STAT 20 Week 13 — Causation, Experiments & DID (`2026-11-16-causation-experiments`)

- **Scope:** `handout.tex`, `exercises.html`, `exercises/{README.md,PROMPTS.md,exercises.R,tests.R,data/*.csv}`, `solutions/solutions.R`, `exercises.zip`.
- **Datasets:** All four datasets (`salaries.csv`, `notes_study.csv`, `gym_warmup.csv`, `outreach_sim.csv`) are course-created simulated teaching datasets.
- **Objectives:** Stratify confounded tables (`w1a`/`w1b`), separate conditional association from causal claims (`Q1.2`), distinguish design-based randomization from realized balance (`Q2.1`), compute Monte Carlo & add-one vs exact permutation p-values (`w2a`/`w2b`), compute 2x2 DID (`w3a`/`w3b`), and transfer independently to `outreach_sim` (`w4`).
- **Acceptance Record (2026-11-23):**
  - Runtime: Node `webr 0.6.1` (R `4.6.0`, scratch Windows worker URL shim outside repo).
  - Starter checks: 7/7 fail cleanly. Reference solutions: 7/7 pass behavioral checks (`CHECKS`).
  - Misconceptions: `obs_ate <- 0` (in `w2a`/`w2b`) and naive post-only (`-7.86`) or pre/post (`-2.85`) estimates (in `w4`) rejected.
  - Parity & JS: Exact block/data parity between `exercises.html` and `exercises.zip` verified; inline `<script type="module">` syntax checked via `node --check`.
  - Limits: Live browser DOM/CDN/localStorage interaction and native local `Rscript` with `tidyverse` `not tested`.

## Revision 2026-11-25 (sweep: teach every procedure, revisit, meta commentary, proofs of facts used)
- Method boxes (new): decide whether an event or variable is a cause (with the backup-route edge case); compute tau and tau-hat; evaluate or redesign a study; check unbiasedness by listing every assignment; decide whether a variable is a covariate; compute an SMD (binary conventions, zero-variance and equal-means edge cases); exact permutation p-value by listing (ties, cap at 1, both-tails vs doubling); Monte Carlo p-value with the add-one estimate and its 1/R resolution; probability that k special units land in the same group; stratified comparison; difference in differences.
- New subsection 2.3 "Adjusting for confounding without randomization": Simpson's reversal with simulated numbers and the weighted-average explanation, stratification (and what the `group` coefficient of `lm(y ~ group + dept)` means), difference in differences with a proved parallel-trends theorem, and a proof that the `treated:post` coefficient of `lm(y ~ treated * post)` equals the DID (cell means minimize squared error). These are what exercises w1, w3 and w4 require and were previously not taught; the sharp null now justifies the permutation test (w2).
- Proofs: new final section "Proofs of the facts used" (binomial count, linearity of expectation, indicator expectation), linked from W4; the m/n step of the unbiasedness proof is now computed; the covariate-balance claim is derived from the theorem with Y_t = Y_c = x. W5 links to the review of Weeks 9-12. Earlier STAT 20 weekly handouts do not exist, so W1-W3 are stated as definitions with an example.
- Inline computations moved to displays; provenance flourish ("Thucydides and Hume") removed; every W reference linked. Figure: hollow dots darkened from black!65, the "0" label moved off the zero line, caption shortened.
- Pages: handout 7 -> 13. `check_handout.py`: 0 findings. `solutions.pdf` has no source and was not changed; exercises unchanged.

## December 4 packet verification

Removed the numerical result from the independent outreach prompt and its download. Grouping outreach_sim.csv by treatment and period gives control means 40.65 and 34.81 and outreach means 29.80 and 26.95. The difference in changes is +2.99.

## Revision 2026-12-05 (Full revision sweep + zoomed-out figures + solutions.tex)
- Authored `solutions.tex` covering all 7 problems (`P1`--`P7`) with complete numerical steps and tables matching `solutions/solutions.R`, and compiled two-pass `pdflatex` with `0` overfull boxes.
- Converted forced/multi-topic `qbox`es in Subsections 2.2 and 2.3 into direct motivating prose while keeping the concrete counterfactual Reader/Tutor warmup-sheet puzzle in Subsection 2.1.
- Bumped PGFPlots axis/tick line widths (`0.52pt`/`0.45pt`) for 96 DPI zoomed-out legibility.
- Verified `exercises.html` module JS (`node --check` RC=0), `exercises.zip` archive parity, and `check_handout.py` (`0 findings`).
- **Figure Addition (2026-12-06):** Added 2-panel hand-inked figure in §2.2 (p. 6) illustrating (a) potential outcomes $Y_i(1)$ (observed) vs.\ missing counterfactual $?=Y_i(0)$ and (b) simple randomization (possible chance covariate imbalance) vs.\ blocked randomization (exact stratum balance across strata A and B); added `\Needspace{18\baselineskip}` before §2.2 `shortcuts` box to keep clean page breaks. Recompiled two-pass `pdflatex` (`0` Overfull boxes), inspected at 96 & 240 DPI, `check_handout.py`: `0 findings`.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exercise sections are titled Exercises (the textbook list is titled Textbook exercises).
- Motivation boxes rewritten in plain, shorter prose that states the goal without giving away the result.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Content-only pass (2026-12-09)

- Section heading names the topics.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Internal and external validity are defined in the text (the caution that held them is now a paragraph).
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved each "The idea" box that followed a theorem, proposition or lemma into that box (`thmidea`).
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.

## Title notes and the sheet question (2026-12-10)

- Removed the parenthetical notes tags from the subtitle and subsection titles.
- The warmup-sheet question is three sentences. The R analysis is three separate listings, so the first listing stays on the page with the figure instead of leaving a blank third of a page.
- Rebuilt with `python -B scripts/ink_figures.py` (4 inked figures, 1915 KB). The PDF page check reports no line-after-display and no blank-space finding.

## Course alignment and refinement pass (2026-12-11)

**Sources examined.** Fall 2026 notes "Defining Causation", "Randomized Experiments" and its R tutorial, "Causal Effects in Observational Studies" (for the confounding-problem definition), the Causation extra practice, and the Fall 2025 / Spring 2026 finals with keys (stat20.berkeley.edu/fall-2026, CC BY 4.0, fetched with curl).

**Merge.** Resolved every diff3 conflict in `handout.tex` (6) and `exercises.html` (6); the page was regenerated, so no marker remains.

**Notation now matches the course.** Treatment variable $D$ (was $X$, "explanatory"), outcome variable $Y$, covariate $X$ (was $x$), $\mathrm{ATE}$ and $\widehat{\mathrm{ATE}}$ (was $\tau$, $\hat\tau$), $\bar Y_{D=1} - \bar Y_{D=0}$ (was $\bar y_{\text{treated}} - \bar y_{\text{control}}$), individual treatment effect $\mathrm{ITE}_i$ (was $\delta_i$), sample variance $s^2_{X,D=1}$ (was $\hat\sigma^2$). DID cell means renamed $N_0,N_1,S_0,S_1$ so that $T$ is only the balance-test statistic. Potential outcomes keep $Y_{t,i}, Y_{c,i}$ (course profile and terms data).

**Added (course content missing before).** Summary claims in W1; the course's backup-Tutors example with a caution on the definition's weak spot; the course's three-worlds studying example and $Y(d)$ for a continuous treatment; individual vs population claims; ATE units and "ATE = 0 / positive ATE" caution; new subsection 2.2 "The confounding problem" (two-section example from the notes, ATE $-6$ vs naive $+9.5$, new inked figure of observed vs missing potential outcomes, self-selection bias, the course's definition, the three quantities $E(Y_t)$, $E(Y\mid D=1)$, $\bar Y_{D=1}$, wrong-sign caution); random assignment with probability $p$ and the coin-flip extension of the unbiasedness theorem (including $m=0$ or $n$); standard-of-care control; control-protocol choice; method box "How to run a randomized experiment" (course flow); covariate balance definition ($X \perp D$, $E(X\mid D=1)=E(X\mid D=0)$); SMD has no units; covariate balance test definition ("hope not to reject"); 20-covariate multiple-testing and $n=2000$ SMD caution; sorted-spreadsheet check; before/after caution (for Fall 2025 Q35). Exercises P8 (sleep app, self-selection), P9 (meditation SMD), P10 (Fall 2025 final Q35-37), P11 (Fall 2025 final Q40); hints moved to a keyed Hints section. Nothing was removed.

**SMD sign.** Prose now follows the notes (PDF = treatment, $\mathrm{SMD}(\text{GPA}) = +0.66$); the tutorial code makes the website the treatment, and the caution explains cobalt's $-0.66$ / $+0.71$.

**R.** Handout code is the tutorial's code (`library(cobalt)`, `bal.tab(..., data = format_data)`, `set.seed(1996)`, infer pipeline). Removed calls not in the Fall 2026 notes from the function table (`ungroup`, `.groups`, the `Chisq`/`t`/`z`/`F` stats, `sample()` for shuffling, `data = _`).

**exercises.html** rebuilt on the shared blank editor (`assets/exercise-blanks.js`): fixed lines locked, blanks start empty, real webR 0.4.2 with `dplyr` and `infer`, a clean R environment per task. Only Fall 2026 calls in student code (the old page computed group means with `df$col[cond]`, built the null with `sample()` in `replicate`, and used `diff()`, all removed). Every question asks one thing; titles do not name the method of the independent task (w4). The `exercises/` sources, `solutions/solutions.R` and `exercises.zip` were regenerated from the page so they stay in parity (outside the four assigned files; done to keep the browser page, the zip and the checker consistent).

**Verification.**
- Python: every number of the handout and solutions (SMDs $0.6566$, $-0.58/-0.71$; 20-assignment null with 8 extreme; four-unit and P1 enumerations; $2/\binom{800}{400}$; $4/9$; $28/323$; Biegschott $-6$ vs $+9.5$, $70.5$, $-21.5$; P5 null list; P8 $0.5$, $1.83$; P9 $0.387$).
- R 4.3 with cobalt/infer/Matching installed in the scratchpad: `bal.tab` gives $0.7071$, $-0.6566$, $0$; tutorial balance test with seed 1996 gives $p = 0.396$; exercise data values (cells $3.1725, 2.3895, 4.56, 4.3545$; DID $0.5775$; outreach $2.99$; obs diff $5.453$; SMD prior_gpa $-0.584$).
- Checker harness (`rtest.py`, scratch): all 9 reference answers pass; 13 wrong answers (wrong grouping, `sd` for `var`, reversed `order`, `type = "bootstrap"`, `direction = "less"`, no interaction, post-only and pre/post estimates, hard-coded `2.99` caught by a shifted fixture) fail with the intended message.
- `Rscript tests.R solutions/solutions.R` in a fresh unzip of `exercises.zip`: 9/9; on the starter `exercises.R`: 0/9.
- Playwright (chromium, `python3 -m http.server`): R ready in 54 s; all 9 solutions check correct (9/9); wrong answer, syntax error (distinct "R error" state) and hard-coded answer rejected; editing after a pass lowers the score; typing on a fixed line is refused; reset disables Run; reload keeps work; Restart R works; no horizontal overflow at 1280 dark, 768 light, 390 dark; no page errors or failed requests.
- `check_handout.py` on handout.tex, solutions.tex and both PDFs: 0 findings except `terms-block-stale` (left to the lead). Pages viewed at 70 dpi.

**Unresolved.** The Prerequisites "Definitions" block is generated by `scripts/terms.py`; its potential-outcomes and ATE texts in `scripts/terms_data/stat20.py` still use the old wording (not edited, per the swarm brief). `course-profile.md` lists treatment $X$ in its notation table; the course uses $D$.

## Motivation boxes and solutions to the reference style (2026-12-11)

- Every Motivation box is now one to three sentences stating the need (Aaron's ruling, 2026-12-11; `standards/reference-style.md` 7.3). The numbers, cases and questions that were in the boxes now open the section body, and the `\qlink` back to each box sits where the section meets the need.
- Headings with a colon or clause renamed to topic names (where present). Bold-label list items in solutions (and the bootstrap edge-case list in review-weeks-9-12) became plain sentences; em dashes removed.
- The body prose outside the boxes was not rewritten in this pass; its "we" rate is about 1 per 1000 words, well below the Stat 20 notes' 7–30, which a later pass should raise.
- `python -B scripts/check_handout.py` on handout.tex and solutions.tex: 0 findings. Solutions numbers spot-checked in Python (permutation null list, $2\binom{16}{6}/\binom{20}{10} = 0.0867$, SMDs $0.866$ and $0.387$).

## 2026-12-12 rewrite to the reference dossier (Stat 20 notes)

- Rewrote the 4 Motivation boxes from the real need (drug trials, A/B tests, pay gaps, a program at one campus).
- Opening of "Defining causation" now starts from the Stat 20 notes' question "What exactly does it mean to say that A causes B?"; aspirin example turned into a check-your-answer question in the notes' form; first person "I" replaced by "you".
- Run-in label "Potential outcomes, and why one of them is always missing." shortened to "Potential outcomes."
- Voice and questions: we/you and answered questions added throughout (Love plot reading, ATE sign, Simpson reversal, DID proof).
- Hints: removed the full list; kept hints only for P5 (exact permutation p-value) and P6 (counting splits).
- Rates handout: before we 2.6, you 0.0, q 0.9; after we 7.0, you 3.0, q 2.7, mean 18.8, 8% short. Solutions: before we 0.0, you 0.0; after we 7.6, you 3.3.
- Verified: Statistics-major |SMD| 0.71 > GPA 0.66 (cobalt variance), GPA gap 3.55 - 3.28 = 0.27, P5 null differences and p = 0.2, P6 = 28/323.

Commands: `python -B scripts/check_prose.py` on each changed .tex (rates below), `python -B scripts/check_handout.py <folder>`, `python -B scripts/terms.py --check` (0 findings), `python -B scripts/check_finals.py`, builds with `bash /tmp/wt/build.sh`. Unverified: rates are measured by check_prose's heuristic, which drops prose after an escaped `\$` and counts run-in labels and display lead-ins as short sentences; the short-sentence and mean-length figures that sit outside dossier 7.7 come from those labels, "Answer: X." lines in solutions, and math lead-ins. Solutions have 0 questions by design (answers, not prose).
- Later rulings applied the same day: every Motivation box rewritten again as one to three sentences of plain everyday words (no notation, code, numbers or terms the section defines); metaphors and metonyms replaced with the literal statement (e.g. "packs every probability" -> "shows every probability", "stand-in" -> "substitute", "explain away" -> "account for", "the test asks" -> "with a test we can check", "by hand" -> "with pencil and paper" / "without a computer").
- Confounding and randomized-experiment boxes revised to use terms defined earlier in the handout (potential outcomes, average treatment effect, confounding).

## Solutions rewrite (2026-12-11)

2026-12-11: solutions rewritten to the no-fixed-template rule. Idea lines and steps lists removed; verdict first per dossier R-S2, Stat 20 voice (we/you, contractions). P8(c) adds the decomposition 0.83 + 1.00 = 1.83 of the naive difference. All numbers re-run in python3. Commands: `python3 -B scripts/check_handout.py <folder>` (0 findings), `python3 -B scripts/check_prose.py solutions.tex` (remaining candidates are the linter reading inline code as repeated words or three-item lists that list three things; "robust", participle tails and "the part that" were rewritten), `bash /tmp/wt/build.sh <solutions.tex>` (0 overfull boxes), pages inspected at 70 dpi. No independent reader pass.

## 2026-12-23: Leinster pass

- The week already follows its own topic (counterfactuals, a table with one outcome missing, assignment by coin). Three openings that began with stacked questions were rewritten. No other change.
- Link targets compared before and after: none lost. Results, examples, figures and exercises all kept.

## 2026-12-23: the reader follows a search

- Explanatory paragraphs revised after the section with this name in `standards/writing-core.md`: they begin with what we want and cannot do yet, ask the question, show the attempt and bring in the definition or tool when it is needed. Compared with the text of 18 December (commit `c333c1e`).
- Results, proofs, examples, figures and exercises did not change. Link targets compared before and after: none lost. Built with `ink_figures.py`; `check_handout.py` reports 0 findings. No reader other than the author.
