# Packet Audit: CS 61A Week 13 — Tables, SQL & Aggregation (`2026-11-16-tables-sql-aggregation`)

- **Scope:** Week 13 (Lectures 34--36); `handout.tex`, `exercises.html`, `exercises/{README.md,data.sql,fixtures.json,tests.py,week13.sql}`, `solutions/week13.sql`, `exercises.zip`.
- **Objectives:** Write `SELECT`, join, self-join, `GROUP BY`/`HAVING`, tie-broken `ORDER BY`/`LIMIT`, and `NULL`-safe anti-join (`E8`) queries; export offline-compatible scripts.
- **Provenance & Publication:** Original SQL tasks. Pre-existing public links on `cs61a/index.html` preserved; `solutions.pdf` without `.tex` source remains noted as a pre-existing limitation.
- **Acceptance Record (2026-11-23):**
  - Fresh-ZIP extraction + SQLite (`python tests.py`): starter fails cleanly (`24 check(s) failed across 3 fixtures`, zero unhandled tracebacks); reference (`../solutions`) passes all 3 fixtures (`example`, `boundary-and-repeated-members`, `empty`) x 8 exercises.
  - Misconception checks: `E1 pages >= 260`, `E5 max(days)`, `E6 count(member)`, and `E8 b.title NOT IN (select title from loans)` with `NULL` row all fail (`rc=1`).
  - Browser/download parity: `assembleFullScript()` wraps bare `SELECT`s as `create table eN as ...`; verified bare-`SELECT` export passes offline `tests.py`. HTML UTF-8 clean; JS syntax checked via `node --check`.
  - Limits: Live browser session / `sql.js 1.12.0` CDN / CodeMirror / Highlight.js UI interactions `not tested`.

## Revision 2026-11-25 (sweep: teach every procedure, revisit, meta commentary, proofs of facts used)
- Method boxes (new): build a small table by hand; join two tables; write a SELECT query from a description; write a grouped query; find rows with no match (anti-join with NOT EXISTS or LEFT JOIN ... IS NULL); write a recursive WITH table.
- New subsection "Rows with no match: NULL and anti-joins" (question box, NULL comparison semantics, COUNT(*) vs COUNT(col), NOT EXISTS / LEFT JOIN traces, the NOT IN with NULL trap, revisit). This teaches exercise task e8, which the handout previously did not cover.
- Facts used: W1 (string order) and W2 (counting pairs) are now derived in place, because no Week 2 or Week 5 handout proves them; W3 links to Week 1. The five-stage evaluation rule is now shown by a traced example on `cities`; the self-join "each pair once" claim is argued; the HAVING-on-a-row trap states the actual SQLite result (`4|40`), verified with Python's sqlite3.
- Edge cases added: aggregates on empty input (one row `0||` without GROUP BY, no rows with it), UNION vs UNION ALL duplicates, UPDATE/DELETE with no or no matching WHERE, ties with LIMIT, ties for a bare-column MAX, `-7 % 2` in SQLite, the recursive bound tested on the old row.
- Every question box now has a `\revisit` (aggregation and local tables had none). Examples are one per box. Meta removed (academic-integrity note). Figures: gray unmatched-row text replaced by red haloed text; pale dotted join pairs now bold dotted dark gray; gray arrow and stage labels made black; captions shortened.
- Problem statements E1 and E5 now state the tie-breaks of the exercise contracts; new E9 is the exercise file's task e8 (the handout states the correspondence). Exercises unchanged; tests rerun: starter fails, reference passes on all three fixtures.
- Known limitation: `solutions.pdf` has no `.tex` source in this folder and was not changed, so E9's answer is only in `solutions/week13.sql`.
- Pages: handout 10 -> 14. `check_handout.py`: 0 findings.

## December 4 printed key

The replacement key includes R1–R4 and E1–E9. Its E1 and E5 queries break ties as specified. E9 uses the same tested anti-join as starter task e8. Earlier entries describe the previous PDF.

## Revision 2026-12-06 (full pedagogical & visual polish)
- **Pedagogy & linter fixes:** Removed forced `qbox` + `\revisit` wrappers in Subsections 2.1 and 2.5 (keeping motivating `qbox`es for joins, grouping, and `NULL`/anti-joins), noted Fall 2026 Final scope (single-block SQL + subqueries without `WITH` CTEs) while retaining all `WITH` CTE content, replaced "survive" metaphor with "remain", and fixed `solutions.tex:88 vague-reference` (`Read the query result` -> `Trace three SQL queries`) while preserving `E1`, `E5`, and `E9` SQL queries verbatim.
- **Visual fixes:** Switched table-header stipples from `inkblue` to neutral `inkslate` and bumped table cell/arrow fonts to `\footnotesize` in the join and `GROUP BY` diagrams; laid out the 7-stage SQL pipeline in two balanced rows at `\footnotesize`; adjusted `\Needspace` before the grouped-query breakdown to eliminate blank space.
- **Verification:** `pdflatex` x2 (`rc=0`, `0` overfull boxes), `python -B scripts/check_handout.py` (`0` findings), `check_sql_key()` and `check_weekly_keys()` passed, `python tests.py` (starter fails 24/24, `../solutions` passes 24/24 across all 3 fixtures), `node --check` on `exercises.html` (`rc=0`), and `exercises.zip` parity verified.

## 2026-12-08 visual-pass repair
- Removed the scratch-pad `(true)` tag from the SQLite string-order fact. The three comparisons (`'Berkeley' < 'Chicago'`, `'Zebra' < 'apple'`, `'ab' < 'abc'`) are unchanged and still evaluate to `1`.
- `python -B scripts/ink_figures.py handout.tex` (5 inked figures). `python -B scripts/verify_all.py handout.tex`: `0 findings`. No `.aux`, `.log`, `.out`, or `.toc` in the packet folder.

- **Definition, justification, and motivation (2026-12-08):** The five-stage `SELECT` rule now says why the written clause order is not the order of the work: each stage reads the table produced by the previous one, which is why `WHERE` and `ORDER BY` can use a column `SELECT` never prints. `python -B scripts/verify_all.py` on this handout: 0 findings.

- **Caution placement (2026-12-08):** Collected Traps lists are now a `caution` environment immediately after the step that is easy to mix up. Each caution states that fact in one or two sentences, with a concrete case, and does not open with a prohibition. Cold-read for this revision: rubric items 3 and 4 PASS (no thesis header, no method-leap question, no prohibition opener). Item 6 PASS (`python -B scripts/verify_all.py semesters/2026-fall`: 0 findings). Items 1, 2, and 5: the section arc and figures are unchanged; pages were rebuilt with `python -B scripts/ink_figures.py`, and the PDF gate reported no layout finding.

- **2026-12-08, no course apparatus.** The section is `Exercises`. E1–E7 and E9 are hyperlinks to `exercises.html#e1`–`#e7` and `#e9`. E8 is a predict-by-hand question and has no editor. Lecture numbers, the folder tour, and the question boxes that asked "what kind of command" are gone. SQL, `JOIN`, `GROUP BY`, `NULL`, and `WITH` are named in the sentence that introduces them.
- **2026-12-08, join caption.** The caption states the nine pairs and which cities the join keeps. It does not inventory arrows or dotted lines. Full statements in the early sections are displayed code blocks.
- **2026-12-08, SQL and SQLite.** The opening places the Python loop next to `SELECT title FROM books WHERE pages > 260`. The loop names the next record; the statement names the result; SQLite stores the table and runs the statement. The packet does not address the reader.


## Prose and link pass (2026-12-09)

- Cross-packet links now name the result or topic they point to (no "Week N" link text).
- Exam provenance removed from problem and example titles.
- Removed "rather than", "note/notice that", "simply", "clearly".
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice for packets without inked figures); `python -B scripts/check_handout.py` reported 0 findings on the rebuilt sources. Semester-wide `verify_all.py` result is recorded in the final-review audits.


## Layout pass for the wider template margins (2026-12-09)

- Exercise labels use `\arabic{enumi}` (the `\arabic*` form failed to compile); GROUP BY arrow label set along the arrow, off the table box.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the PDF layout checks report 0 findings for this packet.


## Content-only pass (2026-12-09)

- Section heading names the topics; "Exam questions" is now "Further problems"; the CREATE TABLE sentence reworded so the inline code stays inside the margin.
- Rebuilt with `python -B scripts/ink_figures.py` (or `pdflatex` twice); `python -B scripts/check_handout.py` and the cutoff scan (text, drawings and images inside the margins and above the footer) report 0 findings for this packet.


## Definitions and cautions pass (2026-12-09)

- Every term this packet uses from an earlier week (or from course notes with no handout) is restated with its definition, linked to the defining packet: the Prerequisites item `Terms from earlier weeks' (`Definitions' in STAT 20 and CS 61A), or `Definitions' in a final review. The list is generated by `python -B scripts/terms.py` from `scripts/terms_data/<course>.py`; `verify_all.py` now reports `terms-block-stale` if it drifts.
- Rebuilt; `python -B scripts/verify_all.py semesters/2026-fall` and the margin, footer and frame-overflow scans are rerun before the write-back.
- Layout: Section 2 and its first subsection now start on the same page as their text; the `WHERE`-alias item stays with its SQL block.

## evan.sty page, unbroken inline math, idea in the result box (2026-12-09)

- Rebuilt on the rewritten `templates/handout.sty`: evan.sty's indented paragraphs, theorem boxes, header and link colors; the 6.75in text block the figures are drawn for; every handout box in an mdframed style evan.sty defines; no line break inside inline math.
- Removed the box definitions from the preamble; the packet uses the shared environments in `handout.sty`.
- Moved formulas that no longer fit on one line, or that left a badly stretched line, into displays; a draft pdflatex pass reports no overfull line wider than 2pt.
- Built with `python -B scripts/ink_figures.py`; `python -B scripts/verify_all.py semesters/2026-fall`: 132 packets, 0 findings; cutoff and box-overflow scans clean.


## Heading citations (2026-12-10)

Textbook section tags were removed from titles and section headings. A named result still carries its lookup number. Exercise pages for the weeks that had a piece-by-piece catalog now open on the exercises.
