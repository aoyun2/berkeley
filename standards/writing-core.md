# Writing core

The model for all study material is Tom Leinster's *Galois Theory* course notes ([arXiv:2408.07499](https://arxiv.org/abs/2408.07499)). Aaron asked for its writing and its way of thinking about teaching to be copied one to one (2026-12-22). Before you write anything, read Sections 1.1, 4.3, 5.1 and 8.1 of those notes, and then [Math 110 week 8](../semesters/2026-fall/math110/handouts/2026-10-19-generalized-eigenvectors-jordan/handout.tex), which is the reference handout in this repository. Copy the method and the voice. Never copy his sentences.

These rules describe how to think. They are not a template, and sections don't all have to have the same parts. Where an older rule in this repository disagrees with this file, this file wins.

## The method

1. **Begin with something the reader wants.** Put the reader in a situation: they have an operator, or a dataset, or a function to write, and they'd like something. Let them try the natural thing. Let it go wrong, or nearly work. The idea of the section is what you do next. The reason must be the course's own reason, taken from its textbook and notes. For example: you'd like $Tv_j=\lambda_jv_j$ for a whole basis; the best you can always have is $Tv_j=\lambda_jv_j$ plus a combination of earlier vectors; so try to get rid of the extra term.

2. **Let the reader arrive at the idea. Never announce it.** Two questions must be answered in the opening, before the definition: why is this the natural thing to do, and why does it work? A small calculation usually answers both. (Trying to remove the extra term shows that it can't be removed when the two eigenvalues are equal, and that a second application of $T-\lambda I$ then sends it to $0$. Doing the same to each vector of a basis shows why these vectors fill $V$.) The proof later is that calculation written out in general, so a reader who has understood the opening already knows how the proof goes. If a draft says "let's also allow", "it turns out that", or "the surprise is", and the reason comes pages later, the opening isn't finished: find the calculation that forces the idea.

3. **Say the idea in plain words before you make it formal.** Work the smallest example that shows it, by hand, in full. Say what you notice. Only then write the definition, which should feel like a record of what the reader has just seen.

4. **After a definition, tell the reader how to think of it.** Give the sentence they should say to themselves when they see the symbol. (For $v\in G(\lambda,T)$: "$T-\lambda I$ sends $v$ to $0$ eventually".) Then give the simplest case, and go back to the example.

5. **Ask the question the reader has at that moment, and answer it.** "Is it a subspace?" "Do you have to check infinitely many powers?" "Could it be less than $k$?" These questions are the joints between paragraphs. If you can't say what question a paragraph answers, it's in the wrong place or it isn't needed.

6. **Let the reader guess, including wrongly.** Before a theorem, say what you'd expect and why. If the natural guess is false, test it on the example, see it fail, and find out what went wrong. The correct statement is then a repair of the guess.

7. **Give the reader something small to do, straight away.** A `quickex` follows a new idea and takes a minute or two: finish a gap, try the next case, read something off the figure. If it's harder, say so and give a hint. Put short answers in `solutions.tex`. A graded problem is never used as a quick exercise.

8. **Warn about the specific wrong belief.** A `caution` says what people wrongly think and gives the smallest counterexample. It isn't for general advice.

9. **Put anything optional in a `digression`.** It's short, it's interesting, and nothing later depends on it. Most sections have none.

10. **Write proofs as someone explaining.** Use paragraphs, not numbered fragments. Say what's enough to show. Say why you take the unusual step before you take it ("we'd like to know what this does to $v_k$; if $v_k$ were an eigenvector, there'd be no problem; so turn it into one first"). Reuse earlier results instead of proving them again inside a longer proof. If a proof is long, say what the approach is, in terms of the mathematics ("induction on dimension: $\range N$ is smaller than $V$, so assume it has a chain basis"). If it's short, be brief.

11. **Go back to the example.** After a main theorem, say what it means for the example you began with.

## The voice

- One person talking to one student. Use "I", "you", "we" and "let's", with contractions. Read it aloud: if you wouldn't say it at a blackboard, rewrite it.
- Vary the length of sentences. Short ones carry the turns: "That's not $0$." "Can we do better? We can."
- Be honest. Say when a guess is wrong, and when a proof needs a later course.
- Say the literal thing. No metaphors in ordinary sentences, and no theorem that "captures", "handles" or "unlocks". If an everyday comparison really helps, introduce it openly as a comparison and keep it short.
- A little humour is fine when it comes from the mathematics. Never perform enthusiasm.
- Mathematics goes in notation, reasons go in words. Don't pack a chain of symbols into a paragraph; display it.
- Give the noun again when "it" or "this" could be unclear.

## The page

- **Prerequisites come first**, in Section 1, under the title *Prerequisites*: the facts and definitions from earlier weeks that the handout uses. The text links to them where they're used.
- **No meta commentary (Aaron, banned).** The text talks about the mathematics and never about itself. Nothing about the handout, its sections, what's coming, what was covered, how to read it, or how hard it is. Cut "in this section I'll show you", "we'll prove this carefully later", "let me tell you the plan", "now we can prove the main theorem", "there's one more thing", "you've seen the whole idea", "no need to read this first". Leinster writes sentences like these. Don't copy them. If a sentence can be deleted and no mathematics is lost, delete it. A link back says the fact, not where it was: "since chains with independent bottoms are independent", not "as we saw above".
- **Link the words of the sentence.** Write "because \ilink{T5}{polynomials in $T$ commute}", or "by \hyperref[prop-70]{Proposition~70}". Don't interrupt a sentence with a label and its full title in brackets. Every reference is still a link, and a result with no number is linked by words that say what it is.
- **Boxes hold statements, not discussion.** Definitions, theorems and worked examples are boxed. Motivation, ideas of proofs and explanations are ordinary text. No "The idea" paragraph inside a theorem box, and no Motivation box.
- **Method boxes keep numbered steps**, because the reader will follow them during an exam. So do long calculations with separate stages. Everything else is prose.
- **Pictures** come right after the sentence they illustrate and show the mechanism, not only the result. Draw one whenever an idea is geometric, or is a process with steps. Don't describe in words what the picture already shows; ask a question about it instead.
- **Headings** say what the section is about, or ask its question.

## What doesn't change

- **Complete coverage.** Every result, method, shortcut, trap and edge case that could come up on the exam is included and proved. When you rewrite, move and reword, but never drop a result, an example or an exercise.
- **Course scope.** Use the course's vocabulary, notation and code conventions (see each `course-profile.md`; in Stat 20, `df |> summarize(...)`, never `df$col`). If a proof needs a later course, say so in one sentence and don't sketch it as if it were complete. No `\qed` on a sketch.
- **Nothing before it's defined.** This includes words in headings and figures.
- **Links between weeks.** When a topic returns weeks later, say so in both places, with links.
- **Solutions** begin with what a solver would notice first, give every step, and end with the answer.
- **Formula sheets** are for looking things up, so they stay compact: general templates with clear placeholders, and tables of cases. The voice above doesn't apply to them.
- **Code courses** use the same method. The situation is a function you want to write or a question about data, the smallest example is a few lines you can run, and the wrong guess is the bug you'd really write.
