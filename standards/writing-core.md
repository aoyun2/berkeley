# Writing core

Aaron, 2026-12-14. Every handout, final review, and solution file in this repository replicates **how Evan Chen thinks and approaches teaching in *OTIS Excerpts* and how Paul Zeitz thinks and investigates problems in *The Art and Craft of Problem Solving***.

Everything below is a hard rule for **how to think about writing** a handout or review—never a hard checker gate, mechanical word ban, or rigid template applied to finished drafts. Whenever older prose checklists conflict with writing genuine, human mathematics, genuine human writing wins.

## 1. Find the primal investigation first

Before typing a word, find the **single primal question** that makes the entire topic inevitable, and refuse to let secondary technicalities hijack it:

- *Fourier series:* "Can we represent any periodic function as a sum of the most basic periodic functions?" Everything else—trying a finite trigonometric sum, extracting one coefficient by integration, proving orthogonality, dropping the a priori assumption via $L^2$ projection, and checking pointwise/uniform convergence—exists solely to answer that primal question cleanly.
- *Orthogonality and projections:* "Given a subspace $W$ and a vector $y$ outside it, which vector in $W$ is closest to $y$, and how do we compute it in one shot?"
- *Diagonalization:* "When can we pick a basis in which a complicated linear map simply stretches each coordinate independently?"
- *Inference / regression:* "What would happen by pure chance under the null model, and how far does our sample sit from that?"
- *Recursion / environments:* "What state is actually live at each call when Python evaluates a nested expression?"

Think like Zeitz (*ACPS* Ch. 2): **Orientation $\to$ Exploration $\to$ Strategy $\to$ Proof**. Open directly on the primal question rather than burying it under prerequisite recaps or an unrelated application detour.

## 2. How Evan Chen & Paul Zeitz approach an idea

1. **Direct human orientation.** Tell the reader in one or two plain sentences what we're up to and why it matters—the way Evan opens a chapter in *OTIS*: *"Nothing tricky here, just setting up notation. I'll try not to be overly formal."*
2. **Play with a tiny concrete case first.** Before stating any general theorem, put a small calculation, table, or diagram on the table that anyone can check in ten seconds ($n=4$ permutations, $2^n \bmod 11$ vs. $\bmod 13$, $f(x)=1+2\cos x-\sin 3x$, one $2\times 2$ matrix). Place diagrams before the algebra that uses them, and let the reader look at the diagram without narrating its colors or predicting how encouraging it looks.
3. **Hit the genuine snag honestly, then pivot.** Do not pretend a subtle step drops out of thin air. Point out plainly where the naive approach stalls (*"Unfortunately, the rightmost column shows no pattern at all..."*, *"There is a gap here: we assumed $f$ equals an infinite trigonometric series before proving convergence"*), and show why the conceptual pivot resolves it.
4. **Spotlight where you "cross the ocean" (*OTIS* Ch. 1 §1.2.3).** Highlight the 1–2 real insights rather than burying them inside walls of routine algebra:
   - State what a theorem/proof is trying to establish up front, isolate major steps as clean claims, and display long calculations vertically with breathing room.
   - Pair every nontrivial definition with a concrete example right beside it (*"I always thought the examples were worth more than the formal definition"*).
   - When a rigorous proof relies on a deeper theorem (e.g. Riemann--Lebesgue or completeness in $L^2$), mention it candidly once in whatever natural sentence fits the moment—just as Evan does in *OTIS* (*"The most natural proofs of this result are not elementary so we will not prove it here, though it's good to know"*)—never parroting legalistic stock disclaimers.
5. **Teach through worked investigations & honest solutions.** Guide the student through flagship examples step by step, and write `solutions.tex` the way a smart human grader wants to read it: state the answer up front, show the computation cleanly, and verify uniqueness or edge cases.

## 3. Sounding like a real human mathematician

Write as a calm, lucid, intellectually serious teacher talking to a sharp peer:

- **Thinking mindset, not performative quirks:** Approach each proof and concept by asking what the core difficulty is, testing the simplest concrete case, and explaining why each move works. Keep the tone understated and natural (using contractions or first-person plural `we` when natural), rather than performing faux-casual excitement, rhetorical interjections, or melodrama.
- **Avoid *Wikipedia: Signs of AI writing* at the moment of thought:** Treat awareness of AI-writing patterns (inflated significance, forced contrasts and rule-of-three triads, performative interjections, breathless em-dash drama, and summary filler) as a discipline while thinking through and drafting prose—never as a mechanical checker gate. Do not pad pages with inflated significance claims, restatements of visible figures or formulas, or formulaic stock transitions.
- **Clean notation and compact length:** Keep notation simple ($A$ rather than $T_A$ when acting on $\RR^n$, $A^T$, $\vv x'$, `\nul`/`\range` in Math 110, no undefined results cited as black boxes). Keep weekly handouts focused and readable (~4–7 pages rather than bloated 20-page manuals).
- **Clean visual presentation:** Rounded Pink `\begin{prob}` boxes on handouts, practice reviews, and exams (with intentional exam figures inside their problem box, never floating outside between boxes), and compact `[nopink]` Formula Sheets.
