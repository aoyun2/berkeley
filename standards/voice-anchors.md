# Voice Anchors: Eradicating Subtle AI Prose

Aaron, 2026-12-15. Every anchor below is a **thinking lens for how to approach writing**, never a mechanical find-and-replace rule. Surface buzzword blacklists and automated linters catch only naive AI habits (*delve*, *pivotal*, *moreover*). Modern language models — even with clean lint scores — leave deeper stylistic fingerprints, and mechanical word-swaps only make those fingerprints weirder.

## Why Blacklists and Mechanical Swaps Fail

Stylometric and human-detection research (Russell, Karpinska, & Iyyer, ACL; Shaib, Chakrabarty et al., COLM; Clark et al., arXiv:2610.29162; in-context style-transfer studies) establishes three facts:

1. **Telling a model "do not sound like AI" fails.** Negative-only constraints trigger the pink-elephant effect and push the model toward a different uniform fallback register (`plainly`, `quietly`, `nothing`, `yields`, `automatic`). Positive, human-written calibration exemplars shift vocabulary, syntax, and clause rhythm far more strongly.
2. **Blind word-swapping produces gibberish.** Turning *"assumed $f$ equaled an infinite series ... neither of which is automatic"* into *"assumed $f$ is an infinite series ... neither step is easy to see"* swaps `equaled` $\to$ `is` and `automatic` $\to$ `easy to see` without fixing the underlying thought, leaving a reader asking *"what do you even mean?"* When a sentence is muddy or textbook-stiff, discard it and state the concrete mathematical point from scratch.
3. **Compressed LLM syntax survives linting.** Once buzzwords disappear, five deep fingerprints remain:
   - **Vague compressed claims instead of concrete steps:** writing *"assumed $f$ equaled an infinite series and integrated term by term, neither of which is automatic"* instead of naming the two actual assumptions we still need to justify.
   - **Textbook-shorthand predicates and backshifted math tense:** leaning on compressed words like *automatic*, *yields*, *handles*, *captures*, *ensures*, *guarantees*, or past-tense math statements instead of thinking through the mathematical action in plain present tense.
   - **Agentless nominalizations as sentence subjects:** opening with *"The derivation above assumed..."*, *"This construction guarantees..."*, or *"The picture is encouraging:"* instead of *"We assumed..."* or starting directly from the math.
   - **Metronomic cadence and register flatness:** uniform medium-length sentences of similar clause depth. Real mathematical expositors (Evan Chen in *OTIS Excerpts*, Paul Zeitz in *The Art and Craft of Problem Solving*, USACO Guide authors) mix blunt 4–6 word turns with precise multi-clause derivations.
   - **Pre-figure spoilers, figure narration, and unrequested framing:** writing *"The picture is encouraging"* before a plot, *"In that plot..."* repeating what the reader sees in the figure, *"Our main question is simple:"*, or textbook-style section wrap-ups.

## Contrastive Calibration Lenses

| Stiff / fuzzy habit to recognize | Clear chalkboard thinking | Why the rethink works |
|---|---|---|
| "The derivation above assumed $f$ equaled an infinite series and integrated term by term, neither of which is automatic when $f$ has jumps." | "In \ilink{sec-amounts}{the previous subsection}, we made two big assumptions: that $f(x)$ equals an infinite trig series \eqref{eq-trig-sum}, and that we can swap $\int_{-T}^T$ with $\sum_{n=1}^\infty$. We have no proof of either yet." | Discards the whole foggy sentence (never a mechanical swap to *"is easy to see"*) and names the exact two unproved steps. |
| "Replacing $(A,\varphi)$ by $a_n\cos\frac{n\pi x}{T}+b_n\sin\frac{n\pi x}{T}$ makes the unknown coefficients completely linear." | "The unknown shift $\varphi$ is stuck inside $\sin$; expanding $\sin(\frac{n\pi x}{T}+\varphi)$ pulls both unknowns out front as plain numbers $a_n,b_n$ we can solve for." | Unpacks the real algebraic snag instead of hiding behind compressed jargon. |
| "Superposition handles the series one frequency at a time." | "By superposition, we solve for one frequency at a time." | Never personifies a theorem (*handles*); states what *we* do. |
| "Dividing by $T=\pi$ yields $a_0=2$." | "Dividing by $T=\pi$ gives $a_0=2$." | Everyday spoken verb (*gives*) instead of textbook *yields*. |
| "A product of a sine times a cosine integrates to zero." | "Since $\sin x\cos x$ is odd, $\int_{-\pi}^\pi \sin x\cos x\,dx = 0$." | Uses math notation directly where math is clearer than English. |
| Label `(b) the three terms of $f$ times $\cos x$` and `$2\cos x\cdot\cos x$: integral $2\pi$` | Label `(b) terms of $f(x)\cos x$` and `$\int_{-\pi}^\pi 2\cos^2 x\,dx = 2\pi$` | Writes figure labels and captions in clean math whenever math is faster to read than English. |
| "Theorem X says that..." | "Theorem X is equivalent to..." / "By Theorem X, ..." | Never personifies theorems (*says that*, *tells us*, *sees*, *decides*). |
| "A spanning set can contain redundant vectors, so we shrink it to a basis." | "A basis lets us break every vector into unique coordinates tuned to the problem." | Opens with the *goal and leverage*, not a trivial defect. |
| "The picture is encouraging: partial sums look like the wave." + "In that plot, $S_1, S_3, S_5$ track..." | Let the figure follow the question directly, with labels on the curves so no narration is needed. | Cuts pre-figure spoilers and words describing what the reader already sees. |
| "Wait---why stop there? Our main question is simple: can we..." | "Can we build a periodic function out of pure sines and cosines?" | Cuts performative interjections and throat-clearing; opens directly with the genuine question. |

## Mandatory 3-Gate Asymmetric Loop (Spine $\to$ Blunt Student $\to$ Visual Razor)

Whenever authoring or rewriting a handout, formula sheet, exercise page, or solution, run these three asymmetric gates in order (see `.claude/skills/packet-3gate/SKILL.md` for copy-pasteable prompts):

1. **Gate 1 — Spine Lock (before writing any LaTeX):** Before drafting prose, the Teacher writes a ~15-line spine: *(a) Desire* (why do we want this representation/tool—what becomes easy?), *(b) First guess / concrete case* (worked cleanly on a concrete example), *(c) The real "WHY"* (the conceptual heart explaining why the guess works—never demoted to a technical patch), *(d) Edge cases / exam tricks*. A fresh-context **Skeptical Student** attacks *only* the flow, motivation, forward references, and whether the conceptual heart is buried. Lock the spine before writing a single sentence of LaTeX.
2. **Gate 2 — Adversarial "Blunt Student" on the Draft (capped at 2 rounds, net-zero bloat):** Run a fresh subagent with zero memory of drafting, given *only* `standards/writing-core.md`, this file, and the finished `.tex`/`.html` source (never the Teacher's planning notes). Enforce three anti-sycophancy rules: (a) zero praise and zero mental gap-filling from pretraining; (b) cite exact offending quotes where a cold reader asks *"what do you even MEAN?"*, where a guess feels unmotivated or the real "WHY" is missing, where math vs. English is the wrong medium (including figure labels), or where prose wastes words; (c) state the confusion only — never prescribe word-swaps so the Teacher rethinks muddy passages from scratch under a flat-or-shorter word budget.
3. **Gate 3 — Cold Visual + Razor Editor (inspects rendered PDF PNGs, not `.tex`):** Inspect the rendered reading-zoom contact sheets (~100 DPI) and tight-cropped figures (~240 DPI) to catch ugly display-math splits, floating punctuation (like `\quad ?`), awkward indentation, cramped labels, cutoffs, and any prose narrating what the figure already shows.
