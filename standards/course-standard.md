# Course standard

This document defines requirements shared by all courses. Use `handout-standard.md` for written instruction and figures, and `programming-exercise-standard.md` for executable practice. Course-specific requirements supplement these documents; record conflicts and resolve them using the user's instructions and the applicable course policy.

## Course and packet scope

Maintain a course profile with the term, official source locations, syllabus version, topic sequence, prerequisites, assessment formats, programming languages and permitted libraries where relevant, and assignment/AI/publication restrictions. Distinguish verified source requirements from author choices. Do not claim alignment with a course website from appearance alone.

Store this profile at `semesters/<term>/<course>/course-profile.md`. Include `publish_solutions: false` or `publish_solutions: true` with the authorization date and scope. An absent profile means publication permission is unverified; it does not establish that previously published material was unauthorized. Existing automation must check the profile before adding solution content. A prose setting alone does not filter a deployment bundle; validate the actual publishing process as well.

For each packet, record in `audit.md`:

- The week or review interval and source sections actually examined.
- Observable learning objectives: what the student should explain, derive, implement, debug, or interpret independently.
- A mapping from each required objective to instruction, a worked example where needed, and an independent practice opportunity. Identify omissions explicitly.
- Prerequisites and new terminology. Restate only the earlier facts needed for the task.
- Provenance and assignment status of practice problems, including whether a solution may be authored or published.
- Validation evidence and unresolved findings, with severity and concrete acceptance criteria.

Do not manufacture unavailable course notes or silently substitute generic material for the week's scope. Mark unavailable evidence and limit claims accordingly.

## Instruction and practice

Teach a difficult idea with a concrete example before abstraction, an annotated visual where helpful, and an explanation of the relevant choices (Evan Chen / Brilliant model). Do not add a decision-map or problem-solving overview section to a review (Aaron, 2026-12-11). Progress practice across tiers (foundational guided $\to$ exam-standard independent method selection $\to$ challenge/transfer) with hints only for hard, problem-solving-heavy problems (Aaron, 2026-12-11). Use a timed mixed set when preparing for an assessment, with a stated time estimate and coverage rationale.

Preserve detail that supports understanding. Remove repeated narration rather than hypotheses, intermediate computations, or sanity checks—never compress full solutions into terse stubs or run mechanical formatting passes that break smooth prose. Explain a concept fully at its first useful occurrence and refer precisely to it later. Every object carries a definition, a reason the claim is true, and a reason that construction is the one being used. When the derivation from earlier axioms is the week's argument, write that argument; when it is beyond the course, write the idea that forces the conclusion. A code guide, Idea box, shortcut, or warning is optional when it would merely repeat nearby material; pair general code anatomy tables directly with common implementation pitfalls (USACO Guide model). Do not fill a template for its own sake.

Separate exercise prompts from permitted hints and solutions. A task intended to assess method selection must not disclose that method in its title, starter comments, or immediately adjacent guide. Guided tasks may provide it, but must be identified as guided.

## Review and release

Review correctness, coverage, instructional sequence, independent practice, and usability separately. State which conclusions are supported by execution or source comparison and which are editorial judgments. Do not describe an untested runtime as verified or repeated agent approval as evidence of student learning.

Record commands, runtime versions, results, visual checks, and limitations. For a missing tool or source, record the blocked check and the exact remaining action. Critical correctness defects and misleading correctness feedback prevent a packet from being marked verified.

Inspect the files actually made public, including HTML source, JavaScript, ZIP members, PDFs, and repository-hosting rules. Follow handout-standard section 5b for course restrictions. `publish_solutions` defaults to false; an explicit recorded authorization is required to change it. Removing a link or collapsing a solution does not remove it from publication. Do not silently remove existing public content during an audit; report it and handle remediation within the user's scope.

## Website layout

All course index pages share `assets/site.css` (`Palatino` serif typography, `60rem` max-width, light and dark mode rules, offset hairline link underlines) instead of duplicating inline styles:

- Give schedule tables explicit `<colgroup>` column proportions (`col-week`, `col-dates` where applicable, `col-topic`, and `col-mat-wide` / `col-mat-med` / `col-mat-short`) so long topic descriptions never crush the `Materials` column or misalign stacked tables (such as `stat20` `Handouts` and `Review`).
- Format multi-item rows with dates or metadata (such as `putnam-course` weekly notes, problem sets, solutions, and quiz schedules) as a structured vertical `.mat-list`, keeping date/time spans non-breaking (`.nw`) rather than comma-separated run-on prose.
- Format compact link rows with `.mat-links` using muted middle-dot separators (`<span class="sep">&middot;</span>`) and non-breaking `Exercises (zip)` tokens, and style textbook/lecture parentheticals with muted `.ref`.
- Stack `.schedule` rows cleanly on narrow viewports (`<= 720px`), and keep code-anatomy first columns wrappable in `assets/exercises.css` so no desktop, split-screen, or mobile page overflows horizontally.
- Verify HTML/CSS changes visually in a real browser across desktop (`1280px`), split-screen (`768px`), and mobile (`390px`) in both light and dark color schemes, confirming zero horizontal overflow (`scrollWidth <= innerWidth`) and zero 404 assets.

## Finals & Exam-Prep Blueprint (Worst-Case Exam Standard)

Every future course's exam prep is built so Aaron can ace the exam in the **worst possible case** — hardest conceptual traps, canonical constructions/isomorphisms, fastest computational tricks, and full degenerate/edge-case algorithms, without 70–100 page theory monoliths or micromanagement. Organize every course's finals suite in three compact layers:

1. **Formula Sheet (`finals/cheat-sheet-guide/handout.tex`, `\usepackage[nopink]{handout}`):**
   - Audit 1-to-1 against every weekly handout, syllabus topic, quiz, and past exam so zero in-scope results are missed.
   - Name and state canonical theorems and constructions explicitly (e.g., First/Second/Third Isomorphism Theorems, universal property of quotients, dual-basis coordinate expansions, canonical double-dual isomorphism $j_V\colon V\xrightarrow{\sim}V''$ vs basis-dependent $V\cong V'$, annihilator and orthogonal-complement lattice identities).
   - Lead with the **fastest computational method first** (e.g., cyclic vector / $2\times 2$ / trace-det / structural eigenvalue shortcuts before brute-force characteristic polynomials or row reduction) and spell out **all edge-case algorithms** explicitly (zero eigenvalues, singular/incomplete bases, weighted inner products, library/`NULL`/tie/mutation traps in code).
   - **Modular parameterized templates over hardcoded toy examples:** Present code blocks, proof strategies, and calculation workflows as reusable, parameterized skeletons (`df`, `y ~ x1 + poly(x2, d)`, `Link`/`Tree` recursion, `case`/`result.try`, `SELECT` + correlated top-$k$) paired with compact option/variant tables covering *every* exam branch—never one-off toy dataset snippets (`penguins`, `bay_housing`, `"cargo"` ships) that teach only one special case. Keep every snippet strictly inside the course's native idiom set (for Stat 20: zero `$` extraction, zero banned base-R/dplyr workarounds).
   - Define every symbol, notation, and convention **inline inside the section where it first appears**, right before the formulas that use it (top-down—never in a separate standalone `\section{Definitions}` upfront on Formula Sheets, never as a glossary dump at the start of Finals Practice packets, and never as a floating notation table or `"Throughout..."` prose wall). Keep every bullet short and scannable (split 5+ line items into crisp bullets or sub-bullets), make every `timesaver`/`shortcuts` box immediately actionable on a concrete move rather than abstract meta-notation, and keep zero undefined external theorems or empty taxonomy that does not help solve exam problems.
   - **Visually emphasize exam time-savers:** never bury high-leverage shortcuts (2-of-3 direct sum / 1-of-2 basis rules, inverse-free diagonalization or change-of-basis tricks, eigenvalue/SVD shortcuts, mental benchmarks, SQL/WWPD speed rules) in plain prose—pull them out into `\begin{timesaver}` or `\begin{shortcuts}` callouts so a student scanning under exam pressure spots them immediately.
2. **Finals Practice (`final-review/`):** Default Pink theme with rounded `pinkproblem` boxes (no auto-injected standalone `\section{Definitions}` glossary), separate unboxed `solutions.pdf` with complete intermediate values, and — for programming courses — interactive `exercises.html` pages built to [the programming-exercise standard](programming-exercise-standard.md) (*USACO Guide* thinking model, `assets/site.css` typography and palette, direct USACO Guide topic flow with zero problem-list tables or non-spoiler expandables, and browser-verified Pyodide/WebR checks).
3. **Practice & Mock Finals (`finals/*-final/`):** Timed mixed exams in Pink `\begin{prob}` boxes with `\tfitem{...}` bracket alignment, zero `"Final Answer"` strips, and official past finals when available.
4. **Mandatory worst-case coverage audit (`audit.md`):** Before marking any finals suite complete, record a week-by-week syllabus coverage table in `audit.md` verifying that every weekly theorem, trick, and edge case appears both on the Formula Sheet and in independent practice/exam problems, alongside any explicitly approved course scope trims.
