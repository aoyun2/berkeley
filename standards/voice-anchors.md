# Voice Anchors: Eradicating Subtle AI Prose

Aaron, 2026-12-15. Surface buzzword blacklists and automated linters catch only naive AI habits (*delve*, *pivotal*, *moreover*). Modern language models — even with clean lint scores — leave deeper stylistic fingerprints that alert an expert human reader immediately.

## Why Blacklists and Linters Fail

Stylometric and human-detection research (Russell, Karpinska, & Iyyer, ACL; Shaib, Chakrabarty et al., COLM; Clark et al., arXiv:2610.29162; in-context style-transfer studies) establishes two facts:

1. **Telling a model "do not sound like AI" fails.** Negative-only constraints trigger the pink-elephant effect and push the model toward a different uniform fallback register (`plainly`, `quietly`, `nothing`, `yields`, `automatic`). Positive, human-written calibration exemplars shift vocabulary, syntax, and clause rhythm far more strongly.
2. **Compressed LLM syntax survives linting.** Once buzzwords disappear, five deep fingerprints remain:
   - **Tense backshifting in mathematics:** writing *"assumed $f$ equaled..."* or *"showed $T$ was..."* instead of the timeless mathematical present (*"assumed $f$ is..."*, *"showed $T$ is..."*).
   - **Textbook-shorthand predicates:** compressing everyday ideas into dead verbs/adjectives like *automatic*, *yields*, *handles*, *captures*, *ensures*, *guarantees*, *survives*, or *makes the unknown coefficients completely linear*.
   - **Agentless nominalizations as sentence subjects:** opening with *"The derivation above assumed..."*, *"This construction guarantees..."*, or *"The picture is encouraging:"* instead of *"We assumed..."* or starting directly from the math.
   - **Metronomic cadence and register flatness:** uniform medium-length sentences of similar clause depth. Real mathematical expositors (Evan Chen in *OTIS Excerpts*, Paul Zeitz in *The Art and Craft of Problem Solving*, USACO Guide authors) mix blunt 4–6 word turns with precise multi-clause derivations.
   - **Pre-figure spoilers, figure narration, and unrequested framing:** writing *"The picture is encouraging"* before a plot, *"In that plot..."* repeating what the reader sees in the figure, *"Our main question is simple:"*, or textbook-style section wrap-ups.

## Contrastive Calibration Pairs

| AI-ese (never write this way) | Human chalkboard voice (write this way) | Why the change matters |
|---|---|---|
| "The derivation above assumed $f$ equaled an infinite series and integrated term by term, neither of which is automatic when $f$ has jumps." | "In \ilink{sec-amounts}{the previous subsection}, we assumed $f$ is an infinite series and integrated term by term; neither step is easy to see when $f$ has jumps." | Active subject (*we*), timeless present tense (*is*), spoken English (*easy to see*, never *automatic*). |
| "Replacing $(A,\varphi)$ by $a_n\cos\frac{n\pi x}{T}+b_n\sin\frac{n\pi x}{T}$ makes the unknown coefficients completely linear." | "The unknown shift $\varphi$ is stuck inside $\sin$; expanding $\sin(\frac{n\pi x}{T}+\varphi)$ pulls both unknowns out front as plain numbers $a_n,b_n$ we can solve for." | Unpacks the real algebraic snag instead of hiding behind compressed jargon. |
| "Superposition handles the series one frequency at a time." | "By superposition, we solve for one frequency at a time." | Never personifies a theorem (*handles*); states what *we* do. |
| "Dividing by $T=\pi$ yields $a_0=2$." | "Dividing by $T=\pi$ gives $a_0=2$." | Everyday spoken verb (*gives*) instead of textbook *yields*. |
| "A product of a sine times a cosine integrates to zero." | "Since $\sin x\cos x$ is odd, $\int_{-\pi}^\pi \sin x\cos x\,dx = 0$." | Uses math notation directly where math is clearer than English. |
| "Theorem X says that..." | "Theorem X is equivalent to..." / "By Theorem X, ..." | Never personifies theorems (*says that*, *tells us*, *sees*, *decides*). |
| "A spanning set can contain redundant vectors, so we shrink it to a basis." | "A basis lets us break every vector into unique coordinates tuned to the problem." | Opens with the *goal and leverage*, not a trivial defect. |
| "The picture is encouraging: partial sums look like the wave." + "In that plot, $S_1, S_3, S_5$ track..." | Let the figure follow the question directly, with labels on the curves so no narration is needed. | Cuts pre-figure spoilers and words describing what the reader already sees. |
| "Wait---why stop there? Our main question is simple: can we..." | "Can we build a periodic function out of pure sines and cosines?" | Cuts performative interjections and throat-clearing; opens directly with the genuine question. |

## Mandatory 3-Stage Anti-AI-Voice Pipeline

Whenever authoring or rewriting a handout, formula sheet, exercise page, or solution, execute these three stages in order:

1. **Stage 0 — Prime context before drafting:** Read `standards/writing-core.md` and this file (`standards/voice-anchors.md`) immediately before writing prose, plus the course's model packet (for Berkeley Fall 2026: Sections 2.1–2.2 of `semesters/2026-fall/math54/handouts/2026-11-30-fourier-series/handout.tex`, or USACO Guide pages for programming exercises).
2. **Stage 1 — Two-stage chalkboard drafting:** First list the goal, concrete example, key hurdle, and proof steps in terse notes. Then draft the running prose as if speaking aloud at a chalkboard to a sharp peer—direct, present-tense for math, uneven in sentence length, zero textbook padding.
3. **Stage 2 — Separate-context adversarial chalkboard critic:** Run a fresh subagent with no memory of drafting. Give it only `standards/writing-core.md`, `standards/voice-anchors.md`, and the finished `.tex`/`.html` source. Its job is *not* just running a regex linter: it reads every sentence aloud and rewrites from scratch any sentence with backshifted math tense (*equaled*), compressed textbook predicates (*automatic*, *yields*, *handles*, *captures*), dead nominalizations, uniform cadence, English math paraphrases, personification, or figure narration, then verifies the diff dropped zero mathematics.
