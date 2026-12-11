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
