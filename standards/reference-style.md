# Reference style dossier

What the four teaching references actually do on the page, measured on the pages themselves, and the rules for our handouts that follow from it. Courses: CS 61A, Stat 20, Math 54, Math 110 (weekly handouts, final-review handouts, solutions). Companion files: [writing guide](writing-guide.md) and [prose tells](prose-tells.md). Where this file and those disagree, Section 7.9 says which wins.

Compiled 2026-12-11 from pages fetched that day.

## 0. Sources, licences, method

### Pages read in full

| Reference | Pages (all read whole; code, tables and quiz blocks parsed separately) |
|---|---|
| Composing Programs, 3rd ed. (composingprograms.com/3ed/, the edition the fa26 cs61a.org schedule links) | 1.2 Elements of Programming, 1.3 Defining New Functions, 1.5 Control, 1.6 Higher-Order Functions, 1.7 Recursive Functions, 2.1 Introduction (data), 2.2 Sequences, 2.3 Compound Data, 2.4 Mutable Data, 2.5 Object-Oriented Programming, 2.6 Implementing Classes and Objects, 2.7 Object Abstraction, 2.8 Lazy Evaluation, 2.9 Efficiency, 3.1 Introduction, 3.2 Functional Programming, Appendix: Orders of Growth (the two Gleam appendices are embeds of the Gleam language tour with almost no prose) |
| Composing Programs, 2nd ed. (composingprograms.com/pages/) | 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 2.3 Sequences, 2.4 Mutable Data, 2.5 OOP, 4.2 Implicit Sequences, 4.3 Declarative Programming (SQL; the 3rd edition has no SQL chapter) |
| BetterExplained (Kalid Azad) | An Intuitive Guide to Exponential Functions & e; A Visual, Intuitive Guide to Imaginary Numbers; An Intuitive Guide to Linear Algebra; matrix multiplication ("Understanding Matrix Multiplication / code is data"); A Gentle Introduction to Learning Calculus; Learn Difficult Concepts with the ADEPT Method; Developing Your Intuition for Math |
| 3Blue1Brown lesson pages (text adaptations of the Essence of Linear Algebra videos, by Kurt Bruns, James Schloss, River Way) | Linear combinations, span, and basis vectors; Linear transformations and matrices; The determinant; Eigenvectors and eigenvalues |
| Stat 20 notes (stat20.berkeley.edu; stat20.org no longer serves the site) | Fall 2026: Summarizing Categorical Data, Summarizing Numerical Data, Summarizing Numerical Associations, Intro to Probability, Confidence Intervals, Bootstrapping, Hypothesis Testing, Understanding the World with Data. Fall 2025 (paths moved in Fall 2026): Conditioning, Defining Causality, Randomized Experiments, The Method of Least Squares |
| CS 61A review material (cs61a.org/fa26) | Discussions 1, 2, 3, 4, 6, 7, 10, 11, 12 and solutions 4, 7, 11; Midterm 1/2/3 and Final study guides (PDF); exam-prep worksheets weeks 10 (sol), 13, 15 (+sol); lecture and lab titles on the schedule; Resources page |
| Stat 20 review material | Fall 2026 schedule (Week RRR, "Extras"); extras pages Mutually Exclusive vs. Independent, EV, Var, SD, Types of claims, Box Models, Causation extra practice, Prediction extra practice |

### Licences (this corrects the brief)

- **Composing Programs, 3rd edition** (the one the course uses now): Copyright John DeNero, **CC BY-NC-SA 4.0**. Quotes below from it are marked *CP3*.
- **Composing Programs, 2nd edition** (`/pages/`): John DeNero, based on SICP by Abelson and Sussman, **CC BY-SA 3.0 Unported**. Quotes marked *CP2*.
- **Stat 20 notes**: **CC BY 4.0** (site licence page; sources at github.com/stat20/stat20). Quotes marked *S20*.
- **BetterExplained** and **3Blue1Brown**: all rights reserved. Nothing from their prose is quoted below; every description is a paraphrase. Their section **headings** are listed as titles (a table of contents), because the brief asks for the heading lists; strip them if even titles should not appear.

Attribution line used for every quote: *CP3* = "Composing Programs, 3rd ed., John DeNero, composingprograms.com/3ed, CC BY-NC-SA 4.0"; *CP2* = "Composing Programs, John DeNero, composingprograms.com/pages, CC BY-SA 3.0"; *S20* = "Stat 20 course notes, UC Berkeley Department of Statistics, stat20.berkeley.edu, CC BY 4.0". Quotes are verbatim, including the source's own typos (marked [sic]).

### How the numbers were measured

Pages were fetched with curl and converted to text with a script that keeps headings, bold, italics, code blocks and callouts as markers. "Prose" means the text with code blocks, tables, headings, image captions, list items and 3Blue1Brown quiz blocks removed. Sentences are split at `.?!` followed by a capital; abbreviations are protected. Rates are per 1000 prose words. These are heuristics: treat a difference of less than about 20% as noise. Pooled numbers:

| Measure (per 1000 words unless noted) | CP3 (34.5k words) | CP2 4.2–4.3 (5.8k) | BetterExplained (13.1k) | 3Blue1Brown (9.4k) | Stat 20 notes (32.3k) |
|---|---|---|---|---|---|
| you / your | 1.0 | 0.2 | 14.3 | 18.3 | 9.4 |
| we / us / our | 12.4 | 8.3 | 28.4 | 9.1 | 19.9 |
| "let's" / "let us" | 0.3 | 0 | 3.4 | 1.1 | 1.5 |
| I / me / my | 0.1 | 0 | 14.1 | 3.6 | 2.8 |
| contractions (n't, 're, 'll, it's, …) | 1.1 | 0.2 | 27.2 | 11.8 | 7.9 |
| em/en dashes used as punctuation | 0.23 | 0.34 | 3.97 | 0.11 | 0.40 |
| "not X but (instead) Y" | 0.61 | 0.52 | 0.38 | 0.21 | 0.25 |
| questions | 0.1 | 0 | 7.8 | 3.0 | 3.4 |
| exclamations | 0.14 | 0 | 2.5 | 1.1 | 0.8 |
| mean sentence length (words) | 17.9 | 18.5 | 12.3 | 19.4 | 17.5 |
| median / 10th pct / 90th pct | 17 / 8 / 28 | 17 / 10 / 28 | 12 / 4 / 20 | 19 / 4 / 35 | 16 / 6 / 30 |
| sentences of 6 words or fewer | 4% | 2% | 22% | 14% | 11% |
| sentences per paragraph (mean) | 2.2 | 2.5 | 2.0 | 1.6 | 2.0 |
| one-sentence paragraphs | 36% | 23% | 35% | 60% | 48% |
| questions as % of sentences | 0.3% | 0% | 11% | 6.3% | 6.5% |
| bold "**Label:**" list items (count) | 0 | 0 | 12 | 0 | 11 |
| bold run-in "**Label.**" paragraphs (count) | 58 | 3 | 2 | 0 | 2 |

Per-page measurements (two or more pages per reference):

| Page | you | we | let's | contractions | questions | mean sentence | short (≤6) | one-sentence paras |
|---|---|---|---|---|---|---|---|---|
| CP3 1.6 Higher-Order Functions | 2.4 | 24.9 | 0.2 | 1.7 | 0 | 18.5 | 5% | 38% |
| CP3 2.8 Lazy Evaluation | 0 | 3.5 | 0 | 1.0 | 0 | 19.1 | 4% | 27% |
| CP3 2.4 Mutable Data | 0.4 | 17.0 | 0.4 | 0 | 0 | 18.1 | 3% | 28% |
| BE, e | 10.8 | 40.7 | 2.0 | 19.6 | 6.8 | 13.2 | 19% | 33% |
| BE, linear algebra | 4.1 | 33.9 | 5.0 | 23.1 | 8.1 | 10.5 | 29% | 38% |
| BE, ADEPT | 28.8 | 23.2 | 2.4 | 28.8 | 10.4 | 11.2 | 25% | 46% |
| 3B1B, span | 23.7 | 7.4 | 0 | 13.7 | 3.7 | 19.2 | 18% | 61% |
| 3B1B, linear transformations | 16.7 | 10.7 | 1.3 | 9.9 | 3.4 | 21.9 | 14% | 70% |
| 3B1B, eigenvalues | 14.7 | 11.7 | 1.7 | 13.3 | 1.7 | 18.6 | 14% | 50% |
| S20 Bootstrapping | 5.8 | 19.8 | 1.9 | 5.8 | 2.4 | 18.2 | 8% | 28% |
| S20 Hypothesis Testing | 2.6 | 7.4 | 0.4 | 4.1 | 5.2 | 19.2 | 7% | 38% |
| S20 Defining Causality | 11.5 | 13.1 | 1.6 | 10.5 | 4.2 | 19.5 | 9% | 53% |

Words per paragraph: CP 30–55, BetterExplained 23–33, 3Blue1Brown 30–37, Stat 20 31–45.

Signposting words (per 1000, CP3 group here is all 3rd-edition pages, 41k words):

| | "For example/instance" | "below" | "the following" | "Consider" | "Here is/Here's" | "Notice/Note that" | "Imagine" | "simply/just" |
|---|---|---|---|---|---|---|---|---|
| CP3 | 1.9 | 1.2 | 0.7 | 0.5 | 0.2 | 0.1 | 0.0 | 1.0 |
| BE | 0.2 | 0 | 0.3 | 0.2 | 2.1 | 0.3 | 0.8 | 3.5 |
| 3B1B | 1.4 | 0.4 | 0.6 | 1.0 | 1.0 | 0.7 | 0.7 | 3.8 |
| S20 | 0.8 | 1.0 | 0.6 | 0.5 | 0.7 | 0.7 | 0.4 | 1.8 |

### Things in the sources not to imitate

- The Stat 20 site shows drafting residue on published pages: "Alternate intro: do you think smoking causes cancer? …" (Defining Causality), "Add a second example with a high p-value" (Hypothesis Testing), "MOVE THIS PARAGRAPH TO FOOTNOTE?", a "This page covers… TODO" box (Bootstrapping), and a bracketed note to add a clickbait reference (Experiments). These are not style.
- Some Stat 20 extras (Causation extra practice, Prediction extra practice, Types of claims) are new, bold-heavy and list-heavy ("**Summary:** Invalid because …" ×3 per item; 104–192 bold spans per page). Use the extras for how review content is organized, and the notes for how prose sounds.
- BetterExplained is a personal blog: first person, complaints about textbooks, puns, a fixed two-word sign-off. Section 2 separates its teaching moves (which we copy) from its blog voice (which we do not).

---

## 1. Composing Programs (CS 61A)

### 1.1 Headings

3rd edition, verbatim, as nested on the pages read:

- **1.2 Elements of Programming**: Expressions · Call Expressions · Importing Library Functions · Names and the Environment · Evaluating Nested Expressions · Pure and Non-Pure Functions (Pure Functions · Non-Pure Functions)
- **1.3 Defining New Functions**: Def Statements · Environments · Calling User-Defined Functions · Example: Calling a User-Defined Function · Local Names · Choosing Names · Functions as Abstractions · Operators
- **1.5 Control**: Statements · Compound Statements · Local Assignment · Conditional Statements (Boolean Values and Operators) · Iteration · Testing (Assertions · Doctests)
- **1.6 Higher-Order Functions**: Functions as Arguments · Functions as General Methods · Defining Functions III: Nested Definitions (Lexical Scope) · Functions as Returned Values · Example: Newton's Method (Computing Roots) · Currying · Lambda Expressions · Abstractions and First-Class Functions · Function Decorators
- **1.7 Recursive Functions**: The Anatomy of Recursive Functions · Mutual Recursion · Printing in Recursive Functions · Tree Recursion · Example: Partitions
- **2.1 Introduction**: Native Data Types (Floats · Non-Numeric Types) · Working with Types (Type Inspection · Type Coercion · Type Hints)
- **2.2 Sequences**: Lists · Sequence Iteration (Sequence Unpacking · Ranges) · Sequence Processing (List Comprehensions · Aggregation · Higher-Order Functions) · Sequence Abstraction · Strings · Dictionaries (Dot Notation) · Tuples
- **2.3 Compound Data**: The Object Metaphor · Data Classes · Data Abstraction · Linked Lists · Trees (The Tree Abstraction · Tree-Recursive Functions)
- **2.4 Mutable Data**: Mutable Containers · Local State · The Benefits of Mutation · The Cost of Mutation
- **2.5 Object-Oriented Programming**: Objects and Classes · Defining Classes · Message Passing and Dot Expressions · Class Attributes · Inheritance · Using Inheritance · Multiple Inheritance · The Role of Objects
- **2.6 Implementing Classes and Objects**: Dispatch Dictionaries · Instances · Classes · Using Implemented Objects
- **2.7 Object Abstraction**: String Conversion · Special Methods · Example: Ratios
- **2.8 Lazy Evaluation**: Iterators · Iterables · Built-in Iterators · For Statements · Generators and Yield Statements · Recursive Generators
- **2.9 Efficiency**: Measuring Efficiency · Memoization · Comparing Efficiency
- **3.1 Introduction**: Programming Languages · Interpreters
- **3.2 Functional Programming**: Functions (Strings and Output · Higher-Order Functions · Control · Iteration) · Data (Lists · Tuples · Results · Dicts · Algebraic Data Types)
- **Appendix: Orders of Growth**: Example: Exponentiation · Growth Categories

2nd edition, chapters not in the 3rd: **4.2 Implicit Sequences**: Iterators · Iterables · Built-in Iterators · For Statements · Generators and Yield Statements · Iterable Interface · Creating Iterables with Yield · Iterator Interface · Streams · Python Streams. **4.3 Declarative Programming**: Tables · Select Statements · Joins · Interpreting SQL · Recursive Select Statements · Aggregation and Grouping. (1.4 Designing Functions: Documentation · Default Argument Values; 2.4 adds Sequence Objects, Dictionaries, The Benefits/Cost of Non-Local Assignment, Implementing Lists and Dictionaries, Dispatch Dictionaries, Propagating Constraints.)

Bold run-in paragraph labels (a heading below the subsection level; a noun phrase and a period, then ordinary sentences): Length. · Element selection. · Membership. · Slicing. · Boolean contexts. · True and false values. · Extended environments. · Python Particulars. · Sharing and Identity. · Space. · Fast Exponentiation. · Infinite Generators. · Yielding from an iterable. · Theta Notation. · Lower-order terms. · Logarithms. · Further reading. · Where Clauses. · Order Clauses. (58 in the 3rd edition.)

**Kind of phrase.** Of the 111 section and subsection headings on the 3rd-edition pages: 94 (85%) are topic noun phrases naming the mechanism ("Lambda Expressions", "Local State", "Iterators"); 5 are "Example: <named instance>" ("Example: Newton's Method", "Example: Partitions", "Example: Ratios"); 11 are gerund phrases naming an activity ("Choosing Names", "Using Inheritance", "Measuring Efficiency", "Comparing Efficiency", "Computing Roots", "Working with Types", "Printing in Recursive Functions"); 1 is a series title ("Defining Functions III: Nested Definitions"). Two of the noun phrases are evaluative ("The Benefits of Mutation", "The Cost of Mutation"). The 2nd-edition 4.2–4.3 headings have the same make-up (all topic nouns plus one gerund, "Creating Iterables with Yield"). **None** is a question, a sentence, a clause with a verb, or a conclusion ("Generators run lazily" never appears; the heading is "Generators and Yield Statements"). Title Case throughout.

### 1.2 How sections open

Tally over 51 section openings (1.2–1.7, 2.8, 2.9): 29 open with a definition or a statement of fact, 8 with a problem, gap or limitation of what the reader has so far, 6 with a concrete example (code or numbers), 5 with a recap of what was built, 2 by correcting an earlier simplification, 1 with an analogy to something already known. A code block follows within the first three sentences in most definition-first openings. The big new abstractions of a chapter (higher-order functions, nested definitions, recursion, lambda, memoization's need) are motivated by an example or a limitation; small mechanisms (iterators, dot expressions, compound statements) are simply defined.

Specimens (verbatim):

1. Problem / questions first. Environments: "Our subset of Python is now complex enough that the meaning of programs is non-obvious. What if a formal parameter has the same name as a built-in function? Can two functions share names without confusion?" (*CP3* §1.3)
2. Concrete example first. Functions as Arguments: "Consider the following three functions, which all compute summations. The first, `sum_naturals`, computes the sum of natural numbers up to `n`:" (*CP3* §1.6)
3. Example, then the want. Conditional Statements: "Python has a built-in function for computing absolute values." [code] "We would like to be able to implement such a function ourselves, but doing so requires a comparison and a choice. We would like to express that if `x` is negative, `abs(x)` returns `-x`." (*CP3* §1.5)
4. Gap in what the reader can do. Lambda Expressions: "So far, each time we have wanted to define a new function, we needed to give it a name. But for other types of expressions, we don't need to associate intermediate values with a name." (*CP3* §1.6)
5. Definition first. Iterators: "Python and many other programming languages provide a unified way to process items of a container value sequentially, called an iterator. An *iterator* is an object that provides sequential access to values, one by one." (*CP3* §2.8)
6. Analogy to something known. Lazy Evaluation: "Python does not execute the body of a newly created function, but instead waits until that function is called. Defining a function creates the potential to compute results for any input, but the actual computation is delayed until requested." (*CP3* §2.8)
7. Definition, then an example problem. Recursive Functions: "A function is called *recursive* if the body of the function calls the function itself, either directly or indirectly." … "We'll begin with an example problem: write a function that sums the digits of a natural number." (*CP3* §1.7)
8. Recap of a slower method, then the improvement. Measuring Efficiency: "A more reliable way to characterize the efficiency of a program is to measure how many times some event occurs, such as a function call. Let's return to our first tree-recursive function, the `fib` function for computing numbers in the Fibonacci sequence." (*CP3* §2.9)
9. Correcting an earlier simplification. Local Assignment: "Originally, we stated that the body of a user-defined function consisted only of a `return` statement with a single return expression. In fact, functions can define a sequence of operations that extends beyond a single expression." (*CP3* §1.5)
10. Concrete table first. Joins: "Databases typically contain multiple tables, and queries can require information contained within different tables to compute a desired result. For instance, we may have a second table describing the mean daily high temperature of different cities." (*CP2* §4.3.3)

### 1.3 How motivation is created

The pattern is: a small working program the reader already understands → a second and third one like it, or a limit it runs into → a sentence that names the shared pattern or the limit → the new construct, named in that same or the next sentence → the construct applied back to the first program. It takes one to three paragraphs (60–250 words), never more than a screen.

1. **Higher-order functions (§1.6).** Three functions `sum_naturals`, `sum_cubes`, `pi_sum` are shown with their outputs. Then: "These three functions clearly share a common underlying pattern. They are for the most part identical, differing only in name and the expression involving `k` used to compute the term to be added." A template with `<name>` and `<term>` slots follows, then: "The presence of such a common pattern is strong evidence that there is a useful abstraction waiting to be brought to the surface." The slots become parameters of `summation`, and `sum_cubes` is rebuilt from it. About 200 words of prose and four code blocks before the name "higher-order function" is used for this example.
2. **Nested definitions (§1.6).** The limit of what was just built: "One negative consequence of this approach is that the global frame becomes cluttered with names of small functions, which must all be unique. Another problem is that we are constrained by particular function signatures: the `update` argument to `improve` must take exactly one argument." A concrete misfit follows (`sqrt_update(x, a)` takes two arguments), then "The solution to both of these issues is to place function definitions inside the body of other definitions." Lexical scope and *closures* are named only after the `sqrt(256)` trace. (*CP3*)
3. **Recursion (§1.7).** Starts from arithmetic the reader can do: `18117 % 10` is 7, `18117 // 10` is 1811, and "The sum of the digits of 18117 is `1+8+1+1+7 = 18`. Just as we can separate the number, we can separate this sum into the last digit, 7, and the sum of all but the last digit, `1+8+1+1 = 11`." The algorithm is stated in words, then coded, then traced frame by frame on 738. (*CP3*)
4. **Local state (§2.4).** The desired behaviour is shown before any implementation: "if we begin with $100 in the account, we would like to obtain the following sequence of return values by calling withdraw:" `withdraw(25)` → 75, `withdraw(25)` → 50, `withdraw(60)` → 'Insufficient funds'. Then: "Above, the expression `withdraw(25)`, evaluated twice, yields different values. Thus, this user-defined function is non-pure." (*CP3*)
5. **Memoization (§2.9).** A `count` wrapper measures `fib`'s calls first ("By counting the number of calls to `fib`, we see that the number of calls required grows faster than the Fibonacci numbers themselves."), so the waste is a number before *memoization* is named. (*CP3*)
6. **Joins (§4.3.3).** A second table `temps` is built in full, then the need: "if we wanted to collect data into a table that would allow us to correlate latitude and temperature, we would select rows from the join where the same city is mentioned in each." The full cross product is printed before the `where` clause filters it. (*CP2*)
7. **Partitions (§1.7).** All nine partitions of 6 with parts up to 4 are listed before the recursive idea: "To see why this is true, observe that all the ways of partitioning `n` can be divided into two groups: those that include at least one `m` and those that do not." (*CP3*)

### 1.4 Questions

Almost none: 0.1 per 1000 words, 7 question sentences in 34,000 words of the 3rd edition, zero in 4.2–4.3. Where they occur they open a section as the problem the section solves (the Environments specimen above), or they state a computational question ("How much time is required to evaluate `count_factors`?", "Given `n` initial pebbles and Alice starting, who wins the game?"). Each is answered in the next paragraph. There are no rhetorical questions to the reader, no "Can you guess?", no quiz. The reader is instead told to do something: "Take the time to step through this example, and notice how binding `cube` to the local name `term` ensures that the result `1*1*1 + 2*2*2 + 3*3*3 = 36` is computed correctly." (*CP3* §1.6), "Generate the environment diagram for the call `sum_digits(18117)` …" (*CP3* §1.7), "Interested readers are encouraged to try." (*CP3* §1.7).

### 1.5 Examples, code and output

Code is REPL transcripts (`>>> sum_cubes(100)` with the printed value under it) or definitions, almost always followed by a call and its output. Lead-in counts in a sample of 52 code blocks (§1.7, §2.8, §2.9): the sentence before code ends in a period 42 times, a colon 6 times. The lead-in says what the code does or what it is about to show; it does not say "Here is the code".

Lead-ins (verbatim, *CP3*):

- "This algorithm can be implemented as a recursive function."
- "We can walk through the generator by manually calling `next`:"
- "The version below computes the same partitions lazily."
- "For example, the function `overlap` below counts the pairs of an item in list `a` and an item in list `b` that are equal."
- "We can observe this fact in the following example, in which the call to `print` is delayed until the corresponding item is requested from the `doubled` iterator."
- "To demonstrate, the `make_withdraw` example is repeated below without a `state` list."

Sentences right after code (verbatim, *CP3*): they state what happened and why, using the values in the output.

- "This definition of `sum_digits` is both complete and correct, even though the `sum_digits` function is called within its own body."
- "For this test, no news is good news: `improve_test` returns `None` after its `assert` statement is executed successfully."
- "The generator does not start executing any of the body statements of its generator function until the first time `next` is called on it."
- "Advancing the second iterator does not affect the first."
- "The `partitions_gen` function is both shorter and more efficient."
- "This `UnboundLocalError` appears because `balance` is assigned locally in line 6, and so Python assumes that all references to `balance` must appear in the local frame as well."
- SQL: "The second line is the output, which includes one line per row with columns separated by a vertical bar." (*CP2* §4.3.1)

First words of the sentence after a code block, most common: "We can", "In this", "This …", "The …", "When the", "If we", "By counting", "Unlike the". Examples are reused across a chapter (`fib` appears in 1.7, 2.3, 2.8 and 2.9; the bank account runs through 2.4–2.6; `cities` through all of 4.3).

### 1.6 Term introduction

- *Italic* at the defining use, inside an ordinary sentence: "The body begins with a *base case*, a conditional statement that defines the behavior of the function for the inputs that are simplest to process." "Because they "enclose" information in this way, locally defined functions are often called *closures*." (*CP3*)
- Patterns, counted on the 3rd edition: "is called" 61, "are called" 14, "we say" 9, "the term" 8, "we call" 4. Typical: "If some value has been given a name, we say that the name *binds* to the value." (*CP3* §1.2)
- Often the gloss comes right after the term as an appositive: "*memoization*, a powerful technique for increasing the efficiency of recursive functions that repeat computation" (*CP3* §2.9).
- Bold is used for run-in paragraph labels (above) and, once, for the three "means" of a language. Bold is not used to mark ordinary terms.
- The construct can be named after the example (higher-order functions, closures, mutual recursion) or in the first sentence (iterator, generator, base case). Both occur; see §1.2.

### 1.7 Voice

"We" for the author and reader building things together (12.4 per 1000, up to 25 on 1.6); "you" almost never (1.0); "let us"/"let's" rarely ("Let's return to…", "let us define a function that models…"); no "I". Contractions rare (1.1 per 1000: "don't", "doesn't", "We'll", "that's"). Sentences are long and even: mean 17.9 words, only 4% of 6 words or fewer. Paragraphs are two or three sentences. Humour is dry and rare: "(non-rebellious) Python programmers", "a clever executive conceives of an `AsSeenOnTVAccount`", "For this test, no news is good news". No analogies beyond the programming ones (sending a message to an object; objects as bank accounts).

**Section endings.** A section ends on the last fact of the explanation, on output, or on a forward pointer: "We will revisit this topic when we study the design of interpreters in Chapter 3." "This process continues until the iterator raises a `StopIteration` exception, at which point execution of the `for` statement concludes." "The `filter`, `zip`, and `reversed` functions also return iterators." The only maxim-like ending found in 17 chapters: "Python awards functions full first-class status, and the resulting gain in expressive power is enormous." (end of §1.6, a summary section).

### 1.8 Callouts and asides

No boxes. Asides are a bold run-in paragraph ("**Python Particulars.** Python has an unusual restriction regarding the lookup of names…") or a parenthesis ("(The item at index -2 is the second to last item in a list, and -1 is the last index.)"). Interactive environment diagrams (Python Tutor) sit between paragraphs. One summary table (§2.8, work done by `partitions` vs `partitions_gen`). "**Further reading.**" paragraphs point outside.

### 1.9 What Composing Programs does not do

- No dashes in practice: 8 dash pairs in 34,000 words, each a parenthetical pair ("we can use a list---accessing its length and items---without reasoning about its representation"). No single trailing-dash asides.
- "Not X but Y" does occur (0.6 per 1000), and every instance corrects a reading the reader plausibly holds, with the reason attached: "The `for` keyword above is not part of a `for` statement, but instead part of a list comprehension because it is contained within square brackets." (*CP3* §2.2); "Critically, the inner functions have access to the names in the environment where they are defined (not where they are called)." (*CP3* §1.6). None is decorative.
- No questions to the reader, no suspense, no "Here's the catch".
- No bold "Label:" lists (0).
- No closing maxims, no "In summary", no "Key takeaway".
- No exclamation marks except two ("are essential for the human interpretability of function definitions!").
- Stock emphasis words are rare but not absent: "crucial" ×1, "Critically" ×1, "Crucially" ×1, "it is worth observing" ×1, "powerful" 0.4 per 1000. Our ban on them is stricter than the book and stays (7.9).

---

## 2. BetterExplained (Math 54, Math 110: explanation moves)

### 2.1 Headings (titles)

- e: e is NOT Just a Number · Understanding Exponential Growth · A Closer Look · Money Changes Everything · Diving into Compound Growth · Can We Get Infinite Money? · But what does it all mean? · What about different rates? · What about different times? · The big secret: e merges rate and time. · Example Time! · There's More To Learn
- Imaginary numbers: Really Understanding Negative Numbers · Enter Imaginary Numbers · Visual Understanding of Negative and Complex Numbers · Finding Patterns · Understanding Complex Numbers · A Real Example: Rotations · Complex Numbers Aren't · Epilogue: But they're still strange!
- Linear algebra: What's in a name? · Linear Operations · Organizing Inputs and Operations · Visualizing The Matrix · Fancier Operations · A Non-Vector Example: Stock Market Portfolios · Historical Notes: Solving Simultaneous equations · Terminology, Determinants, and Eigenstuff · Matrices As Inputs · Can We Use Regular Addition, Please? · Onward (in-text bold sub-labels: Trickiness #1: The reading order · Trickiness #2: The numbering)
- Matrix multiplication: Programmer's Intuition: Code is Data is Code · The Matrix Transpose · Putting The Intuition To Use · Appendix: What about the other combinations? · Appendix: Javascript Interpretation · Appendix: ADEPT Method
- Calculus: Math, art, and ideas · Ok bub, what's your great idea? · But calculus is hard! · So what's calculus about? · An Example, Please · A note on examples · A note on rigor (for the math geeks)
- ADEPT: Analogy: What Else Is It Like? · Diagram: Engage That Half Of Your Brain · Example: Let Me Experience The Idea · Plain-English Description: Use Your Own Words · Technical Description: Learn The Formalities · The Mental Checklist · Modifying the Learning Order · The Goal: Explanations That Actually Work · Bonus: BE ADEPT · Appendix: ADEPT Summaries
- Developing intuition: What is a Circle? · A Strategy For Developing Insight · A Real Example: Understanding e · What's the Moral?

**Kind of phrase.** Of 58 headings: 10 questions ("What about different rates?"), 18 "Label: subtitle" pairs ("A Real Example: Rotations", "Appendix: …"; two carry a verdict after the colon: "The big secret: e merges rate and time.", "Programmer's Intuition: Code is Data is Code"), 12 topic nouns ("Linear Operations", "The Matrix Transpose"), 9 gerund phrases ("Finding Patterns", "Modifying the Learning Order"), 6 conversational lines or exclamations ("Example Time!", "An Example, Please", "Onward"), 3 verdict claims ("e is NOT Just a Number", "Money Changes Everything", "Complex Numbers Aren't"). Mixed Title and sentence case. Question headings are the distinctive move: each names the next thing the reader would ask after the previous section, and the section answers it.

### 2.2 How sections open (paraphrased)

1. Article opening, e: the author says the constant always bothered him, quotes the dictionary-style definitions (base of the natural log; the log to base e) and points out that they define each other in a circle. **Move: the reader's own frustration with the standard definition.** Every article read opens this way (imaginary numbers: the two unhelpful standard explanations; linear algebra: what his two courses left him with; calculus: the gap between the beauty and the teaching).
2. "Understanding Exponential Growth": begins with a system that doubles after a fixed time and lists three everyday cases (bacteria splitting, folding noodles, money with a 100% return). **Move: concrete example first.**
3. "Can We Get Infinite Money?": asks what happens with monthly, daily, hourly compounding, then has the reader fill a table of (1 + 1/n)^n. **Move: a question the reader now wants answered, answered by computation.**
4. "Really Understanding Negative Numbers": asks the reader to imagine being a European mathematician in the 1700s who can do 4 − 3 but not 3 − 4. **Move: historical analogy, with the reader placed in it.**
5. "What's in a name?" (linear algebra): glosses the two words of the course title in plain language (algebra as the study of relationships, linear as behaving like a straight line), then a roof that rises 1 foot per 3 feet forward. **Move: plain-English gloss of the term's words, then a picture.**
6. "Linear Operations": asks which operations are linear, guesses multiplication, then shows squaring fails (double the input, quadruple the output) and, surprisingly, that adding 3 fails too. **Move: question, then tests on small numbers, including a counterexample the reader would not expect.**
7. "An Example, Please" (calculus): suppose you know the circumference 2πr and want the area. **Move: a problem the reader wants solved.**
8. "Programmer's Intuition" (matrix multiplication): take a recipe; read as instructions it makes a cake, read as data it can be converted to metric. **Move: analogy first.**

### 2.3 How motivation is created (paraphrased specimens)

1. **e.** Doubling with all growth at the end of the year → zoom in: bacteria really do wait, so nothing changes → but money does not wait: a half-year of interest can itself earn interest → 2.25 with two periods, 2.37 with three (traced coin by coin with colour-named "children" earning on themselves) → the table of (1 + 1/n)^n creeping to 2.718 → only now is e defined, as that limit. Roughly 1,200 words and four pictures before the definition; the definition arrives as the answer to a question the reader was already asking.
2. **Imaginary numbers.** Negatives were once called absurd → they earned their place because they track direction (debt) → x² = 9 reread as a question about which operation, done twice, takes 1 to 9 → the same question for −1 has no answer among scalings and flips → a 90° rotation works → *i* named. The new number is introduced as the answer to a reworded old question.
3. **Linearity.** Roof slope: 10 times as far gives 10 times the rise; 3 + 6 feet gives 1 + 2 feet of rise → the two properties written as F(ax) = aF(x), F(x + y) = F(x) + F(y) → only then the word "linear" as a test.
4. **Matrix.** Wanting to track several inputs and several operations → a list for inputs, a row of coefficients for an operation → several operations as several rows → the grid gets the name "matrix" as shorthand for the diagram the reader already drew.
5. **Area of a disc.** Fill a disc with thin rings → unroll the rings → they form a triangle of base r and height 2πr → area πr² → the general lesson (big things are made of little things) stated after the computation.
6. **ADEPT itself.** The method's order is the motivation recipe: Analogy, Diagram, Example, Plain-English description, and only then the Technical description. The article's own example builds *i* as a rotation, asks the reader what 2 and 4 turns do, has them say it in words, and only then writes i² = −1.

### 2.4 Questions

Heavy: 7.8 per 1000 words, 11% of all sentences. Kinds: the reader's next question, used as a heading or the first line of a section; a test the reader can run (how many quarter turns bring you back to the start; what two of them do); a two-word check-in after a hard passage; rhetorical setups answered in the next line (a run of one-word guesses that the material will be gone, before the decay computation shows it is not). Almost all are answered within one or two sentences; the "try it" ones are answered by the next diagram.

### 2.5 Examples and code

Small round numbers chosen so the pattern is visible: 100% growth, 50% per half-year, 33% per third; 3 feet forward, 1 foot up; portfolios of $1000, $1000, $1000 and $500, $2000, $500; a recipe. Computed results are stated with their units and compared to the previous result (2.25 is better than plain doubling). Code appears only as small tables or matrices in monospace, introduced by a short line naming what it is (an inputs table, an operations table), followed by a short reaction and an interpretation of what each row does. Worked examples at the end ("Example Time!": crystals, interest, radioactive decay) each state the question, the formula line, the number, and a sentence on why the number is right or surprising.

### 2.6 Term introduction

Technical names arrive last, often with a deflating aside: the identity matrix is named only after the reader has built the three one-input rows and merged them; Gauss-Jordan elimination is named in passing as a time-saver for bookkeeping. Quotation marks for everyday glosses of a term. Bold marks whole key sentences (the insight of the section), not terms: across the seven articles, 75 bold spans, most of them full sentences such as the one-line statement of what e is. Italic for emphasis and for the reader's imagined inner voice.

### 2.7 Voice

Most conversational of the four: "we" 28 per 1000, "you" 14, "I" 14, contractions 27, "let's" 3.4 (30 sentence-initial "Let's"), exclamations 2.5, mean sentence 12 words, 22% of sentences 6 words or fewer. One-word interjections after a result, puns, an editor's-note joke. Analogies on almost every page (spreadsheets, Russian dolls, recipes, speed limit, a raft you leave behind after crossing). Sections end with a bold moral sentence, a two-word sign-off, or a pointer to the next article.

### 2.8 Callouts

Summary tables (ADEPT tables: Concept / Analogy / Diagram / Example / Plain-English / Technical). Labelled aside paragraphs. Bold one-sentence insights set as their own paragraph. Contents lists at the top of long articles. Appendix sections for alternative views.

### 2.9 What BetterExplained does not do

- No formal definition first, ever (0 of 7 articles).
- No proof in the textbook sense; the technical statement comes last and is checked on the example.
- No impersonal passive.
- It **does** use things our prose rules ban: spaced em dashes (4 per 1000), verdict headings, one-line exclamations, bold key sentences, first-person anecdotes. Section 7.9 decides which of these we keep.

---

## 3. 3Blue1Brown lesson pages (Math 54, Math 110: geometric picture)

### 3.1 Headings (titles)

- Linear combinations, span, and basis vectors: Choosing Different Basis Vectors · Linear Combinations · Span · Vectors vs Points · Span in 3D · Questions
- Linear transformations and matrices: Transformations Are Functions · What makes a transformation "linear"? · Matrices · Examples (Rotation · Shear · Transformation from a Matrix · Linearly Dependent Columns) · Formal Properties · Conclusion
- The determinant: Scaling Area · Negative determinant · In Three Dimensions (Negative determinants in 3D) · Computation (Two Dimensions · Three Dimensions) · Matrix Multiplication
- Eigenvectors and eigenvalues: An example · 3d rotational axis · Notes on computation (Zero Determinant · Characteristic polynomial · Rotation · Shear · Scaling · Questions) · Working in an eigenbasis (Change of basis · Eigenvector puzzle solution)

**Kind of phrase.** 37 headings (one repeated): 29 (78%) topic nouns or noun phrases ("Span", "Negative determinant", "Working in an eigenbasis"), 1 question ("What makes a transformation 'linear'?"), 1 claim ("Transformations Are Functions"), 6 structural ("An example", "Examples", "Questions" twice, "Conclusion", "Eigenvector puzzle solution"). Mostly sentence case. Each lesson page starts with a one-line subtitle and an epigraph quotation.

### 3.2 How sections open (paraphrased)

1. Span lesson: recalls the previous chapter (coordinates go back and forth with arrows), then proposes reading each coordinate as a scalar that stretches a basis vector, using the pair (3, −2). **Move: recap, then a new way to look at the same concrete vector.**
2. "Choosing Different Basis Vectors": take one vector up and to the right and one down and to the right; asks which vectors you can reach by scaling and adding. **Move: concrete setup plus a question the reader can try.**
3. "Linear Combinations": names what the reader was just doing (scaling two vectors and adding them). **Move: name after the act.**
4. "What makes a transformation 'linear'?": states the visual test (lines stay lines, origin stays put) and shows a transformation that fails it because lines curve. **Move: definition by picture, with a non-example.**
5. "Matrices": asks how you would describe such a transformation to a computer that must take a vector's coordinates and return where it lands. **Move: a practical problem.**
6. "Scaling Area": proposes measuring how much a transformation stretches areas, then does it for the diagonal matrix with 3 and 2 (the unit square becomes a 3 × 2 rectangle). **Move: goal, then smallest concrete case.**
7. "An example" (eigenvectors): take the matrix with columns (3, 0) and (1, 2); watch each vector's span; most vectors leave it. **Move: concrete transformation, watch what happens.**
8. "Negative determinant": admits that what was said so far is not quite right, because determinants can be negative, and asks what negative area could mean. **Move: correction of a simplification plus a question.**

### 3.3 How motivation is created (paraphrased specimens)

1. **Eigenvectors.** One specific matrix → follow every vector and its span → most vectors leave their line → two families stay on their line and are only stretched (by 3 and by 2) → only then the words *eigenvector* and *eigenvalue*, in quotation marks, defined as exactly what the reader just watched. About 350 words between the matrix and the name.
2. **Why care.** Immediately after naming: a 3D rotation; an eigenvector of it is the axis of rotation, and the eigenvalue must be 1. The use comes before any computation.
3. **det(A − λI) = 0.** Rewrite λv as (λI)v so both sides are matrix-vector products → subtract → a nonzero v sent to 0 means space is squished → squished means determinant 0 → turn λ like a knob until the determinant hits zero (λ = 1 for the matrix with rows 2 2 / 1 3). Each step is one sentence with its reason; then the reader is told to pause and check the chain.
4. **Determinant.** Watch one unit square under a transformation; every grid square scales the same way; any blob is approximated by grid squares → so one number describes area scaling → name: determinant. The computation formula is postponed and openly ranked less important than the meaning.
5. **Matrix columns.** How to tell a computer where any vector lands → only record where î and ĵ land → every vector follows by linearity → package the two landing spots as the columns of a 2 × 2 grid → "matrix".
6. **Span.** Turn two knobs (the scalars) and follow the tip of the sum; in 2D the tip covers the plane unless the vectors line up; in 3D two vectors trace a flat sheet → name: span; then *linearly dependent* for a redundant vector, defined as one whose removal leaves the span the same.

### 3.4 Questions

3.0 per 1000 words in prose, plus an embedded quiz. Three kinds: (a) the reader's next question as a section opener (what the determinant should mean in three dimensions), answered in the next sentences; (b) explicit instructions to stop and think, or to picture the transformation, before the answer is shown; (c) bold multiple-choice questions mid-lesson and in a closing "Questions" section, with four options and the answer hidden behind a reveal. Quiz numbers are fresh (not the lesson's example), so they test the idea, not recall.

### 3.5 Examples and computations

Specific small matrices throughout (diagonal 3 and 2, the shear with columns (1, 0) and (1, 1), the 90° rotation), each with a picture of the grid before and after. Display math is introduced by a sentence that says what the equation expresses, and followed by a sentence that reads it in words (Av = λv read as: v is an eigenvector of A, staying on its own line). Edge cases get their own subsections: rotation (no real eigenvalues; the polynomial λ² + 1 has only imaginary roots), shear (one eigenvalue, one line of eigenvectors), scaling by 2 (one eigenvalue, every vector an eigenvector).

### 3.6 Term introduction

Pattern: a noun phrase describing the thing just watched, then "is called" or "are called" and the term in **double quotation marks**, not bold or italic. The area-scaling factor is named determinant this way, and the vectors that stay on their line are named eigenvectors this way. Counts: "the term" 5, "called a" 5, "is called" 3, "are called" 2. Italic is used three times for a term being contrasted (transformation glossed as another word for function; *linear*). A more technical definition (of basis) is promised for later in the lesson and delivered as a closing question asking why the formal definition matches the picture.

### 3.7 Voice

"You" is the main pronoun (18 per 1000; the reader watches, imagines, turns the knob), "we" 9, "I" 3.6 (the narrator's opinions: computations are not the essence, the meaning is), contractions 12, exclamations 1. Long sentences (mean 19, 90th percentile 35) separated by figures, so paragraphs are short (60% one sentence; 1.6 sentences per paragraph). Vocabulary is physical: stretch, squish, smoosh, knocked off, lands, sweeps. Sections end with a pause instruction, a quiz, or a pointer to the next chapter; lessons end with a short "Conclusion" or "Questions" and links to the previous and next lessons.

### 3.8 Callouts

Epigraph quote at the top of each lesson. Figure captions that state the configuration in a few words (the scaling factor, the eigenvalue shown). Embedded quizzes. Video embeds. No warning boxes.

### 3.9 What 3Blue1Brown does not do

- Dashes: effectively none (the only one is in an epigraph attribution).
- No bold labels in prose (0); bold only for quiz questions.
- No term before its picture: in all four lessons the name comes after the phenomenon.
- "Not X but Y": 2 in 9,400 words, both contrasting with the reader's prior view (matrices as grids of numbers versus as transformations).
- No proof environment; formal properties appear after the picture and are justified by it.

---

## 4. Stat 20 notes

### 4.1 Headings

Page titles: Understanding the World with Data · Summarizing Categorical Data · Summarizing Numerical Data · Conditioning · Summarizing Numerical Associations · Intro to Probability · Confidence Intervals · Bootstrapping · Hypothesis Testing · Defining Causality · Randomized Experiments · The Method of Least Squares. (Unit titles: Questions and Data · Summarization · Generalization · Causation · Prediction.)

Section headings, verbatim:

- Summarizing Categorical Data: Contingency tables · From Counts to Proportions · Identifying an association · Summary
- Summarizing Numerical Data: Constructing Graphical Summaries (Histograms · Density plots · Violin plots) · Describing Distributions · Constructing Numerical Summaries (Measures of Center · Measures of Spread: Range · Variance · Standard Deviation · IQR (Interquartile Range) · Mean Absolute Deviation (MAD)) · Summary
- Conditioning (F25): Filtering (Comparison Operators · Logical Operators · Taxonomy of Data: Logicals) · Missing Data · Data Pipelines (Example 2) · Groupwise Operations Revisited… · Summary
- Summarizing Numerical Associations: The Correlation Coefficient (Example: Poverty and Graduation rate · Properties of r) · The Simple Linear Model (The Least Squares Line · Example (cont'd): Poverty and Graduation rate · Residuals) · Summary
- Intro to Probability: De Méré's Paradox · Basics (Example: Tossing a fair coin · Example: Tossing a fair six-sided die) · Axioms of probability (An example using the axioms and our favorite birds (penguins, not shoebills)) · Some Examples (1. Tossing a fair coin · 2. A box of tickets) · Venn Diagrams · The Box Model (A box of tickets · With or without replacement? · Setting up a box model: examples: Example 1: Tossing a fair coin and counting the number of heads · Example 2: Rolling a fair die and summing the spots · Example 3: Betting on red in roulette · Example 4: Antarctic penguins · Example 5: Weighing a donkey in the Kenyan countryside) · Summary
- Confidence Intervals: A Simple Random Sample (Restaurants in San Francisco · The Population Distribution · The Empirical Distribution · The Sampling Distribution · Putting the Three Panels Together) · Inference for a Population Average (Standard Error · Confidence Intervals: The Normal Distribution · Normal Confidence Intervals · Confidence not Probability) · Inference for a Population Proportion · Summary
- Bootstrapping: The Bootstrap (Example 1: Food Safety Scores · Example 2: Adelie Penguins' Body Mass) · Which method when · Confidence, Precision, and Sample Size · Summary
- Hypothesis Testing: Example: The United States vs Kristen Gilbert (The Data · The role of random chance) · Elements of a Hypothesis Test · What a p-value is not · One test, many variations · Summary
- Defining Causality (F25): The Conditional Counterfactual · The Challenge of Causation · From individual-level claims to group-level claims · Correlation and Causation: the history of Smoking and Cancer · Summary
- Randomized Experiments (F25): Principles of Experimental Design (Control · Random Assignment · Replication · Blinding) · Using additional variables in experimental design (Covariates · Covariate balance · Evaluating covariate balance across an experiment) · Summary
- The Method of Least Squares (F25): Welcome to Unit IV: Prediction · Key Concepts in Prediction · Linear Regression (The Method of Least Squares · Algorithmic Methods) · Summary

**Kind of phrase.** Topic nouns dominate (about 70%: "Contingency tables", "Standard Error", "The Bootstrap"); "Example: <named data set or case>" about 15% ("Example 1: Food Safety Scores", "Example: The United States vs Kristen Gilbert"); a few gerund phrases ("Constructing Numerical Summaries", "Identifying an association"); four short contrast or misconception headings ("What a p-value is not", "Confidence not Probability", "Which method when", "With or without replacement?"); every page ends with "Summary" (and "Footnotes"). Capitalization is inconsistent (Title Case and sentence case on the same page).

### 4.2 How sections open (verbatim, *S20*)

1. Data first. Summarizing Categorical Data: "When Dr. Gorman collected data near Palmer Station, Antarctica, she recorded a total of eight variables on 333 penguins, 10 rows of which are presented here in a data frame." (table follows)
2. The reader's difficulty. Contingency tables: "If I asked you to look at this data frame and describe what these two variables show, that's a surprisingly difficult task! The raw data frame has simply too much information to process at a glance. To make it easier, we need to consolidate all of that information into a few numerical summaries."
3. Familiar non-statistical example. Summarizing Numerical Data opens with four one-line summaries of *Hamlet*, then: "You may recognize each of these as summaries of the play, "Hamlet". None of these are wrong, per se, but they do focus on very different aspects of the work. **Summarizing always involves omitting things.**"
4. A question the reader answers. Summarizing Numerical Associations: "Which of the following plots do you think shows the *true* relationship between the high school graduation rate and the poverty rate among the 50 US states? (One plot has real data, the other is fake)."
5. A story. De Méré's Paradox: "Seventeenth century French gamblers would bet on anything. In particular, they would bet on a fair six-sided die landing on 6 *at least once* in four rolls."
6. Analogy. Density plots: "Imagine that you build a histogram, then lay a cooked piece of spaghetti over the top of it. The curve created by the pasta is a form of a density plot."
7. A question about meaning. Defining Causality (F25): "What exactly does it mean to say that "A causes B"?" followed by two everyday claims (aspirin and a headache; a Berkeley degree and a good job).
8. Questions the previous tool cannot answer. Bootstrapping: "But what happens when you're looking at a statistic that cannot be cast as a sum of random variables? What if your sample size is not large? How else can you approximate the sampling distribution of a statistic?" then "That tool is the bootstrap."
9. A hypothetical. The role of random chance: "Suppose for a moment that the occurrence of deaths at the hospital had nothing to do with Gilbert being on shift."
10. Definition first (also common for sub-sections): Standard Deviation: "This is just the square root of the variance."

### 4.3 How motivation is created

1. **Summaries.** Hamlet summaries → summarizing omits things → the penguin bill lengths → "desiderata" box listing what a good graphic should do → histogram, density plot, violin plot each judged against the desiderata.
2. **Correlation.** The real-or-fake scatter plot guess → "Roughly speaking, the "correlation coefficient" answers the question: **"how much do these variables move together ?"**" → everyday positive and negative examples (height and weight; age and eyesight) → the number from −1 to 1 → the formula, in an optional box.
3. **Hypothesis test.** The Kristen Gilbert case told as a story (nurse, code blue alarms, deaths on her shifts) → the data plot → "Could there be an alternative explanation for the trend found in this data?" → the hypothetical world where Gilbert has no effect → shuffling → only then "Elements of a Hypothesis Test" names the null hypothesis, test statistic, null distribution and p-value. The case takes about 900 words before the first term.
4. **Bootstrap.** Recap of the normal-approximation interval → three questions it cannot answer → the observation that a representative sample stands in for the population → algorithm box → a five-penguin toy picture → two real examples.
5. **Causation.** Everyday causal sentences → the firing-squad puzzle (who caused the death?) for the reader's own intuition → Thucydides' tsunami passage → Hume → only then the definition box for *counterfactual* and *cause*.
6. **Confidence.** "How many of these 100 confidence intervals do you think will include the population mean? Let's simulate it!" The reader predicts, the simulation answers, and the heading "Confidence not Probability" names what was shown.

### 4.4 Questions

3.4 per 1000 words (6.5% of sentences), plus collapsible "Check your answer" and "Show answer" blocks and an "Ask yourself" callout. Kinds: a question the section answers ("How can we find a confidence interval for the coefficient of flipper length?" → next line: "Let's return to the box model and the associated thought-experiment."); prediction before simulation (above); a guess about data (real or fake plot); practice questions inside the notes with hidden answers ("Using the conditional counterfactual definition, what would you need to know to determine if the aspirin caused the headache to improve?" → Check your answer → "You would need to know that if they hadn't taken an aspirin, that their headache didn't get better."). Rhetorical questions answered in the next sentence are common ("Why the square?").

### 4.5 Examples, code and output

R code is shown with its output; data sets recur across the semester (Palmer penguins, San Francisco restaurant scores, the class survey). Lead-ins state what the code will do; the sentence after the output interprets the number in the context of the data.

- Lead-in: "Let's set up a filter to return only the little brown bat." After: "Here `name == "Little brown bat"` is the condition that must be met by any row in the data set to be retained." (*S20* Conditioning, F25)
- Lead-in: "Since it is a data frame, we can use the `summarize()` function to calculate our summary statistic." After: "The value of -0.747 tells us that the linear association between these variables is negative and reasonably strong." (*S20* Associations)
- After: "This residual tells us that California is actually a bit of an underachiever." (*S20* Associations)
- After an interval: "If we compare this confidence interval to the one we created using the normal curve, it matches exactly (when rounded to the nearest tenths place). This is because we're in a setting where the sample size is large enough for the sample to be a good stand-in for the population (so the bootstrap is accurate) and also large enough for the Central Limit Theorem to kick in (so the normal approximation is also accurate)." (*S20* Bootstrapping)
- After an interval: "While the confidence interval is quite wide, running from 8.04 to 26.82, it does not contain 0. This implies that information about the flipper length is a reasonable addition to the model for body mass." (*S20* Bootstrapping)

Toy versions come before real ones: a five-penguin bootstrap diagram, then 100 restaurants; an 11-number vector (8, 11, 7, 7, 8, 11, 9, 6, 10, 7, 9) for measures of spread before the penguins.

### 4.6 Term introduction

Two devices. In running text, *italic* at first use with "is called", "we call", "is known as": "That gap between expectation and reality is called a *residual*." "The process of generalizing from a statistic of a sample to a parameter of a population is known as *statistical inference*." (*S20*). For core terms, a definition box: the term in bold on its own line, then a one- or two-sentence definition, sometimes an example: "**Cause** We say "A causes B" if, in a world where A didn't happen, B no longer happens." "**Residual** … The difference between the observed and predicted value…". Algorithms get the same box ("**The Bootstrap Algorithm**", numbered steps). The box comes after the motivating example in most pages (causation, residual, association) and before it in the vocabulary-heavy probability page.

### 4.7 Voice

"We" 20 per 1000 (instructors and students analysing together), "you" 9, sentence-initial "Let's" about 1 per 1000 ("Let's simulate it!", "Let's return to…", "Let's practice creating boxes…"), contractions 8, occasional first person singular from the author ("If I asked you…"), mild jokes ("our favorite birds (penguins, not shoebills)", "A summary of a summaries… this better be brief!", an emoji after a correct guess). Mean sentence 17.5 words. Analogies drawn from daily life (spaghetti over a histogram, Google Maps routes for potential outcomes, the forest and the trees for binwidth).

**Endings.** Each page ends with a "Summary" section that restates the page in prose or bullets and often adds cautions that are new (the bootstrap summary lists four ways the bootstrap fails), then "Continue on to the tutorial ⮕". Sub-sections end on an interpretation of the last number or a transition question ("Could there be an alternative explanation for the trend found in this data?").

### 4.8 Callouts

Counted on the Fall 2026 pages: "def" boxes (14: term + definition), "This page covers…" collapsed overview (9; a list of the page's topics), "Desiderata" boxes (7; what a good statistic or plot should do), optional "Note" boxes ("Help me understand this formula? (Optional)", "Proof in code (Optional)", "Why the square? (Optional but hopefully interesting read…)"), one "Key Takeaway", one "WARNING!!" (A is an event, P(A) is a number), "Code along" tips, "Ask yourself" questions, margin notes for notation ("A note on notation: it's common to use p̂ ("p hat") to indicate…") and footnotes for tangents and citations.

### 4.9 What the Stat 20 notes do not do

- Dashes: rare (0.4 per 1000; a few spaced hyphens and two em dashes in 32,000 words).
- Bold "Label:" lists: 11 in 32,000 words, almost all on the newest pages; the older notes use def boxes instead.
- "Not X but Y": 0.25 per 1000, plain contrasts ("not identical to yours, but it would still resemble the population distribution").
- No suspense: the case study tells what happened, then asks the statistical question.
- Misconceptions are named and marked, then corrected: "The p-value is the probability that the null hypothesis is true (FALSE!)" (*S20* Hypothesis Testing), then why, with the picture of the tail area.

---

## 5. How CS 61A and Stat 20 title and structure review material

### 5.1 CS 61A (fa26)

- **Lecture titles** (topic nouns, one or two words): Functions · Control · Higher-Order Functions · Environments · Abstraction · Function Examples · Recursion · Tree Recursion · Sequences · Containers · Objects · Linked Lists · Trees · Problem Solving · Mutation · Classes · Attributes · Inheritance · Iterators · Generators · Efficiency · Object Examples · Functional Programming · Algebraic Data Types · Immutable Data · Interpreters · Browsers · Applications · SQL · Tables · Aggregation · Databases · Search. Review lectures: "Midterm 1 Review", "Midterm 2 Review", "Midterm 3 Review".
- **Discussion worksheets**: H2 sections are topic nouns ("While and If", "Environment Diagrams", "Higher-Order Functions", "Recursion", "Tree Recursion", "Tree Recursion with Lists", "Generators", "Recursive Generators", "Select Statements", "Joins", "Object-Oriented Programming") plus fixed ones ("Getting Started", "Optional: Exam Practice", "Exam Practice", "Tree Recursion on Exams"). Problems are "Q<n>: <Title>" where the title is the function or table being written, often a pun: "Q1: Insect Combinatorics", "Q2: Max Product", "Q3: Sum Fun", "Q3: Yield Paths", "Q4: Stair Ways", "Q1: Big Fib", "Q1: Late Night Snack", "Q2: Double Pizza", "Q3: Make Keeper", "Q5: Match Maker".
- **Section opening in a worksheet**: a one-line definition in bold-label form ("**Definition**: Tree recursive functions are functions that call themselves more than once."), then a short how-to ("A `SELECT` statement describes an output table based on input rows. To write one: …"), then worked mini-examples from earlier material ("In `fib` from Section 1.7 of the textbook, the recursive case is to add together the previous two Fibonacci numbers.").
- **Hints** are collapsible and phrased as questions or a sentence to complete: "From any square, what are the insect's only two possible next moves? … If you knew the number of paths from each of those two squares, how would you get the number of paths from the current square?"; "Now try to complete this sentence together: "The recursive case is to choose the larger of ___ and ___.""
- **Solutions** (sol-disc04): the recursive idea in one sentence of words first ("The recursive case is that there are paths from the square to the right through an (m, n-1) grid and paths from the square above through an (m-1, n) grid."), then the base case and why, then "key ideas in translating this into code" as short bullets, then the code. A generator solution (sol-disc07) is one sentence that explains the count: "The first value of `t` is consumed by `next(t)` before the `for` statement, so the `for` statement iterates over only the remaining `n-1` values, yielding once for each."
- **Study guides** (two-page reference sheets). Final: Gleam · Higher Order Functions · Let & Blocks · Case Expressions · Lists · List Examples · Results · Dicts · Algebraic Data Types · Tail Recursion · Tuples · Type Aliases · Interpreters · Browsers & Web Applications · Animator Project: the Evaluator · Expressions · Values · Environments: Env, Bindings, GlobalFrame · SQL Tables & Databases · Writing SELECT Statements · SELECT & JOIN · Arithmetic, ORDER BY, and LIMIT · Strings · Groups: GROUP BY & HAVING. Midterm 3: Trees · List Mutation · Mutation and Box-and-Pointer Diagrams · Dictionary Mutation · Copies and Tuples · Iterators & Iterables · Lazy Evaluation · Generators · Python Object System · Inheritance · Memoization. Midterm 2: Lists · Iteration: for Statements · Ranges · Dictionaries · List & Dictionary Comprehensions · Tuples · Recursion · Tree Recursion · Linked Lists · Error Types. Midterm 1: Pure Functions · Non-Pure Functions · Execution rule for … statements · Evaluation rule for call expressions · Higher-order functions · environment-diagram labels. All topic nouns; rules are stated as "Evaluation rule for and expressions:" followed by the rule.
- **Exam-prep worksheets** are past-exam problems with a reference page ("SQL Reference", "Animator Evaluator Reference") and problems titled "Q<n> <Pun Title> (points)": "Q1 Room Service", "Q3 Students in SQL", "Q6 Cheap Donuts", "Q2 Count the Calls", "Q3 Code as Data", "Q4 Case Counter", "Q6 Scope It Out"; with "Adapted from: Spring 2025 - Final 8 | Level: Regular". Older exams: "What Would Python Display?", "Do You Yield?", "The Tree of L-I-F-E". Solutions in exam prep are the filled answers only.

### 5.2 Stat 20 (Fall 2026)

- Review is organized by **content block** ("Content: Weeks 9-12") and delivered as quizzes, worksheet packets, past finals with keys ("Past Exam 1 / Key 1"), and "Extras" pages.
- Extras titles are the confusable pair or the topic: "Mutually Exclusive vs. Independent", "EV, Var, SD", "Box Models", "Reading CDFs", "Distributions, Parameters, Probabilities", "Types of claims", "Intro to Probability", "Coding Probability", "Prediction extra practice", "Causation extra practice".
- Structure: a **"Quick refresher"** block (the definitions and rules, each with its check: "**Independent:** knowing whether A happened doesn't change the chance of B. Check: does P(A ∩ B) = P(A) × P(B)?") then the trap stated in one line ("These sound similar, but they're nearly opposites."), then **"Question 1 … Question 11"**, each a short scenario with numbered sub-questions and a collapsible **"Show answer"**. Sections inside a page are topic nouns ("Expected value, variance, and SD", "Shift and scale", "Sums and averages").
- Answer form: verdict first in bold, then the reason with the numbers (*S20* extras): "**Yes.** Barnaby only says one phrase per visit, so he can't say both. P(A ∩ B) = 0." "**No.** P(A) = 3/6 and P(B) = 3/6, so P(A) × P(B) = 1/4. But A ∩ B = {4, 6}, so P(A ∩ B) = 2/6 = 1/3. Since 1/3 ≠ 1/4, they're dependent…". A surprising answer gets a longer explanation with "the fast way" and "the longer, but clearer way" (Question 4).

---

## 6. Side-by-side summary

| | Composing Programs | BetterExplained | 3Blue1Brown | Stat 20 notes |
|---|---|---|---|---|
| Headings | Topic nouns, "Example: X", Title Case; never questions or verdicts | Questions, "Label: subtitle", playful lines, some verdicts | Topic nouns, sentence case; one question | Topic nouns, "Example: <case>", a few misconception headings, "Summary" |
| Typical opening | Definition (57%) or problem/gap (16%) or example (12%) | Reader's frustration, then a concrete case | Recap + concrete object, or a question | Data set, story, or question |
| Term arrives | Either first or after example; *italic* | Last, as the technical name of what was built | After the picture, in "quotes" | After example, in a bold definition box or *italic* |
| Main pronoun | we (12) | we (28), you (14), I (14) | you (18) | we (20), you (9) |
| Questions | ~0 | constant (11% of sentences) | regular + quizzes | regular + hidden answers |
| Sentence length | 18, even | 12, many fragments | 19, long + figures | 17.5 |
| Contractions | rare | constant | common | moderate |
| Dashes | ~0 | 4/1000 | ~0 | ~0 |
| Boxes | none (bold run-in paragraphs) | summary tables, bold insights | epigraph, quizzes | def, desiderata, optional, warning, margin |
| Section end | last fact / output / forward pointer | bold moral or sign-off | pause, quiz, next lesson | interpretation; page "Summary" |

---

## 7. Rules for our handouts

Each rule is checkable. "Ours, bad" lines are written for our material in the shape our drafts take; "reference-style" lines are written the way the governing reference would write them.

### 7.1 Which reference governs which course

| Course | Prose voice and structure | Explanation moves | Review structure |
|---|---|---|---|
| CS 61A | Composing Programs (3rd ed.) | CP's example-pattern-name sequence; CS 61A discussion how-tos | cs61a.org study guides, discussions, exam prep |
| Stat 20 | Stat 20 notes | Stat 20 notes (data/story first, def boxes, prediction-then-simulation) | Stat 20 extras ("Quick refresher", "Question N", verdict-first answers) |
| Math 54 | 3Blue1Brown voice (you + we, long sentences, physical verbs) | BetterExplained ADEPT order and question headings; 3B1B picture-before-name | 3B1B "Questions" sections; Stat 20-style verdict-first answers for true/false |
| Math 110 | 3Blue1Brown voice, with full proofs in the house proof format (Evan Chen layout) | 3B1B edge-case subsections (rotation, shear, scaling); BE plain-English gloss before the technical statement | as Math 54 |

When a course's reference is silent on something (CP has no review handouts; 3B1B has no proofs), use the next reference in the row, then the house standards.

### 7.2 Headings

**R-H1. A heading is a topic noun phrase naming what the section holds** (CP 85%, 3B1B 78%, Stat 20 about 70%). Allowed extra forms: "Example: <named instance>" (CP, Stat 20); a gerund naming an activity the reader does ("Measuring efficiency", "Reading a CDF"); in Math 54/110 only, a question heading when the section answers exactly that question (BetterExplained), at most one heading in four. Never a clause with a verb stating the conclusion, never a colon-and-clause.

- Ours, bad: "Generators run only when pulled" · "Pattern names bind; guards compare" · "What the cache key must contain" · "Build the answer from a smaller input"
- Reference-style: "Generators and yield statements" · "Case expressions" (sub-heading "Patterns and guards") · "Memoization" · "The anatomy of recursive functions"

**R-H2. Use the reference's own name for the topic.** CS 61A: the CP section or subsection title, else the cs61a.org lecture or study-guide title. Stat 20: the notes' section title. Math: the standard term ("Span", "Negative determinant", "Working in an eigenbasis"). Capitalization follows the handout standard (sentence case); the wording follows the reference.

- Ours, bad: "Which frame a name comes from" · "The order a SELECT runs in"
- Reference-style: "Lexical scope" · "Writing select statements" (cs61a study guide: "Writing SELECT Statements")

**R-H3. Problems in review material get CS 61A-style names**: the function, table or scenario, a short noun phrase, a pun allowed. "Q4: Max Product", "Q2: Count the Calls". Not a description of the trap.

- Ours, bad: "P4. Calls, hits, and comparisons" · "P1. A shared box"
- Reference-style: "P4. Count the Calls" · "P1. Make Withdraw"

**R-H4. Stat 20 review pages follow the extras: a "Quick refresher" block, then "Question 1", "Question 2", …, each with a scenario and numbered parts.** Page or section titles name the topic or the confusable pair ("Mutually exclusive vs. independent", "Shift and scale").

**R-H5. Recommended heading list for the CS 61A final review** (wording from Composing Programs and cs61a.org; numbering is ours):

1. **Environments** (lecture 5; CP 1.3)
   1. Call expressions (CP 1.2)
   2. Calling user-defined functions (CP 1.3)
   3. Lexical scope (CP 1.6)
   4. Local state (CP 2.4; the `nonlocal`/list-in-parent-frame cases)
2. **Higher-order functions** (CP 1.6)
   1. Functions as arguments
   2. Functions as returned values
   3. Lambda expressions
   4. Currying and function decorators (only if on the final's scope)
3. **Recursion** (CP 1.7)
   1. The anatomy of recursive functions
   2. Mutual recursion
   3. Tree recursion
   4. Example: partitions
4. **Efficiency** (CP 2.9 and appendix)
   1. Measuring efficiency (counting calls)
   2. Memoization
   3. Orders of growth
5. **Mutation** (lecture 18; CP 2.4)
   1. List mutation (study guide)
   2. Dictionary mutation (study guide)
   3. Sharing and identity (CP bold label "Sharing and Identity."; box-and-pointer diagrams)
6. **Iterators and generators** (lectures 22–23; CP 2.8 "Lazy Evaluation")
   1. Iterators
   2. Iterables
   3. Built-in iterators
   4. Generators and yield statements
   5. Recursive generators
7. **Object-oriented programming** (CP 2.5)
   1. Defining classes
   2. Class attributes
   3. Inheritance
   4. Special methods (CP 2.7: `__str__`, `__repr__`)
8. **Linked lists and trees** (lectures 14–15; CP 2.3)
   1. Linked lists
   2. Trees
   3. Tree-recursive functions
9. **Gleam** (CP 3.2 "Functional Programming"; final study guide)
   1. Let and blocks
   2. Case expressions
   3. Lists
   4. Results
   5. Algebraic data types
   6. Tail recursion
10. **Interpreters** (lecture 30; CP 3.1; exam prep "Animator Evaluator Reference")
    1. Expressions
    2. Values
    3. Environments
    4. Evaluation
11. **Browsers and web applications** (lectures 32–33; study guide "Browsers & Web Applications")
12. **SQL** (lectures 34–37; CP 4.3 "Declarative Programming")
    1. Tables
    2. Select statements
    3. Joins
    4. Aggregation and grouping
13. (No problem-solving or decision-map section: Aaron, 2026-12-11, "just give me the review content".)
14. **Exercises**, then **Hints** (problems named per R-H3)

**R-H6. Weekly handouts**: section headings = the textbook sections the week covers, in the textbook's order, with its names; one "Example: …" subsection per named worked example. Stat 20 weekly handouts may end each topic with a closing section only if it adds facts (cautions, failure cases), titled by those facts ("When the bootstrap fails"), never a bare "Summary" that restates (house rule on filler sections overrides the Stat 20 habit; see 7.9).

**No locked formats, in any course (Aaron, 2026-12-11: "i dont want ANYTHING to be constrained to a specific, or even a finite number of locked formats"). Write each Motivation box, section opening, example and solution in the form its own content needs. The rules here and in the reference dossier describe what good writing does and what to avoid; they are not templates or a menu of shapes to rotate through.**

### 7.3 Openings and motivation

**Aaron's ruling (2026-12-11) on the Motivation box:** The box answers "why does this exist?": the intuition and the reason the idea was created. Research where the idea came from (who introduced it and what problem they were trying to solve) and use that history when it gives the clearest reason; check each historical fact against a reliable source before stating it, and do not force history into every box (Aaron, 2026-12-11). A Motivation box boils the section down to its barebones idea in plain words, so that a student who knows the earlier material can follow it before reading the section (Aaron, 2026-12-11). Simplify in the context of the material, not below it: the box may use the terms, results and theorems the reader already knows (name them; in math, short familiar notation is fine), but it leaves out implementation details, code identifiers such as method names, computations, and the new terms the section is about to define. Example: "Some recursive functions solve the same small problem over and over. If we save each answer the first time, we never have to compute it again." A Motivation box (`qbox`) is one to three plain sentences saying what we want to be able to do and why we need something new for it (Aaron, 2026-12-11). Example for environment diagrams: "We want some way to represent what Python is actually doing on the inside, so that we can map out the process of a program step by step." Example for memoization: "Tree-recursive functions such as `fib` compute the same values over and over. We want a way to remember results we have already computed, so each one is computed only once." It names the need, not the answer; it holds no code, no worked numbers and no puzzle. The reason given is the real one: what the idea lets us do, with its main uses named, taken from how the governing reference motivates it (3Blue1Brown's "why care" passages, Composing Programs' opening problems, the Stat 20 notes' questions). Example for eigenvectors, following 3Blue1Brown: "The columns of a matrix A tell us where the standard basis vectors land, but that description depends on the coordinates we happened to choose. We want the directions that A only stretches, where it acts like multiplication by a single number: they describe what A does without reference to coordinates, they give the axis of a rotation in space, and they turn a power such as A^100 into the 100th power of a number." The example, the code and the measurements come right after it in the section, and the section links back to it with `\qlink` where the new idea meets the need. The R-M1 moves below describe how the section continues after the box.

**R-M1. Open a section the way the governing reference opens that kind of section.**
- CS 61A, a new abstraction (higher-order functions, closures, recursion, memoization, generators, joins): a small program the reader already understands, shown with its output, then the second or third instance or the limit it hits, then one sentence naming the shared pattern or limit, then the construct. 60–250 words before the name.
- CS 61A, a mechanism (iterators, dot expressions, `GROUP BY`): define it in the first sentence and show code within three sentences. Definition-first is normal Composing Programs style (29 of 51 openings).
- Stat 20: a data set, a short real case, or a question the reader answers before reading on. Name the term after it, in a definition box.
- Math 54/110: a specific small matrix or vector, the thing to watch, what most vectors do and what a few special ones do, then the name. Follow with one sentence on why the object is worth having (3B1B: the rotation axis) before any computation.

- CS 61A, ours, bad: "Memoization stores results so that repeated calls are fast. This is the key idea behind efficient tree recursion."
- CS 61A, reference-style: "Calling `fib(5)` makes 15 calls to `fib`, even though only six different arguments, 0 through 5, ever appear. The calls `fib(3)` and `fib(2)` are each computed more than once, once on each branch that needs them. A *memoized* function stores the return value for every argument it has already received, so a second call with the same argument returns the stored value instead of recomputing it."
- Stat 20, ours, bad: "The bootstrap is a resampling method that approximates the sampling distribution. It is essential when the CLT does not apply."
- Stat 20, reference-style: "The normal curve gave us an interval for a mean because a mean is a sum of random variables. But the median of 25 restaurant scores is not a sum, and 25 is not a large sample. How else can we approximate the sampling distribution of a statistic?" (then the definition box **The Bootstrap Algorithm**)
- Math 54, ours, bad: "Definition. A nonzero vector v is an eigenvector of A if Av = λv for some scalar λ."
- Math 54, reference-style: "Take the matrix with columns (2, 0) and (1, 3). It sends (1, 0) to (2, 0): twice itself, still on the x-axis. It sends (1, 1) to (3, 3): three times itself, still on its own line. Most other vectors leave their line; (0, 1) goes to (1, 3). The vectors that stay on their own line are called *eigenvectors*, and the factor they are stretched by (2 or 3 here) is the *eigenvalue*." (then the formal statement Av = λv)

**R-M2. A motivating problem states facts; it does not tease.** Composing Programs states the question plainly ("What if a formal parameter has the same name as a built-in function?"), Stat 20 tells the case and then asks. Neither withholds a fact the reader could be told.

- Ours, bad: "Two lines appear on the screen, and one of them comes from inside the call. Which line comes first?"
- Reference-style: "The last line calls `print` on `add_one(3) * 2`, and `add_one` itself calls `print`. Python must evaluate the operand `add_one(3) * 2` before it can call the outer `print`, so the call to `add_one` prints `3` first, then the outer `print` displays `8`."

**R-M3. Correct an earlier simplification in the open, the way CP and 3B1B do** ("Originally, we stated that … In fact, …"; the determinant lesson admits its first account was incomplete). Do not pretend the earlier statement was complete.

- Ours, bad: "Functions can contain more than a return statement."
- Reference-style: "So far every function body was a single `return` statement. In fact, a body can be any sequence of statements, run in the new local frame one after another."

### 7.4 Questions

**R-Q1. Question rate by course.** CS 61A: at most one question per section in the prose, and only as the problem the section answers (CP: 0.1 per 1000 words). Stat 20: 2.5–5 per 1000, including a prediction before each simulation and at least one "check your answer" question per major section with the answer in the hints or solutions. Math 54/110: 3–8 per 1000, as the reader's next question (heading or first line) and as pause points; a short "Questions" set at the end of a section with fresh numbers (3B1B).

**R-Q2. Answer a prose question within the next two sentences**, except a deliberate pause question, whose answer goes in a hint or the solutions and is linked.

**R-Q3. No rhetorical question that only builds suspense** ("So what's going on?", "Why does this happen?") in any course; BetterExplained's run of one-word guesses before a computation is not carried over.

- CS 61A, ours, bad: "Why does the second call print nothing? Let's find out."
- CS 61A, reference-style: "The second call prints nothing because the generator already ran past its only `print` during the first call to `next`."
- Stat 20, ours, bad: "Is the p-value the probability that the null is true? Not quite."
- Stat 20, reference-style: "A p-value is not the probability that the null hypothesis is true. It is the probability, computed assuming the null hypothesis, of a test statistic at least as extreme as the one observed: the area in the tail of the null distribution."
- Math 110, reference-style pause: "Before reading on, check that A² = 0 for the matrix with rows (0, 1) and (0, 0). What does that say about which vectors A² sends to zero?" (answer in the hints)

### 7.5 Examples, code and output

**R-E1. Every code block has a lead-in that says what the code does, and a sentence after it that reads the output.** Lead-ins end in a period, or a colon when the code completes the sentence (CP: 42 periods, 6 colons in 52 blocks). "The following …", "… below" and "For example," are normal CP lead-ins when they say what the code does; "Here is the code" and "Below:" alone are not.

- Ours, bad: "Here is the code:" [code] "This works."
- Reference-style: "The version below yields the partitions one at a time instead of building a list." [code] "Calling `next` on the generator returns the first partition after only the recursive calls needed to build it."

**R-E2. Show REPL output.** CS 61A: `>>>` lines with the printed values (CP), `sqlite>` lines with `|`-separated rows (CP 4.3). Stat 20: the R output block, then one sentence interpreting the number in context ("The value of −0.747 tells us …"). Math: the computed number or matrix, then a sentence reading it ("so (1, 1) is stretched by 3").

**R-E3. Reuse one running example per section and add one idea at a time** (CP reuses `fib`, the bank account, `cities`; Stat 20 reuses penguins and restaurants). Toy size first, real size second (Stat 20: five penguins, then 146).

**R-E4. Edge cases get their own short subsection named after the case** (3B1B: "Rotation", "Shear", "Scaling"; CP: "Python Particulars."). This is where the house rule on traps lives.

- Math 54, reference-style: subsection "Rotation", first line: "A 90° rotation leaves no vector on its own line, and its characteristic polynomial λ² + 1 has no real roots."

### 7.6 Term introduction

**R-T1. Mark a term at its defining use.** CS 61A: *italic*, inside a sentence, with "is called", "we say", or an appositive gloss (CP: 61 "is called" in the 3rd edition). Stat 20: *italic* in running text, and a bold-term definition box for the page's core terms. Math: *italic* at the defining use (house `\vocab`), after the picture or example; the formal definition follows in the definition environment. Do not bold terms in running prose (none of the four references does for ordinary terms).

**R-T2. Gloss the term in plain words in the same sentence or the next one** (all four). A gloss uses only words the reader already has.

- Ours, bad: "A **closure** captures its defining environment."
- Reference-style: "The function `adder` carries a value with it: the `n` that was bound in the frame where `adder` was defined. Because they enclose information in this way, locally defined functions are often called *closures*."

**R-T3. One name per idea.** Once a term is named, use it; do not coin a second label ("the shared box", "the gate program") for the same thing.

### 7.7 Voice targets (checkable per 1000 prose words)

| | CS 61A | Stat 20 | Math 54 / 110 |
|---|---|---|---|
| we / us / our | 8–25 | 7–30 | 7–30 |
| you / your | 0–4 | 3–12 | 10–25 |
| "Let's" / "let us" | at most 1 per section, to start a step ("Let's return to `fib`.") | about 1 per 1000, to start a computation or simulation together | 1–4 per 1000, same use |
| I / me / my | 0 | 0 | 0 |
| contractions | 0–4 | 4–15 | 8–20 |
| mean sentence length | 16–20 words | 16–20 | 15–20 |
| sentences of ≤6 words | ≤5% | ≤10% | ≤12%, and each carries a fact or is a question |
| questions | ≤1 per section | 2.5–5 | 3–8 |
| exclamation marks | 0 | ≤1 | ≤1 |
| dashes as punctuation | 0 | 0 | 0 |
| sentences per paragraph | 2–3 | 1–3 | 1–3 |

Analogies: CS 61A uses only programming-internal ones (message passing, bank accounts, an iterator as a bookmark is not CP's); Stat 20 uses everyday ones (spaghetti over a histogram, GPS routes); Math 54/110 may open a topic with one BetterExplained-style analogy if the section then makes it exact (rotation for multiplication by *i*; spreadsheet rows for matrix rows).

**Section endings (all courses).** End on the last fact, the output, an interpretation of the last number, or one sentence saying what the next section answers (CP: "We will revisit this topic when …"; 3B1B: a pointer to the next idea). No maxim, no restatement, no bold moral.

- Ours, bad (last line): "That is Python's parent-frame rule, written as code."
- Reference-style (last line): "The next section uses the same parent rule to explain why `withdraw` can change a list it did not create."

### 7.8 Solutions

**R-S1. CS 61A solutions, as sol-disc writes them.** The cs61a.org solutions usually say the recursive idea in words before the code, say why the base case is right, and check a small input with its real output; for a "what would Python display" item, one sentence explains the count or the order. These describe what good CS solutions contain, not a fixed order: write each solution in the form that problem needs (Aaron, 2026-12-11: no locked formats).

- Ours, bad: "**Key idea:** tree recursion — branch on include/exclude. **Base case:** empty list."
- Reference-style: "The recursive case is to take the larger of two products: `s[0]` times the best product of `s[2:]`, which skips `s[1]` because it is next to `s[0]`, and the best product of `s[1:]`, which leaves `s[0]` out. An empty list contributes a product of 1, so the base case returns 1."

**R-S2. Stat 20 and true/false or classify items follow the extras**: the verdict first ("**No.**", "Generalization."), then the reason with the numbers, then, for a surprising answer, a second, slower check.

- Reference-style: "**No.** P(A) × P(B) = (1/2)(1/2) = 1/4, but P(A ∩ B) = 1/3, so the events are dependent: knowing the roll is even raises the chance of 4 or higher from 1/2 to 2/3."

**R-S3. Math solutions.** The answer is easy to find, every computation the reader would do is shown with its reason, and a computed check goes where an error could hide (3B1B checks the computed eigenvalues against the picture: "This lines up with what we see geometrically …"). A one-line verification can be a sentence; a long derivation can be numbered steps; a case split can be a list of cases. No fixed template (Aaron, 2026-12-11).

**R-S4. Solutions never restate the problem, never label steps with bold run-ins, and never end with a moral.** (CS 61A solutions put "key ideas" in bullets without bold labels; Stat 20 answers are two or three sentences.)

### 7.9 Where the references disagree, and how we resolve it

1. **"Let's".** Prose tells (item 19) bans "Let's…". The references: CP 0.3 per 1000, 3B1B 1.1, Stat 20 1.5 (33 sentence-initial in 32,000 words), BE 3.4. Resolution: allowed in Stat 20 and Math to start a computation or simulation the reader does with us ("Let's simulate it.", "Let's compute det(A − λI) for this matrix."), within the R-V rates; in CS 61A, only "Let's return to <earlier example>" (CP's use). Never "Let's dive in / explore / take a look". This edits prose-tells item 19, which should be updated to match.
2. **"Below" and "the following".** Prose tells bans "Below, …" and "the code below". CP uses "below" 1.2 and "the following" 0.7 per 1000, always with what the code does ("The version below computes the same partitions lazily."). Resolution: allowed when the same sentence says what the code does; "Below:" or "Here is the code" alone stays banned.
3. **Definition first vs example first.** The writing guide (§1.3) says the term comes second, never first. CP opens 29 of 51 sections with a definition; 3B1B and BE never do; Stat 20 does both. Resolution: CS 61A may define a small mechanism in the first sentence (CP); a major new abstraction in any course, and every new term in Math and Stat 20, comes after its example. The writing guide's "never first" should read "after the example, except CS 61A mechanisms".
4. **Em dashes.** BE uses about 4 per 1000; CP, 3B1B and Stat 20 effectively none. Resolution: none in any course (prose tells item 9 stands).
5. **Question headings and verdict headings.** BE uses both; CP never; 3B1B and Stat 20 rarely. Resolution: question headings allowed in Math 54/110 only (one in four at most); verdict headings in no course (prose tells item 6 stands). Stat 20's "Confidence not Probability" and "What a p-value is not" are allowed shapes, because they name a misconception the section corrects, not a conclusion about the method.
6. **Bold.** BE bolds whole key sentences; CP bolds run-in paragraph labels ("**Length.**"); Stat 20 bolds terms in definition boxes. Resolution: no bold sentences; a bold run-in label is allowed in CS 61A for a paragraph that introduces a sub-mechanism, written as CP writes it (a noun phrase and a period, then full sentences: "**Shadowing.** A local name hides …"), never as a list of "**Label:**" items; Stat 20 definition boxes may bold the term.
7. **First person and humour.** BE ("I" 14 per 1000, puns), 3B1B (opinions), Stat 20 (occasional "If I asked you"). Resolution: no "I" in any handout (a handout has no narrator persona); mild humour only in problem titles (CS 61A puns) and data choices (Stat 20's penguins), not in prose asides.
8. **One-line paragraphs and short sentences.** BE's one-word interjections are blog voice. 3B1B's one-sentence paragraphs are long sentences between figures. Resolution: one-sentence paragraphs are fine when the sentence is long and sits next to a figure (3B1B); a run of short fragments is not (prose tells item 10 stands).
9. **"Not X but Y".** All four use it at 0.2–0.6 per 1000, and in CP and Stat 20 every case corrects a reading the reader holds and gives the reason. Resolution: prose tells item 1 stands as written: keep a contrast only when the reader actually holds X, and say why X is wrong in the same sentence (CP's "not part of a `for` statement, but instead part of a list comprehension because it is contained within square brackets").
10. **Summary sections.** Stat 20 ends every page with "Summary"; CP and 3B1B do not; the house rule forbids filler sections. Resolution: no restating summary; a closing section that adds facts (failure cases, cautions, which method when) is kept under a content heading (R-H6). The Stat 20 "This page covers…" overview box is not carried over (house rule: no intro describing the packet).
11. **Stock emphasis words.** CP uses "crucial", "Critically", "it is worth observing" once each in 34,000 words; the others almost never. Resolution: the prose-tells ban stands; the references show they are not needed.

### 7.10 Quick checklist for a reviewer

1. Every heading: topic noun (or "Example: …", gerund, or Math question heading); wording from the reference; no verb clause.
2. Every new major idea: example or limit first, name second (CS 61A mechanisms excepted).
3. Every term: italic at its defining use, glossed in plain words within two sentences; no second name for it.
4. Every code block: lead-in saying what it does; output shown; a sentence after it reading the output.
5. Every question: answered within two sentences, or a marked pause with the answer in hints/solutions.
6. Rates within 7.7 for the course (run `scripts/check_prose.py` and count pronouns and questions per 1000 words).
7. Every section's last sentence: a fact, an output reading, or a pointer to the next section.
8. Solutions: answer or idea first; reasons beside steps; check on a small input.
