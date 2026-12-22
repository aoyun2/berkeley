---
name: packet-3gate
description: Run the 3-Gate Asymmetric Loop (Spine Lock -> Blunt Student -> Visual Razor) when authoring or rewriting study handouts, review packets, or solutions.
---

# 3-Gate Asymmetric Packet Loop

Use this workflow whenever writing or rewriting **any** study surface: weekly handouts, technique sheets, formula sheets, finals practice packets (`handout.tex` and `solutions.tex`), practice exams, coding exercise pages (`exercises.html`), or solutions. Never treat two agents politely agreeing as verification, and never turn stylistic guidance into find-and-replace word swaps.

## Gate 1: Spine Lock (before writing LaTeX)

1. Read `standards/writing-core.md` and `standards/voice-anchors.md` to prime the thinking frame.
2. As **Teacher**, write only a ~15-line spine (no finished prose yet):
   - **The situation:** What does the reader have, and what would they like? (The course's own reason for the topic.)
   - **What they try:** The natural guess, on the smallest example. Where does it go wrong, or nearly work?
   - **The idea:** What to do instead, in one sentence of plain words, and why it works.
   - **Questions in order:** The questions the reader has after each step. These become the order of the section.
   - **Quick exercises and warnings:** One small thing to do after each new idea; one wrong belief with its counterexample.
   - **Edge cases & exam traps:** What breaks the naive method, and how do we detect/handle it fast?
   - **Problem-set, solution & exercise design (Gate 1):** Do problems state all needed hypotheses ($\dim V<\infty$, field, base cases) without self-spoiling or handing away the answer inside the prompt (no giving away concrete examples or formulas to plug into), match schema/fixtures strictly in coding prompts, and avoid solution-spoiling hints? Are all solutions written as walkthroughs with full details rather than unlabeled answer-spoiler dumps above `(a)`? Do exam figures show only the given setup rather than plotting the answer?
   - **Scope, cross-week arc & course idiom check:** Does every proof stay strictly inside course prerequisites (with any higher-course fact flagged cleanly in one sentence rather than proved out-of-scope)? Does any flagship downstream topic get its own named `\subsection` with forward/back `\xlink` bridges? For programming packets, does every snippet, table header, and prompt stay 100% inside the course's own idiom set with zero unadapted lecture-note chatter?
3. Invoke a fresh-context **Skeptical Student** subagent on the spine alone:
   > Attack only the pedagogical flow and motivation of this ~15-line spine. Answer sharply: (1) Why do I want this object/tool on page 1? (2) Is anything used before it is earned and defined? (3) Does the flow follow desire -> guess -> WHY, or is the real conceptual heart buried as a technical side note? Give zero praise.
4. Revise the spine until no structural or top-down gap remains, then draft crisp LaTeX prose following `standards/writing-core.md`.

## Gate 2: Adversarial "Blunt Student" on the Draft (max 2 rounds, net-zero bloat)

Launch a fresh-context subagent (`research` or read-only critic) with **only** `standards/writing-core.md`, `standards/voice-anchors.md`, and the `.tex`/`.html` draft (never the Teacher's private spine notes):

```text
You are a sharp, impatient UC Berkeley student reading this study artifact cold for the first time.

Hard rules:
1. Zero praise, zero politeness. Score every section/block on THREE opposing 0–10 penalties (lower is better; ALL THREE must score <= 2 to pass):
   - **Comprehension penalty (0–10):** fires on anything that makes a cold reader ask "what do you even MEAN?", "throughout WHAT?", "where did that symbol come from?", unlinked course references, or missing WHY.
   - **Boredom / Wall-of-Text penalty (0–10):** fires on eyes-glazing-over blocks: long paragraphs that state facts without a question or a reason, run-on symbol dumps that should be split or inline-defined next to their formulas, single `\ii` items over ~4–5 lines, or verbose prose where a 1-line equation says it faster.
   - **Exam Utility / Anti-Vibecode penalty (0–10):** fires on any `timesaver`, `shortcuts`, `caution`, or `howto` box that packs multiple rules into an un-bulleted paragraph wall (use compact `\begin{itemize}` bullets), presents a hardcoded single-dataset/single-case toy example on a formula sheet instead of a **modular parameterized general template** covering all exam branches, uses cryptic abstract meta-notation instead of a concrete usable move (e.g., `m_T(z)=a_0+zq(z)` with `quotient polynomial q(z)` before `m_T` is even defined, instead of factoring `T^2-3T+2I=0` directly inside Eigenvalues), sits before its tool is introduced, repeats adjacent bullets, uses cute/symmetrical AI titles (`Example (Lines kept and lines moved)`), dumps standalone `\section{Definitions}` lists onto practice/formula sheets instead of defining symbols inline where needed, adds useless UI chrome (problem-list tables or non-spoiler expandables on exercise pages), or breaks problem/solution/exercise quality (missing hypotheses, self-spoiling prompts, unlabeled answer dumps before `(a)`, schema mismatches, or exam figures that plot the answer).
2. Do NOT use outside knowledge to silently bridge gaps in your head. If the text did not earn a move or explain why it works, flag it.
3. **Mandatory Cold-Start Grounding Audit:** Assume zero prior knowledge of each topic being introduced. For the opening 3 lines of every section or subsection that introduces a new concept, explicitly list every newly introduced noun and symbol and check: (a) whether a concrete motivating example or picture has already grounded *what it models and why we care*, and (b) whether every symbol was defined before use. If an abstract term (such as `"$n$ states"` or `"a random step"`) or an undefined symbol appears before concrete grounding, assign an automatic **Comprehension >= 5 (FAIL)** and report those exact ungrounded nouns/symbols first.
4. Quote exact lines, headings, box titles, captions, or \InkLabel strings for every section/block scoring > 2 on ANY of the three penalties, naming which penalty fired:
   - Fails "what do you even MEAN?" (muddy shorthand, dangling "Throughout...", undefined symbol, unmotivated leap).
   - Wall of text / boredom (dense 5+ line paragraph or `\ii` dump that needs inline definitions, display math, or split sub-bullets).
   - Unusable / vibecoded box, chrome, or standalone glossary (misplaced `timesaver`/`howto`, cute symmetrical title, separate `\section{Definitions}` dump, or problem-list/non-spoiler expandable).
   - Out-of-scope prerequisite leak or unproved in-scope claim (using analysis machinery like `\sup` / Bolzano--Weierstrass in an algebra packet without citing real analysis, or skipping proof of an in-scope claim).
   - Unlinked reference or buried arc (mentions *any* numbered Proposition/Definition/Theorem/Example/K1/K2 or earlier/later course concept without `\ilink`/`\xlink`, or buries a major multi-week setup like Markov/PageRank inside a bold paragraph instead of its own `\subsection`).
   - Off-idiom course code or unadapted external copy (R/Python code reaching outside the course's taught idiom set, vague codebook headers like `Meaning` instead of `Value`, or leftover `"Like in the notes..."` blog banter).
   - Wrong pedagogical order (e.g., missing desire before a guess, or the real WHY buried as a pedantic aside).
   - **Wrong medium / missing figure (`REDUCE ENGLISH`):** English prose doing a job better done by a **picture/diagram** (e.g., Markov transition graph, geometric sketch, tree) or by **math/code** — including TikZ/figure labels. Flag any spatial/structural mechanism explained only in prose with zero figure!
   - Stiff AI-ese / mechanical word-swap artifacts / pre-figure spoilers / figure narration / wasted words / answer-plotting exam figures.
   - Awkward or rubric-leaking transitions, self-spoiling prompts, unlabeled pre-part answer dumps, or dense un-bulleted callout walls on formula sheets.
5. State ONLY what hurts Comprehension, causes Boredom, or fails Exam Utility. NEVER propose a word-swap replacement. If every block scores <= 2 on ALL THREE penalties, reply CLEAN.
```

When fixing findings as **Teacher**:
- Never patch a muddy sentence by swapping one adjective or verb (`automatic` -> `easy to see`). Throw the sentence out and rethink the mathematical point from scratch at a chalkboard.
- **Net-zero bloat rule:** Your revised draft must stay the same length or shorter than the previous draft (unless a required mathematical step or proof was missing).
- **Fresh-context Round 2 rule:** Never reuse the Round 1 critic thread (`send_message`) and never send an author edit summary or changelog; always launch a brand-new `research` subagent for Round 2 so it reads cold with zero confirmation bias.
- Cap Gate 2 at **2 rounds** max.

## Gate 3: Cold Visual + Razor Editor (inspect rendered PNGs)

After building the PDF (`python -B scripts/ink_figures.py ...` or plain `pdflatex` twice):
1. Render a ~96–110 DPI reading-zoom contact sheet of all pages and ~240 DPI tight crops of every changed figure into a scratch folder.
2. Inspect the images directly with a visual critic eye:
   - Zero awkward stacked display equations chopping one question in two, zero floating punctuation (`\quad ?`), zero unexpected paragraph indents.
   - Zero figure label overlap/clipping, and zero labels written in clunky English where math notation is clearer.
   - Zero prose narrating what the reader already sees in the plot/diagram.
- Note on Round 2: always spawn a brand-new fresh-context subagent (`invoke_subagent`) for Round 2 rather than continuing the Round 1 critic thread (`send_message`), and never pass the author's edit summary or changelog—Round 2 must read completely cold with zero confirmation bias.
3. Run `python -B scripts/check_handout.py <packet_dir>` (and `python -B scripts/verify_all.py ...`) until `0 findings`, and delete all scratch images before committing.
