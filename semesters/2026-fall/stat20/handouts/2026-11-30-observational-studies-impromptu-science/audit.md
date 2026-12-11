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
