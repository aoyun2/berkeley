# Voice anchors

Read [the writing core](writing-core.md) first. This file shows the difference between the old style of this repository and the style we want, on real passages from [Math 110 week 8](../semesters/2026-fall/math110/handouts/2026-10-19-generalized-eigenvectors-jordan/handout.tex). Use the pairs to tune your ear before drafting. They are not find-and-replace rules: when a passage sounds like the left column, throw it away and explain the point again from the beginning.

| Old | New | What changed |
|---|---|---|
| "Not every operator is diagonalizable: … the eigenspaces can be too small. We can still complete a basis, with the vectors that $T-\lambda I$ sends to $0$ after repeated application." | "Each $v_j$ is almost an eigenvector. The only thing wrong is the extra term at the end. So let's try to get rid of it. … If $\mu\ne\lambda$, we can. … If $\mu=\lambda$, we can't. … So $T-\lambda I$ doesn't send $v_2$ to $0$, but it sends $v_2$ to something that it *does* send to $0$." | The old text announces the idea. The new text does a calculation in which the reader finds it. |
| "The missing direction is $e_2$, so follow $e_2$ under $A-I$." | "What about $e_2$? We have $Ae_2=e_2+e_1$, so $e_2$ is almost an eigenvector, with extra term $e_1$." | Asks the question the reader has, and answers it with what they've just learned. |
| (definition, then the next proposition) | "When you see '$v\in G(\lambda,T)$', you can think to yourself '$T-\lambda I$ sends $v$ to $0$ eventually'." | Says how to think of the definition. |
| "Two questions come next. Is $G(\lambda,T)$ a subspace? And how many applications can a vector need?" | "Is $G(\lambda,T)$ really a subspace? I called it an eigen*space*, but I defined it as a union …" | Explains why anyone would ask, and doesn't announce that questions are coming. |
| "The first guess $V=\nul N\oplus\range N$ fails: $\nul N=\range N=\spn(e_1)$." | "… which makes it tempting to guess that $V=\nul T\oplus\range T$. Let's try it. … The dimensions add up to $2$ as they should, but the two subspaces are the same one! What went wrong is …" | The reader makes the guess, sees it fail, and finds out why. |
| "1. Suppose $\sum a_iv_i=0$ and fix $k$. 2. On the eigenvector $w$, each $T-\lambda_iI$ multiplies by $\lambda_k-\lambda_i$ (T7: eigenvalues). 3. Let $S=\dots$" | "We want to apply an operator that sends every $v_i$ except $v_k$ to $0$. That's not hard to find. … The trouble is that it's not clear what this does to $v_k$. … So let's turn $v_k$ into an eigenvector first." | A proof in paragraphs, with the reason before the step. |
| "by (T5: polynomials in $T$ commute) and null spaces stop growing by $T^n$ (Prop. 70)" | "because polynomials in $T$ commute" (linked); "by Proposition 70" (linked) | The link is part of the sentence. |

## Signs that a draft has gone wrong

- The main idea is stated as a decision ("let's also accept …") and justified only by a proof later on.
- You can delete the first sentence of a section and lose nothing.
- Three sentences in a row state facts, and none of them says why we're looking at those facts.
- A paragraph would make sense only to someone who already knows the topic.
- All the sentences are about the same length, or they pile up abstract nouns ("the derivation of the decomposition").
- The text talks about itself ("in this section", "now we're ready to", "we'll see later"), or announces its importance ("the key idea is", "crucially", "it is worth noting") instead of saying the thing.
- A sentence has been polished until it's vague. Ask "what do you mean?", and write down the answer.
- The writing imitates friendliness: exclamation marks everywhere, or questions the reader wouldn't ask.

## Checking a draft

Follow [the 3-gate skill](../.claude/skills/packet-3gate/SKILL.md): agree on the story of each section before writing, have someone who hasn't seen the plan read the draft cold, and then inspect the rendered pages. The cold reader answers four questions about every section: What did I want at the start? What did I try? Why does the result work? Where did I have to stop and reread?
