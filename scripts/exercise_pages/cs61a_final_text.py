"""Problem descriptions for the CS 61A final-review page, in the format of the
course's homework, lab and discussion questions: a description that defines
the task and its terms, the course's examples, its constraints, and its hints.

The wording is written for this page (cs61a.org text is not copied); each entry
follows the structure and content of the official question it cites.
Keys match cs61a_final_problems.py. ``body`` is HTML; ``hint`` is HTML or "".
"""

TEXT = {
    # ------------------------------------------------------------- Python
    "largest_factor": dict(
        body="""<p>Implement <code>largest_factor</code>, which takes an integer <code>n</code> that is greater than 1 and returns the largest integer that is smaller than <code>n</code> and evenly divides <code>n</code>.</p>
<p>For example, the factors of 15 are 1, 3, 5 and 15, so <code>largest_factor(15)</code> is 5. A prime such as 13 has no factor between 1 and itself, so the answer is 1.</p>""",
        hint="<p>To check whether <code>b</code> evenly divides <code>a</code>, test <code>a % b == 0</code>.</p>"),
    "make_repeater": dict(
        body="""<p>Implement <code>make_repeater</code>, which takes a one-argument function <code>f</code> and a positive integer <code>n</code>. It returns a one-argument function that, given <code>x</code>, computes <code>f(f(...f(x)...))</code>, the result of applying <code>f</code> to <code>x</code> a total of <code>n</code> times.</p>
<p>For example, <code>make_repeater(square, 3)(5)</code> squares 5 three times: 5 becomes 25, then 625, then 390625.</p>""",
        hint=""),
    "count_cond": dict(
        body="""<p>The functions <code>count_fives</code> and <code>count_primes</code> below share a structure: both loop over the integers from 1 to <code>n</code> and count how many of them satisfy a condition. <code>count_fives</code> counts the <code>i</code> for which the digits of <code>n * i</code> sum to 5; <code>count_primes</code> counts the <code>i</code> that are prime.</p>
<p>Generalize this pattern. Implement <code>count_cond</code>, which takes a two-argument predicate <code>condition(n, i)</code> and returns a one-argument function. That function takes <code>n</code> and counts the integers <code>i</code> from 1 to <code>n</code> for which <code>condition(n, i)</code> is true.</p>
<p>For example, <code>count_cond(lambda n, i: is_prime(i))</code> behaves like <code>count_primes</code>, so applying it to 20 gives 8 (the primes 2, 3, 5, 7, 11, 13, 17, 19).</p>""",
        hint=""),
    "match_k": dict(
        body="""<p>Implement <code>match_k</code>, which takes a positive integer <code>k</code> and returns a function <code>check(x)</code>. That function takes a positive integer <code>x</code> and returns whether every pair of digits of <code>x</code> that are exactly <code>k</code> positions apart are equal.</p>
<p>For example, <code>match_k(2)(1010)</code> is <code>True</code>: the digits two apart are 1 and 1, and 0 and 0. <code>match_k(2)(2010)</code> is <code>False</code> because 2 and 1 are two apart and differ.</p>
<p>Strings and indexing may not be used. Floor-dividing by a power of 10 removes digits from the right: <code>x // 10 ** k</code> drops the last <code>k</code> digits.</p>""",
        hint="<p>On each pass of the loop, compare the last digit of <code>x</code> with the digit <code>k</code> places to its left, then remove the last digit.</p>"),
    "num_eights": dict(
        body="""<p>Implement <code>num_eights</code>, which takes a positive integer <code>n</code> and returns the number of times the digit 8 appears in <code>n</code>.</p>
<p>For example, <code>num_eights(8782089)</code> is 3. The function must be recursive: assignment statements and loops are not allowed (the last doctest checks this).</p>""",
        hint="<p>The last digit of <code>n</code> is <code>n % 10</code>, and the rest of <code>n</code> is <code>n // 10</code>. Count the last digit, then let the recursive call count the rest.</p>"),
    "count_coins": dict(
        body="""<p>Given a positive integer <code>total</code>, a set of coins makes change for <code>total</code> if the values of the coins add up to <code>total</code>. Using coins of 1, 5, 10 and 25 cents, there are 6 ways to make change for 15 cents:</p>
<ul><li>15 1-cent coins</li><li>10 1-cent and 1 5-cent coins</li><li>5 1-cent and 2 5-cent coins</li><li>5 1-cent and 1 10-cent coins</li><li>3 5-cent coins</li><li>1 5-cent and 1 10-cent coin</li></ul>
<p>Implement the recursive function <code>count_coins</code>, which takes a positive integer <code>total</code> and returns the number of ways to make change for <code>total</code> using these coins. The function <code>next_smaller_coin</code> returns the next smaller coin value, or <code>None</code> if there is none.</p>""",
        hint="<p>This is the structure of <code>count_partitions</code> from Composing Programs 1.7: either use at least one of the largest coin allowed, or use none of it. A helper function can keep track of the largest coin still allowed.</p>"),
    "max_subseq": dict(
        body="""<p>A subsequence of a number is a sequence of its digits, in order, with some digits possibly left out. For example, 1234 has subsequences 1, 12, 134, 234 and 1234, among others; 2012 has 22 and 212 as subsequences but not 221.</p>
<p>Implement <code>max_subseq</code>, which takes non-negative integers <code>n</code> and <code>t</code> and returns the largest subsequence of <code>n</code> that has at most <code>t</code> digits. For example, <code>max_subseq(2012, 2)</code> is 22 and <code>max_subseq(12345, 1)</code> is 5.</p>
<p>Appending a digit <code>d</code> to the end of a number <code>n</code> is <code>10 * n + d</code>.</p>""",
        hint="<p>Split on the last digit of <code>n</code>: either it is in the subsequence (and <code>t</code> goes down by one for the rest) or it is not (and <code>t</code> stays the same). Return the larger of the two results.</p>"),
    "max_product": dict(
        body="""<p>Implement <code>max_product</code>, which takes a list of integers <code>s</code>, each at least 1, and returns the largest product that can be formed by multiplying together elements of <code>s</code> no two of which are next to each other in <code>s</code>. The product of no elements is 1, so an empty list gives 1.</p>
<p>For example, in <code>[10, 3, 1, 9, 2]</code> the best choice is 10 and 9, giving 90.</p>""",
        hint="<p>Either the first element is used, and then the second cannot be, or the first element is not used. Compute both and return the larger.</p>"),
    "sums": dict(
        body="""<p>Implement <code>sums</code>, which takes positive integers <code>n</code> and <code>m</code> and returns a list of all lists of positive integers, each at most <code>m</code>, that sum to <code>n</code> and have no two equal adjacent elements. Order matters, so <code>[1, 2]</code> and <code>[2, 1]</code> are different lists. The lists may appear in any order.</p>""",
        hint="<p>Choose the first element <code>k</code> from 1 to <code>m</code>, find the lists that sum to <code>n - k</code>, and put <code>k</code> in front of each one whose first element is not <code>k</code>. When <code>k</code> equals <code>n</code>, the list <code>[k]</code> itself works.</p>"),
    "flatten": dict(
        body="""<p>A nested list of integers is a list whose items are integers or nested lists of integers. Implement <code>flatten</code>, which takes a nested list <code>s</code> and returns a list of the integers that appear anywhere in <code>s</code>, in order.</p>
<p>The input must not change: build a new list instead of mutating <code>s</code>.</p>""",
        hint="<p>To test whether <code>x</code> is a list, use <code>type(x) == list</code> (or <code>isinstance(x, list)</code>): it is <code>False</code> for 3 and <code>True</code> for <code>[1, 2, 3]</code>.</p>"),
    "change": dict(
        body="""<p>Implement <code>change</code>, which takes a linked list <code>s</code> and two values <code>old</code> and <code>new</code>. It returns a new linked list that is <code>s</code> with every element equal to <code>old</code> replaced by <code>new</code>. The original <code>s</code> must not change.</p>""",
        hint="<p>A recursive solution is simplest: change the rest of the list, then put the first element (or <code>new</code>, if the first element is <code>old</code>) in front.</p>"),
    "store_digits": dict(
        body="""<p>Implement <code>store_digits</code>, which takes a non-negative integer <code>n</code> and returns a linked list of its digits, in the same order as they appear in <code>n</code>. Zeros inside the number are digits too: 20105 gives <code>(2 0 1 0 5)</code>.</p>
<p>String operations such as <code>str</code> and <code>reversed</code> may not be used (the last doctest checks this).</p>""",
        hint="<p><code>n % 10</code> is the last digit, which belongs at the end of the list. Building the list from the end, one digit at a time, keeps the order right.</p>"),
    "interleave": dict(
        body="""<p>Implement <code>interleave</code>, which takes two linked lists <code>s</code> and <code>t</code> and returns a new linked list whose elements alternate between them: the first element of <code>s</code>, then the first element of <code>t</code>, then the second element of <code>s</code>, and so on. When one list runs out, the rest of the other list follows.</p>
<p>Do not use mutation such as <code>s.rest = ...</code>; the inputs must not change.</p>""",
        hint=""),
    "max_path_sum": dict(
        body="""<p>Implement <code>max_path_sum</code>, which takes a tree <code>t</code> whose labels are integers and returns the largest sum of labels along a path that starts at the root. A path goes from a node to one of its branches at each step, and it may stop at any node, including the root itself.</p>
<p>For example, in <code>Tree(-3, [Tree(-1), Tree(-2, [Tree(8)])])</code> the best path is -3, -2, 8 with sum 3; in <code>Tree(-3, [Tree(-1), Tree(-2)])</code> it is the root alone, with sum -3.</p>""",
        hint=""),
    "prune_leaves": dict(
        body="""<p>Implement <code>prune_leaves</code>, which takes a tree <code>t</code> and a tuple of values <code>vals</code>. It returns a version of <code>t</code> with every leaf whose label is in <code>vals</code> removed. A node that is not a leaf stays even if its label is in <code>vals</code>. If every node is removed, return <code>None</code>.</p>
<p>A node can become a leaf when its branches are pruned; the second example shows such a node, 6, being removed in turn.</p>""",
        hint="<p>Handle the leaf case first, then prune each branch and keep the branches that are not <code>None</code>. <code>Tree(t.label, t.branches)</code> builds a tree like <code>t</code>.</p>"),
    "only_paths": dict(
        body="""<p>Implement <code>only_paths</code>, which takes a tree <code>t</code> of numbers and a number <code>n</code>. It returns a new tree containing only the nodes of <code>t</code> that lie on a path from the root to a leaf whose labels sum to <code>n</code>, or <code>None</code> if there is no such path. A path that stops before a leaf does not count.</p>
<p>This was Question 5 of the Fall 2023 Midterm 2.</p>""",
        hint="<p>Recurse on each branch with the target reduced by the root's label. A branch survives if its recursive result is not <code>None</code>; if none survive (and the root is not itself a matching leaf), the whole tree is <code>None</code>.</p>"),
    "deep_map": dict(
        body="""<p>A nested list of numbers is a list whose elements are numbers or nested lists of numbers; for example <code>[1, [2, [3]], 4]</code>, <code>[1, 2, 3]</code> and <code>[[1, 2], [], [3, 4]]</code>.</p>
<p>Implement <code>deep_map</code>, which takes a one-argument function <code>f</code> and a nested list of numbers <code>s</code>, and replaces each number <code>x</code> in <code>s</code> with <code>f(x)</code>. It mutates <code>s</code> and returns <code>None</code>; it does not create any new lists (the doctests check that the inner lists are the same objects afterward).</p>""",
        hint="<p>Use <code>type(a) == list</code> to tell lists from numbers. Loop over the indices of <code>s</code>: recurse into a list, and assign <code>s[i] = f(s[i])</code> for a number.</p>"),
    "adder": dict(
        body="""<p>Implement <code>adder</code>, which takes two lists of digits <code>x</code> and <code>y</code>, each representing a positive number (most significant digit first). It mutates <code>x</code> to hold the digits of the sum of the two numbers and returns <code>x</code>. The list <code>y</code> must not change.</p>
<p>For example, if <code>a = [3, 4, 5]</code>, then <code>adder(a, [5, 5])</code> returns <code>[4, 0, 0]</code>, because 345 + 55 = 400, and <code>a</code> is now <code>[4, 0, 0]</code>. The sum can have more digits than either number.</p>""",
        hint="<ol><li>Insert zeros at the front of <code>x</code> until it is at least as long as <code>y</code>.</li><li>Add digits from right to left, carrying 1 into the next position when a digit sum is 10 or more.</li></ol>"),
    "insert_items": dict(
        body="""<p>Implement <code>insert_items</code>, which takes a list <code>s</code> and two values <code>before</code> and <code>after</code>. It inserts <code>after</code> into <code>s</code> just after each element equal to <code>before</code>, and returns <code>s</code>. It mutates <code>s</code> and creates no new lists.</p>
<p>When <code>before</code> and <code>after</code> are equal, a careless loop keeps finding the value it just inserted and never ends; if the tests run for more than a few seconds, check for this.</p>""",
        hint=""),
    "smart_fridge": dict(
        body="""<p>The <code>SmartFridge</code> class tracks the items in a fridge and warns when one runs out. It keeps a dictionary <code>items</code> from each item's name to its quantity.</p>
<ul><li><code>add_item(item, quantity)</code> adds <code>quantity</code> of <code>item</code> and returns a message with the new amount.</li>
<li><code>use_item(item, quantity)</code> uses <code>quantity</code> of an item already in the fridge. If that would leave zero or less, it uses only what is left and returns a reminder to buy more; otherwise it reports what is left.</li></ul>
<p>The doctest shows the exact messages.</p>""",
        hint="<p>An f-string such as <code>f'I now have {n} {item}'</code> builds each message.</p>"),
    "vending_machine": dict(
        body="""<p>Complete the <code>VendingMachine</code> class. A vending machine sells one product at one price and starts with no stock and a balance of $0.</p>
<ul><li><code>restock(n)</code> adds <code>n</code> to the stock and reports the new stock.</li>
<li><code>add_funds(n)</code> adds <code>n</code> to the balance and reports it; if the machine has no stock, it returns the money instead.</li>
<li><code>vend()</code> asks for a restock if there is no stock, asks for the missing amount if the balance is too low, and otherwise dispenses the product, giving change when the balance is more than the price.</li></ul>
<p>Each method returns a string; the doctest shows them exactly.</p>""",
        hint=""),
    "counter": dict(
        body="""<p>A <code>Counter</code> has a <code>count</code> of how many times <code>inc</code> has been called on it or on any of its offspring. The offspring of a Counter are the Counters created by calling its <code>spawn</code> method, or by calling <code>spawn</code> on one of its offspring, and so on.</p>
<p>In the doctest, <code>total</code> spawns <code>odd</code> and <code>even</code>, and <code>odd</code> spawns <code>one</code> and <code>three</code>. Every call to <code>inc</code> also counts for every ancestor, so <code>total.count</code> is 6.</p>
<p>This was part of Question 4 on the Fall 2024 final.</p>""",
        hint="<p>Each Counter remembers its parent. <code>inc</code> adds 1 to the counter and then to each ancestor, following the parents up to the top.</p>"),
    "repeated": dict(
        body="""<p>Implement <code>repeated</code>, which takes an iterator <code>t</code> and an integer <code>k</code> greater than 1. It returns the first value in <code>t</code> that appears <code>k</code> times in a row. Such a value is guaranteed to exist.</p>
<p>Call <code>next</code> on <code>t</code> only as many times as needed: calling it past the answer can raise <code>StopIteration</code>, and a later call to <code>repeated</code> on the same iterator continues from where this one stopped.</p>""",
        hint=""),
    "merge": dict(
        body="""<p>An infinite iterator never stops producing values; <code>sequence(start, step)</code> in the doctest is one.</p>
<p>Implement the generator function <code>merge</code>, which takes two infinite iterators <code>a</code> and <code>b</code>, each strictly increasing (so neither has duplicates). It yields every value that appears in either one, in increasing order, with no value yielded twice.</p>""",
        hint="<p>Keep the current value of each iterator. On each pass of the loop, yield the smaller one and advance its iterator; if the two are equal, yield it once and advance both. If a test times out, check that every pass advances at least one iterator.</p>"),
    "yield_paths": dict(
        body="""<p>Implement the generator function <code>yield_paths</code>, which takes a tree <code>t</code> and a value <code>value</code>. It yields each path from the root of <code>t</code> to a node labeled <code>value</code>, as a list of the labels along the path. The paths may be yielded in any order.</p>
<p>In the doctest, two nodes of <code>t</code> are labeled 5, so <code>yield_paths(t, 5)</code> yields two paths.</p>""",
        hint="<p>If the root matches, the path is just <code>[t.label]</code>. Every path found in a branch becomes a path of <code>t</code> by putting <code>t.label</code> in front.</p>"),
    "stair_ways": dict(
        body="""<p>A staircase of <code>n</code> steps can be climbed one or two steps at a time. Implement the generator function <code>stair_ways</code>, which takes <code>n</code> and yields every way to climb the staircase, each as a list of 1s and 2s. For <code>n = 3</code> the ways are <code>[1, 1, 1]</code>, <code>[2, 1]</code> and <code>[1, 2]</code>, in any order. There is one way to climb 0 steps: take no steps, <code>[]</code>.</p>""",
        hint="<p>The last move onto step <code>n</code> came from step <code>n - 1</code> (a 1-step) or step <code>n - 2</code> (a 2-step). Each way to reach that earlier step, followed by the last move, is a way to reach step <code>n</code>.</p>"),

    # ---------------------------------------------------------------- SQL
    "by_parent_height": dict(
        body="""<p>Create a table <code>by_parent_height</code> with one column, <code>child</code>, that lists the names of all dogs that have a parent, ordered by the height of the parent from tallest to shortest. Dogs whose parents have the same height may appear in any order.</p>
<p>For example, <code>hank</code>'s parent <code>daisy</code> has height 46, the tallest of all parents, so <code>hank</code> comes first.</p>""",
        hint="<p>Join <code>parents</code> with <code>dogs</code> on the parent's name, then order by that dog's height.</p>"),
    "size_of_dogs": dict(
        body="""<p>The <code>sizes</code> table describes size classes: a dog belongs to a class if its height is greater than <code>min</code> and less than or equal to <code>max</code>.</p>
<p>Create a table <code>size_of_dogs</code> with columns <code>name</code> and <code>size</code> that gives the size class of every dog.</p>""",
        hint=""),
    "sentences": dict(
        body="""<p>Two dogs are siblings if they have the same parent. Create a table <code>sentences</code> with one sentence for each pair of siblings of the same size, in the form shown in the comment in the starter code. Each pair appears once, with the names in alphabetical order.</p>
<p>A helper table <code>siblings</code> with one row per pair of siblings makes this easier; the sizes come from the logic of the previous question.</p>""",
        hint="<p>Join <code>parents</code> with itself, using <code>AS</code> to name the two copies, and keep pairs whose first name comes alphabetically before the second; this drops a dog paired with itself and keeps one order of each pair. <code>||</code> joins strings.</p>"),
    "low_variance": dict(
        body="""<p>Create a table <code>low_variance</code> with columns <code>fur</code> and <code>height_range</code>, with one row for each fur type in which every dog's height is within 30% of the average height of dogs with that fur (that is, between 0.7 and 1.3 times the average, inclusive). <code>height_range</code> is the tallest height minus the shortest height for that fur.</p>
<p>For example, the long-haired dogs average about 39.7, so the allowed range is about 27.8 to 51.6, and <code>ace</code> at 26 is outside it; long fur does not qualify.</p>""",
        hint="<p>Group by <code>fur</code>. A <code>HAVING</code> clause can compare <code>MIN(height)</code> and <code>MAX(height)</code> with multiples of <code>AVG(height)</code>.</p>"),
    "opening": dict(
        body="""<p>Lunch is before 1pm. Create a table <code>opening</code> with one column, <code>name</code>, listing the pizza places that open before 13 o'clock, in reverse alphabetical order.</p>""",
        hint="<p><code>ORDER BY name DESC</code> sorts in reverse alphabetical order.</p>"),
    "study": dict(
        body="""<p>A study session at a pizza place runs from when it opens until 14 o'clock. Create a table <code>study</code> with columns <code>name</code> and <code>duration</code> for every pizza place that opens before 14 o'clock, where <code>duration</code> is the number of hours from opening until 14. The rows may be in any order.</p>""",
        hint="<p>The duration is arithmetic on the <code>open</code> column, named with <code>AS duration</code>.</p>"),
    "late": dict(
        body="""<p>Create a table <code>late</code> with one column, <code>status</code>, containing a sentence for each pizza place that closes at or after snack time, in the form <code>Cheeseboard closes at 23</code>. Use no numbers in the query: snack time comes from the <code>meals</code> table.</p>""",
        hint="<p>Join <code>pizzas</code> with <code>meals</code>, keep the row for the snack, and compare its time with each place's closing time.</p>"),
    "double": dict(
        body="""<p>Create a table <code>double</code> with columns <code>first</code>, <code>second</code> and <code>name</code>, with one row for each pair of meals more than 6 hours apart and each pizza place that is open for both meals. <code>first</code> is the earlier meal. The rows may be in any order.</p>""",
        hint="<p>Join <code>meals</code> with itself so that each row holds two meals, keep pairs whose times differ by more than 6, then join <code>pizzas</code> and keep places open at both times.</p>"),
    "sharing": dict(
        body="""<p>Create a table <code>sharing</code> with columns <code>hall</code>, <code>first</code> and <code>second</code>, with one row for each pair of different courses whose finals are in the same hall. <code>first</code> comes before <code>second</code> alphabetically. The query should work for any contents of <code>finals</code>.</p>""",
        hint="<p>Join <code>finals</code> with itself on the hall. Requiring <code>a.course &lt; b.course</code> both removes a course paired with itself and keeps one order of each pair.</p>"),
    "pairs": dict(
        body="""<p>Create a table <code>pairs</code> with one column, <code>rooms</code>, containing a sentence for each pair of different rooms that together have at least 1,000 seats, in the form <code>RSF and Wheeler together have 1600 seats</code>. The two names are in alphabetical order, and the rows are ordered by total seats, most first.</p>""",
        hint="<p>Join <code>sizes</code> with itself, keeping <code>a.room &lt; b.room</code>. The total <code>a.seats + b.seats</code> appears in the <code>WHERE</code> clause and in <code>ORDER BY</code>.</p>"),
    "seats": dict(
        body="""<p>Create a table <code>seats</code> with columns <code>course</code> and <code>total</code>, with one row for each course whose final uses at least two rooms, where <code>total</code> is the number of seats in all of that course's rooms.</p>""",
        hint="<p>Join <code>finals</code> with <code>sizes</code> on the room, group by course, and keep groups with at least two rows.</p>"),
    "shared": dict(
        body="""<p>Create a table <code>shared</code> with columns <code>course</code> and <code>shared</code>, with one row for each course that uses a room also used by a different course. <code>shared</code> is the number of that course's rooms that some other course also uses.</p>
<p>For example, 61B's final is in RSF, Wheeler and Morgan; RSF and Wheeler are also used by other courses, so 61B's <code>shared</code> value is 2.</p>""",
        hint="<p>Join <code>finals</code> with itself on the hall, for different courses, and group by the first course. A hall shared with several courses must be counted once: use <code>COUNT(DISTINCT ...)</code>.</p>"),

    # -------------------------------------------------------------- Gleam
    "repeat": dict(
        body="""<p>Implement <code>repeat</code>, which takes a function <code>f</code> from <code>Int</code> to <code>Int</code> and a non-negative integer <code>n</code>. It returns a function that takes <code>x</code> and applies <code>f</code> to it <code>n</code> times in a row. Applying it zero times leaves <code>x</code> unchanged.</p>
<p>For example, with <code>square</code> defined as <code>fn(x) { x * x }</code>, <code>repeat(square, 2)(5)</code> is 625.</p>""",
        hint="<p>Inside the returned function of <code>x</code>, when <code>n</code> is positive, <code>repeat(f, n - 1)</code> gives a function that applies <code>f</code> one fewer time; apply it, then apply <code>f</code> once more.</p>"),
    "smallest_factor": dict(
        body="""<p>Implement <code>smallest_factor</code>, which takes an integer <code>n</code> greater than 1 and returns the smallest factor of <code>n</code> that is greater than 1. Search upward from 2 until a number divides <code>n</code>.</p>
<p>For example, <code>smallest_factor(51)</code> is 3, <code>smallest_factor(49)</code> is 7, and <code>smallest_factor(13)</code> is 13.</p>
<p>Gleam has no named functions inside other functions, and an anonymous function cannot call itself, so a recursive helper must be defined outside <code>smallest_factor</code>.</p>""",
        hint="<p><code>n % k == 0</code> when <code>k</code> evenly divides <code>n</code>. A helper that takes the candidate factor <code>k</code> can try <code>k</code> and then <code>k + 1</code>.</p>"),
    "pairs_gleam": dict(
        body="""<p>Implement <code>pairs</code>, which takes a list <code>s</code> and returns whether it is made up of adjacent pairs of equal elements: the elements at positions 0 and 1 are equal, those at 2 and 3 are equal, and so on. An empty list qualifies; a list of odd length does not.</p>""",
        hint="<p>Use a <code>case</code> on the list: <code>[]</code> matches the empty list, <code>[_]</code> a list of one element, and <code>[a, b, ..rest]</code> a list of at least two.</p>"),
    "longest_increasing": dict(
        body="""<p>Implement <code>longest_increasing</code>, which takes a list of integers <code>s</code> and returns the longest sublist of <code>s</code> whose elements are strictly increasing. A sublist keeps the elements in their order in <code>s</code> but need not use adjacent elements. Assume the longest such sublist is unique.</p>
<p>For example, <code>longest_increasing([3, 1, 2])</code> is <code>[1, 2]</code>, and <code>longest_increasing([2, 2, 2])</code> is <code>[2]</code> because equal elements are not increasing.</p>""",
        hint="<p>Either the first element is in the answer, and then only larger later elements can follow it (<code>list.filter</code> keeps those), or it is not. Compare the two candidates with <code>list.length</code>.</p>"),
    "remove": dict(
        body="""<p>Implement <code>remove</code>, which takes a list of integers <code>s</code> and an integer <code>x</code> and returns the elements of <code>s</code> that are not equal to <code>x</code>, in their original order.</p>""",
        hint="<p>A <code>case</code> pattern can have a guard: <code>[first, ..rest] if first == x</code> matches a non-empty list whose first element is <code>x</code>.</p>"),
    "pair_up": dict(
        body="""<p>Implement <code>pair_up</code>, which takes a list <code>s</code> and returns a list of lists that together contain the elements of <code>s</code> in order, where</p>
<ul><li>every list except the last has exactly 2 elements,</li><li>the last list has 0 to 3 elements, and</li><li>if there is more than one list, the last list has 2 or 3 elements.</li></ul>
<p>For example, <code>pair_up([3, 4, 5, 6, 7, 8, 9])</code> is <code>[[3, 4], [5, 6], [7, 8, 9]]</code> and <code>pair_up([])</code> is <code>[[]]</code>.</p>""",
        hint="<p>A list of 3 or fewer elements becomes <code>[s]</code>. The pattern <code>[first, second, third, fourth, ..rest]</code> matches lists of at least 4; put <code>[first, second]</code> in front of the result for the remaining elements.</p>"),
    "no_repeats": dict(
        body="""<p>Implement <code>no_repeats</code>, which takes a list of integers <code>s</code> and returns the distinct elements of <code>s</code> in the order they first appear: the first copy of each element is kept and the later copies are removed.</p>""",
        hint="<p><code>list.filter(xs, keep)</code> keeps the elements for which <code>keep</code> returns <code>True</code>. Keep the first element, remove its other copies from the rest with <code>fn(x) { x != first }</code>, and recurse.</p>"),
    "find_repeated": dict(
        body="""<p>Implement <code>find_repeated</code>, which takes a list <code>s</code> and a positive integer <code>n</code>. It returns <code>Ok(x)</code> for the first item <code>x</code> to reach <code>n</code> appearances as the list is read from the front, or <code>Error(Nil)</code> if no item appears <code>n</code> times.</p>
<p>For example, <code>find_repeated([1, 2, 2, 1], 2)</code> is <code>Ok(2)</code>: the second 2 comes before the second 1.</p>
<p><code>find_repeated</code> is written for you; it calls the helper <code>finder</code>, whose argument <code>counts</code> records how many times each item has appeared so far. <code>dict.get(d, key)</code> returns <code>Ok(value)</code> or <code>Error(Nil)</code>, and <code>dict.insert(d, key, value)</code> returns a new dictionary.</p>""",
        hint="<p>For <code>[x, ..rest]</code>, look up <code>x</code> in <code>counts</code> (0 if absent) and add 1. If that count is <code>n</code>, return <code>Ok(x)</code>; otherwise continue on <code>rest</code> with the updated counts.</p>"),
    "to_string": dict(
        body="""<p>An <code>Expr</code> is a variable, a number, or a <code>Binary</code> expression with an operator and two operands. Implement <code>to_string</code>, which returns an expression as text. Every <code>Binary</code> is written in parentheses with one space on each side of the operator, even where the parentheses are not needed: <code>Binary(Mul, Var("x"), Binary(Add, N(2), N(3)))</code> becomes <code>"(x * (2 + 3))"</code>.</p>""",
        hint="<p><code>int.to_string</code> converts an <code>Int</code> to a <code>String</code>, <code>&lt;&gt;</code> joins strings, and <code>symbol</code> gives the text of each operator.</p>"),
    "eval_expr": dict(
        body="""<p>Implement <code>eval</code>, which takes an <code>Expr</code> and a dictionary <code>bindings</code> from variable names to integers. It returns <code>Ok</code> of the value of the expression, or <code>Error(NameNotFound(name))</code> if the expression uses a variable that is not in <code>bindings</code>.</p>
<p>The <code>Binary</code> case is started for you: it evaluates both operands and matches the two results, and an error in either one becomes the result. Fill in the case where both succeed using <code>calculate</code>, and handle numbers and variables.</p>""",
        hint="<p><code>dict.get(bindings, name)</code> returns <code>Ok(value)</code> for a bound name and <code>Error(Nil)</code> otherwise.</p>"),
    "remove_lets": dict(
        body="""<p>A <code>let</code> can always be replaced by a call to an anonymous function: <code>let y = 3</code> followed by <code>y * y</code> has the same value as <code>fn(y) { y * y }(3)</code>, since both evaluate <code>y * y</code> with <code>y</code> bound to 3.</p>
<p>Implement <code>remove_lets</code>, which takes an expression <code>e</code> and returns an expression with the same value that contains no <code>Let</code>: each <code>Let(name, value, body)</code> becomes a <code>Call</code> of a one-parameter <code>Lambda</code>. A <code>Let</code> can appear anywhere an expression can, including inside the value or body of another <code>Let</code>.</p>""",
        hint="<p><code>Var</code> and <code>LiteralInt</code> contain no <code>Let</code> and are returned as they are. Every other variant has fields that are expressions, and <code>remove_lets</code> is applied to each of them; <code>list.map</code> handles the operands of a <code>Call</code>.</p>"),
    "group": dict(
        body="""<p>Implement <code>group</code>, which takes a list <code>s</code> and a positive integer <code>n</code> and splits <code>s</code> into consecutive lists of <code>n</code> elements, except that the last list may be shorter. For example, <code>group([1, 2, 3, 4, 5, 6, 7, 8], 3)</code> is <code>[[1, 2, 3], [4, 5, 6], [7, 8]]</code>.</p>
<p>Also implement the helper <code>take</code>, which returns a tuple of the first <code>n</code> elements of <code>s</code> (or all of <code>s</code>, if it is shorter) and the remaining elements. A tuple is written <code>#(a, b)</code> and can be taken apart with <code>let #(first, rest) = take(s, n)</code>.</p>""",
        hint="<p><code>group</code>: take the first group, then put it in front of the groups of what is left. <code>take</code>: taking 0 elements takes nothing; otherwise take <code>n - 1</code> elements from the rest of the list and put the first element in front of them.</p>"),
}

EDITORIALS = {
    # Python
    "largest_factor": "Scan candidates downward from <code>n - 1</code> to <code>1</code>; the first divisor returned is automatically the largest proper factor.",
    "make_repeater": "Start at <code>x</code> inside the returned function and apply <code>f</code> inside a loop repeated <code>n</code> times.",
    "count_cond": "Maintain a running total inside the returned closure and loop <code>i</code> from <code>1</code> to <code>n</code>, incrementing whenever <code>condition(n, i)</code> holds.",
    "match_k": "Compare the units digit <code>x % 10</code> with the digit <code>k</code> places left <code>(x // 10**k) % 10</code> until <code>x // 10**k</code> reaches zero, returning <code>False</code> on the first mismatch.",
    "num_eights": "Count <code>1</code> if the last digit <code>n % 10</code> is <code>8</code> plus <code>num_eights(n // 10)</code>, stopping at <code>0</code> when <code>n == 0</code> without using loops or assignments.",
    "count_coins": "Split counts by the largest coin <code>coin</code> still allowed: either include at least one <code>coin</code> (reducing <code>total</code>) or skip it completely (moving to <code>next_smaller_coin(coin)</code>).",
    "max_subseq": "Compare the two valid choices for the last digit <code>n % 10</code> when <code>t &gt; 0</code>: keep it and shift the prefix by <code>* 10</code> (using <code>t - 1</code> digits), or drop it with budget <code>t</code> unchanged.",
    "max_product": "Using adjacent elements is forbidden, so either multiply <code>s[0]</code> by the optimum starting at <code>s[2:]</code> or skip <code>s[0]</code> and recurse on <code>s[1:]</code> (with base case <code>1</code> on empty lists).",
    "sums": "Choose each valid first value <code>k</code> in <code>1..min(n, m)</code>: build <code>[k]</code> when <code>k == n</code>, or prepend <code>k</code> onto every list summing to <code>n - k</code> whose first element is not <code>k</code>.",
    "flatten": "Check element types recursively: concatenate flattened sublists with list recursion, and wrap integers in single-element lists.",
    "change": "Build the transformed linked list from right to left recursively: convert <code>s.rest</code> first, then wrap a replacement head if <code>s.first == old</code>.",
    "store_digits": "Peel the last digit via <code>n % 10</code> at each step and prepend it onto the linked list built so far so the most significant digit stays at the front without casting to <code>str</code>.",
    "interleave": "Return the non-empty tail as soon as either list hits <code>Link.empty</code>; otherwise attach <code>s.first</code> in front of <code>interleave(t, s.rest)</code> so arguments swap cleanly each step.",
    "max_path_sum": "Since paths may stop at any node rather than only leaves, compare <code>0</code> against the best branch path sums before adding <code>t.label</code>.",
    "prune_leaves": "Check the leaf base case first; for internal nodes, recursively prune branches, drop <code>None</code>s, and return the rebuilt <code>Tree</code>.",
    "only_paths": "Subtract <code>t.label</code> from target <code>n</code> at every step: return <code>t</code> when at a matching leaf (<code>n == 0</code>), or keep only non-<code>None</code> surviving subtrees (returning <code>None</code> if none survive).",
    "deep_map": "Loop over list indices in place: recurse directly on nested lists, and overwrite scalar entries <code>s[i] = f(s[i])</code> so object identity is preserved.",
    "adder": "Pad the shorter front of <code>x</code> with leading zeros in place, then propagate carries right to left from the least significant index and insert any leftover top carry at index <code>0</code>.",
    "insert_items": "Use an explicit <code>while</code> index rather than a <code>for</code> loop; after splicing <code>after</code> at <code>i + 1</code>, advance by <code>2</code> so an equal <code>after == before</code> value is never re-matched.",
    "smart_fridge": "Store counts in an instance dictionary <code>self.items</code>; on <code>use_item</code>, zero out depleted keys and return the low-stock warning whenever <code>quantity &gt;= available</code>.",
    "vending_machine": "Track <code>stock</code> and <code>balance</code> on <code>self</code>; check stock before balance in both <code>add_funds</code> (refusing deposits when out of stock) and <code>vend</code> (computing change before resetting <code>balance</code>).",
    "counter": "Link each spawned child to <code>parent=self</code>; inside <code>inc</code>, walk <code>parent</code> pointers upward to increment <code>self</code> and every ancestor.",
    "repeated": "Track the previous element and run length as items are pulled one by one with <code>next(t)</code>, returning immediately once streak length reaches <code>k</code> without consuming extra iterator items.",
    "merge": "Hold the current head value of each stream; yield the smaller and advance only that iterator (if equal, yield once and advance both so duplicates never appear and progress is guaranteed).",
    "yield_paths": "Yield <code>[t.label]</code> whenever a node's label matches <code>value</code>, and also prepend <code>t.label</code> onto every path yielded recursively from each branch.",
    "stair_ways": "Treat step counts <code>0</code> and <code>&lt; 0</code> separately: yield <code>[]</code> for <code>0</code>, and prepend <code>1</code> or <code>2</code> onto every suffix yielded by <code>stair_ways(n - 1)</code> and <code>stair_ways(n - 2)</code>.",
    # SQL
    "by_parent_height": "Join <code>parents</code> with <code>dogs</code> on <code>parent = name</code> so each row pairs a child with its parent's height, then sort by <code>height DESC</code>.",
    "size_of_dogs": "Join <code>dogs</code> and <code>sizes</code> with the half-open interval condition <code>height &gt; min AND height &lt;= max</code>.",
    "sentences": "Build a helper <code>siblings</code> view/subquery joining <code>parents</code> to itself with <code>a.child &lt; b.child</code> (eliminating self-pairs and reversed duplicates), then filter to siblings sharing one row of <code>size_of_dogs</code>.",
    "low_variance": "Group dogs by <code>fur</code> and use <code>HAVING MIN(height) &gt;= 0.7 * AVG(height) AND MAX(height) &lt;= 1.3 * AVG(height)</code> so every dog in the fur group lies within 30% of its group mean.",
    "opening": "Filter <code>pizzas</code> to <code>open &lt; 13</code> and order <code>name DESC</code>.",
    "study": "Select places with <code>open &lt; 14</code> and compute <code>14 - open AS duration</code>.",
    "late": "Filter the joined <code>pizzas</code> and <code>meals</code> rows to <code>meal = 'snack'</code> and <code>close &gt;= time</code> without hardcoding any numeric threshold.",
    "double": "Self-join <code>meals</code> with <code>m2.time - m1.time &gt; 6</code> (ordering <code>first</code> before <code>second</code>), then join <code>pizzas</code> requiring both meal times to fall within <code>[open, close]</code>.",
    "sharing": "Self-join <code>finals</code> on equal <code>hall</code> and require <code>a.course &lt; b.course</code> so each course pair appears once in alphabetical order.",
    "pairs": "Self-join <code>sizes</code> with <code>a.room &lt; b.room</code> and <code>a.seats + b.seats &gt;= 1000</code>, then order descending by the combined seat sum.",
    "seats": "Join <code>finals</code> and <code>sizes</code> on room name, group by <code>course</code>, and keep groups with <code>COUNT(*) &gt;= 2</code>.",
    "shared": "Self-join <code>finals</code> on matching <code>hall</code> with differing courses (<code>a.course != b.course</code>), group by <code>a.course</code>, and count <code>COUNT(DISTINCT a.hall)</code> so a room shared with two courses is counted once.",
    # Gleam
    "repeat": "Recursive composition: return identity <code>fn(x) { x }</code> when <code>n == 0</code>, otherwise evaluate <code>repeat(f, n - 1)(x)</code> inside <code>f(...)</code>.",
    "smallest_factor": "Delegate to a top-level helper <code>smallest_divisor(n, k)</code> starting at <code>k = 2</code>, returning <code>k</code> on the first zero remainder <code>n % k == 0</code> and otherwise trying <code>k + 1</code>.",
    "pairs_gleam": "Pattern-match <code>[] -> True</code>, one-element <code>[_] -> False</code>, and <code>[a, b, ..rest]</code>, checking <code>a == b && pairs(rest)</code>.",
    "longest_increasing": "Split on the head <code>first</code>: compare keeping <code>first</code> followed by <code>longest_increasing(list.filter(rest, fn(x) { x &gt; first }))</code> against dropping <code>first</code>, returning whichever candidate has larger length.",
    "remove": "Use a guard pattern <code>[first, ..rest] if first == x</code> to skip matching elements and recurse directly on <code>rest</code>, preserving all other heads.",
    "pair_up": "Match 4+ elements first with <code>[a, b, c, d, ..rest]</code> so pairs split greedily while tails of length 0, 1, 2, or 3 stay intact via a final catch-all case <code>[s]</code>.",
    "no_repeats": "At each head <code>first</code>, filter all copies of <code>first</code> out of <code>rest</code> before recursing so only the earliest occurrence of every value survives.",
    "find_repeated": "Maintain a count map via <code>dict.get(counts, x) |> result.unwrap(0)</code>; increment on each head, return <code>Ok(x)</code> immediately upon hitting <code>n</code>, else recurse with <code>dict.insert</code>.",
    "to_string": "Pattern-match <code>Var</code>, <code>N</code> (converting integers via <code>int.to_string</code>), and recursive <code>Binary(op, l, r)</code>, wrapping every binary result cleanly in outer parentheses.",
    "eval_expr": "Handle literals with <code>Ok</code> and variables via <code>dict.get(bindings, name)</code> mapped to <code>NameNotFound</code>; inside <code>Binary</code>, sequence recursive results using <code>result.try</code> before calling <code>calculate</code>.",
    "remove_lets": "Rewrite <code>Let(name, val, body)</code> into <code>Call(Lambda([name], remove_lets(body)), [remove_lets(val)])</code> while recursively transforming sub-expressions in <code>Call</code>, <code>Lambda</code>, and <code>Let</code>.",
    "group": "Take up to <code>n</code> items with <code>take(s, n)</code> returning <code>#(chunk, rest)</code>, then prepend <code>chunk</code> onto <code>group(rest, n)</code> until <code>s</code> is empty.",
}
