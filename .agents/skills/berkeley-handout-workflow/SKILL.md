---
name: berkeley-handout-workflow
description: Builds, checks, and visually audits Berkeley Fall 2026 handouts, formula sheets, finals practice compendia, and exams. Use when authoring, rebuilding, fixing layout defects, or running full-semester verification on course LaTeX packets.
---

# Berkeley Handout & Exam Build/QA Workflow

## 1. Building Packets
- **Packets with `figure-ink` figures (or mixed assets):**
  ```powershell
  python -B scripts/ink_figures.py semesters/2026-fall/<course>/handouts/<folder>/handout.tex
  ```
- **Plain LaTeX packets (e.g. `cheat-sheet-guide`, `solutions.tex`, `exam.tex`):**
  Compile twice with `.` before `templates` in `TEXINPUTS` (or run `ink_figures.py` if figures are present), then remove `.aux`/`.log`/`.out`/`.toc` scratch files when done.
- **Terminology index:** Run `python -B scripts/terms.py` (or `python -B scripts/terms.py --check`) whenever sections, targets, or definitions change.

## 2. Automated Verification Gates
- **Single packet:** `python -B scripts/check_handout.py <packet-folder>` (must report `0 findings`).
- **Finals links & keys:** `python -B scripts/check_finals.py`
- **Full semester (mandatory before push):** `python -B scripts/verify_all.py semesters/2026-fall` (`0 findings` required).
- **Note on `.githooks/pre-commit`:** The hook runs `verify_all.py --staged` and blocks unintentional figure removals (`figure-removed`). Never bypass it unless a scope trim was explicitly approved and `verify_all.py` passes cleanly afterwards.

## 3. Known LaTeX Layout Fixes (Applied Patterns)
- **Code blocks inside `enumerate` / `itemize` (`templates/handout.sty`):** `\lstnewenvironment` is not `\long` (raw `\par` inside its definition fails), whereas `\endgraf` drops LaTeX list `\parshape`. Keep pre/post code wrappers inside helper macros (`\hb@precode` / `\hb@postcode`) using `\par\smallskip\noindent\minipage{\linewidth}` so `py`, `rcode`, `sql`, `gleam`, and `plain` blocks stay aligned with list margins.
- **Inline `\cd{...}` line-break cutoffs:** Do not wrap multi-argument function calls or long queries in `\cd{...}` prose where hyphenation/splitting leaves ragged cutoffs. Move long calls (`slice_sample(...)`, `lm(...)`, SQL queries) into display `rcode`/`sql`/`py` blocks.
- **Exam & review-question `blank-space` findings:** `handout.sty` sets a default `\Needspace{20\baselineskip}` on `\section`, which causes ~240pt trailing gaps on multi-question exams. On `exam.tex` or `questions.tex`, scope `\section` down (e.g. `\renewcommand{\section}{\Needspace{8\baselineskip}\oldsection}` or `\oldsection*` inside `\examsec`) to clear pagination gaps cleanly.

## 4. Visual QA via Contact Sheets
- Render 80–90 DPI 2x2 page contact sheets into your scratch directory using `pymupdf` (`fitz`) + `PIL`, then inspect them with `read_file` to catch awkward page breaks, uncentered boxes, overlapping labels, or split code/math.
- Inspect every changed inked figure at both ~96–110 DPI full-page reading zoom and ~240 DPI tight-crop zoom.
