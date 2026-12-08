# Independent Cold-Read Review Rubric

Run an independent cold-read pass (from a fresh reader's perspective, separate from drafting) on every new or revised packet, recording `PASS` on each item in `audit.md` before shipping:

1. **Discovery-first (Problem $\to$ Snag $\to$ Concept):** Does every weekly concept subsection follow the uniform arc: **`Motivation.` (`qbox`: concrete goal & snag) $\to$ example/figure $\to$ definition/theorem $\to$ `The idea` (`ideabox` before every $\ge 4$-step proof) $\to$ proof**, with outside contrast tools (e.g., Taylor series) explaining what they try to achieve before why they fail?
2. **Visual-first & Zero Prose Walls:** Does every geometric, dynamical, structural, or graphical-contrast idea have a compact V4-inked figure directly beside the explanation? Are panel labels `(a)`, `(b)` single bottom titles, and are captions plain prose ($\le 220$ chars, zero `\textbf`, zero widows)?
3. **Substantive Motivations (`qbox`):** Zero `"How can..."` / `"How do..."` template spam and at most one `?`; every `qbox` states a concrete snag using already-known ideas and resolves inline via `\qlink{...}` in the same subsection.
4. **Inline Proofs & Self-Containment:** Zero `"Proofs of the facts used"` end-of-handout appendices; every proof sits directly after the statement or fact it proves; every cited result is named; every outside term is defined at first use.
5. **Layout & Cutoffs:** Visually inspect every rendered page at reading zoom (`96–110 dpi`) and every changed figure at `240 dpi` tight-crop zoom: zero split property lists (`(a)–(e)`, `1.–4.`), zero stranded headings or trailing colons, zero caption widows, zero right-margin overflows, zero blank-space gaps.
6. **Automated Gate (`verify_all.py`):** `python -B scripts/verify_all.py <packet_dir>` exits `0` with `0 findings` (covering LaTeX/PDF checks, ink DPI $\ge 550$, cross-week links, and freshness), and every computed number or code output was verified by Python/sympy.
