"""Problem descriptions for the CS 61A final-review page, in the format of the
course's homework, lab and discussion questions: a description that defines
the task and its terms, the course's examples, its constraints, and its hints.

The wording is written for this page (cs61a.org text is not copied); each entry
follows the structure and content of the official question it cites.
Keys match cs61a_final_problems.py. ``body`` is HTML; ``hint`` is HTML or "".
"""

TEXT = {
    # ------------------------------------------------------------- Python
    "match_k": dict(
        body="""<p>Implement <code>match_k</code>, which takes a positive integer <code>k</code> and returns a function <code>check(x)</code>. That function takes a positive integer <code>x</code> and returns whether every pair of digits of <code>x</code> that are exactly <code>k</code> positions apart are equal.</p>
<p>For example, <code>match_k(2)(1010)</code> is <code>True</code>: the digits two apart are 1 and 1, and 0 and 0. <code>match_k(2)(2010)</code> is <code>False</code> because 2 and 1 are two apart and differ.</p>
<p>Strings and indexing may not be used. Floor-dividing by a power of 10 removes digits from the right: <code>x // 10 ** k</code> drops the last <code>k</code> digits.</p>""",
        hint="<p>On each pass of the loop, compare the last digit of <code>x</code> with the digit <code>k</code> places to its left, then remove the last digit.</p>"),
    "max_product": dict(
        body="""<p>Implement <code>max_product</code>, which takes a list of integers <code>s</code>, each at least 1, and returns the largest product that can be formed by multiplying together elements of <code>s</code> no two of which are next to each other in <code>s</code>. The product of no elements is 1, so an empty list gives 1.</p>
<p>For example, in <code>[10, 3, 1, 9, 2]</code> the best choice is 10 and 9, giving 90.</p>""",
        hint="<p>Either the first element is used, and then the second cannot be, or the first element is not used. Compute both and return the larger.</p>"),
    "sums": dict(
        body="""<p>Implement <code>sums</code>, which takes positive integers <code>n</code> and <code>m</code> and returns a list of all lists of positive integers, each at most <code>m</code>, that sum to <code>n</code> and have no two equal adjacent elements. Order matters, so <code>[1, 2]</code> and <code>[2, 1]</code> are different lists. The lists may appear in any order.</p>""",
        hint="<p>Choose the first element <code>k</code> from 1 to <code>m</code>, find the lists that sum to <code>n - k</code>, and put <code>k</code> in front of each one whose first element is not <code>k</code>. When <code>k</code> equals <code>n</code>, the list <code>[k]</code> itself works.</p>"),
    "only_paths": dict(
        body="""<p>Implement <code>only_paths</code>, which takes a tree <code>t</code> of numbers and a number <code>n</code>. It returns a new tree containing only the nodes of <code>t</code> that lie on a path from the root to a leaf whose labels sum to <code>n</code>, or <code>None</code> if there is no such path. A path that stops before a leaf does not count.</p>
<p>This was Question 5 of the Fall 2023 Midterm 2.</p>""",
        hint="<p>Recurse on each branch with the target reduced by the root's label. A branch survives if its recursive result is not <code>None</code>; if none survive (and the root is not itself a matching leaf), the whole tree is <code>None</code>.</p>"),
    "smart_fridge": dict(
        body="""<p>The <code>SmartFridge</code> class tracks the items in a fridge and warns when one runs out. It keeps a dictionary <code>items</code> from each item's name to its quantity.</p>
<ul><li><code>add_item(item, quantity)</code> adds <code>quantity</code> of <code>item</code> and returns a message with the new amount.</li>
<li><code>use_item(item, quantity)</code> uses <code>quantity</code> of an item already in the fridge. If that would leave zero or less, it uses only what is left and returns a reminder to buy more; otherwise it reports what is left.</li></ul>
<p>The doctest shows the exact messages.</p>""",
        hint="<p>An f-string such as <code>f'I now have {n} {item}'</code> builds each message.</p>"),
    "counter": dict(
        body="""<p>A <code>Counter</code> has a <code>count</code> of how many times <code>inc</code> has been called on it or on any of its offspring. The offspring of a Counter are the Counters created by calling its <code>spawn</code> method, or by calling <code>spawn</code> on one of its offspring, and so on.</p>
<p>In the doctest, <code>total</code> spawns <code>odd</code> and <code>even</code>, and <code>odd</code> spawns <code>one</code> and <code>three</code>. Every call to <code>inc</code> also counts for every ancestor, so <code>total.count</code> is 6.</p>
<p>This was part of Question 4 on the Fall 2024 final.</p>""",
        hint="<p>Each Counter remembers its parent. <code>inc</code> adds 1 to the counter and then to each ancestor, following the parents up to the top.</p>"),
    "yield_paths": dict(
        body="""<p>Implement the generator function <code>yield_paths</code>, which takes a tree <code>t</code> and a value <code>value</code>. It yields each path from the root of <code>t</code> to a node labeled <code>value</code>, as a list of the labels along the path. The paths may be yielded in any order.</p>
<p>In the doctest, two nodes of <code>t</code> are labeled 5, so <code>yield_paths(t, 5)</code> yields two paths.</p>""",
        hint="<p>If the root matches, the path is just <code>[t.label]</code>. Every path found in a branch becomes a path of <code>t</code> by putting <code>t.label</code> in front.</p>"),
    "stair_ways": dict(
        body="""<p>A staircase of <code>n</code> steps can be climbed one or two steps at a time. Implement the generator function <code>stair_ways</code>, which takes <code>n</code> and yields every way to climb the staircase, each as a list of 1s and 2s. For <code>n = 3</code> the ways are <code>[1, 1, 1]</code>, <code>[2, 1]</code> and <code>[1, 2]</code>, in any order. There is one way to climb 0 steps: take no steps, <code>[]</code>.</p>""",
        hint="<p>The last move onto step <code>n</code> came from step <code>n - 1</code> (a 1-step) or step <code>n - 2</code> (a 2-step). Each way to reach that earlier step, followed by the last move, is a way to reach step <code>n</code>.</p>"),

    # ---------------------------------------------------------------- SQL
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

    # -------------------------------------------------------------- Gleam
    "repeat": dict(
        body="""<p>Implement <code>repeat</code>, which takes a function <code>f</code> from <code>Int</code> to <code>Int</code> and a non-negative integer <code>n</code>. It returns a function that takes <code>x</code> and applies <code>f</code> to it <code>n</code> times in a row. Applying it zero times leaves <code>x</code> unchanged.</p>
<p>For example, with <code>square</code> defined as <code>fn(x) { x * x }</code>, <code>repeat(square, 2)(5)</code> is 625.</p>""",
        hint="<p>Inside the returned function of <code>x</code>, when <code>n</code> is positive, <code>repeat(f, n - 1)</code> gives a function that applies <code>f</code> one fewer time; apply it, then apply <code>f</code> once more.</p>"),
    "no_repeats": dict(
        body="""<p>Implement <code>no_repeats</code>, which takes a list of integers <code>s</code> and returns the distinct elements of <code>s</code> in the order they first appear: the first copy of each element is kept and the later copies are removed.</p>""",
        hint="<p><code>list.filter(xs, keep)</code> keeps the elements for which <code>keep</code> returns <code>True</code>. Keep the first element, remove its other copies from the rest with <code>fn(x) { x != first }</code>, and recurse.</p>"),
    "find_repeated": dict(
        body="""<p>Implement <code>find_repeated</code>, which takes a list <code>s</code> and a positive integer <code>n</code>. It returns <code>Ok(x)</code> for the first item <code>x</code> to reach <code>n</code> appearances as the list is read from the front, or <code>Error(Nil)</code> if no item appears <code>n</code> times.</p>
<p>For example, <code>find_repeated([1, 2, 2, 1], 2)</code> is <code>Ok(2)</code>: the second 2 comes before the second 1.</p>
<p><code>find_repeated</code> is written for you; it calls the helper <code>finder</code>, whose argument <code>counts</code> records how many times each item has appeared so far. <code>dict.get(d, key)</code> returns <code>Ok(value)</code> or <code>Error(Nil)</code>, and <code>dict.insert(d, key, value)</code> returns a new dictionary.</p>""",
        hint="<p>For <code>[x, ..rest]</code>, look up <code>x</code> in <code>counts</code> (0 if absent) and add 1. If that count is <code>n</code>, return <code>Ok(x)</code>; otherwise continue on <code>rest</code> with the updated counts.</p>"),
    "remove_lets": dict(
        body="""<p>A <code>let</code> can always be replaced by a call to an anonymous function: <code>let y = 3</code> followed by <code>y * y</code> has the same value as <code>fn(y) { y * y }(3)</code>, since both evaluate <code>y * y</code> with <code>y</code> bound to 3.</p>
<p>Implement <code>remove_lets</code>, which takes an expression <code>e</code> and returns an expression with the same value that contains no <code>Let</code>: each <code>Let(name, value, body)</code> becomes a <code>Call</code> of a one-parameter <code>Lambda</code>. A <code>Let</code> can appear anywhere an expression can, including inside the value or body of another <code>Let</code>.</p>""",
        hint="<p><code>Var</code> and <code>LiteralInt</code> contain no <code>Let</code> and are returned as they are. Every other variant has fields that are expressions, and <code>remove_lets</code> is applied to each of them; <code>list.map</code> handles the operands of a <code>Call</code>.</p>"),
    "group": dict(
        body="""<p>Implement <code>group</code>, which takes a list <code>s</code> and a positive integer <code>n</code> and splits <code>s</code> into consecutive lists of <code>n</code> elements, except that the last list may be shorter. For example, <code>group([1, 2, 3, 4, 5, 6, 7, 8], 3)</code> is <code>[[1, 2, 3], [4, 5, 6], [7, 8]]</code>.</p>
<p>Also implement the helper <code>take</code>, which returns a tuple of the first <code>n</code> elements of <code>s</code> (or all of <code>s</code>, if it is shorter) and the remaining elements. A tuple is written <code>#(a, b)</code> and can be taken apart with <code>let #(first, rest) = take(s, n)</code>.</p>""",
        hint="<p><code>group</code>: take the first group, then put it in front of the groups of what is left. <code>take</code>: taking 0 elements takes nothing; otherwise take <code>n - 1</code> elements from the rest of the list and put the first element in front of them.</p>"),
    'count_divisors': dict(
        body='<p>Implement <code>count_divisors</code>, which takes a positive integer <code>n</code> and returns the number of positive integers that divide <code>n</code> with no remainder, including 1 and <code>n</code> itself.</p>\n<p>For example, 12 has the six divisors 1, 2, 3, 4, 6 and 12. A prime has exactly two.</p>',
        hint=''),
    'apply_until': dict(
        body='<p>Implement <code>apply_until</code>, which takes a one-argument function <code>f</code> and a one-argument predicate <code>done</code>. It returns a function that, given <code>x</code>, checks <code>done(x)</code>; while that is false it replaces <code>x</code> with <code>f(x)</code>; it returns the first value for which <code>done</code> is true.</p>\n<p>For example, with <code>f</code> doubling and <code>done</code> testing <code>x &gt; 100</code>, starting from 3 gives 3, 6, 12, ..., 96, 192, so the result is 192.</p>',
        hint=''),
    'sum_cond': dict(
        body='<p>Implement <code>sum_cond</code>, which takes a two-argument predicate <code>condition(n, i)</code> and returns a one-argument function. That function takes <code>n</code> and returns the sum of the integers <code>i</code> from 1 to <code>n</code> for which <code>condition(n, i)</code> is true.</p>\n<p>For example, <code>sum_cond(lambda n, i: n % i == 0)</code> adds up the divisors of its argument, so applying it to 12 gives 28.</p>',
        hint=''),
    'sum_odd_digits': dict(
        body='<p>Implement <code>sum_odd_digits</code>, which takes a non-negative integer <code>n</code> and returns the sum of its odd digits. The function must be recursive and use no assignment statements and no loops.</p>\n<p>For example, the odd digits of 123456 are 1, 3 and 5, so the answer is 9.</p>',
        hint='<p>The last digit is <code>n % 10</code> and the rest of the number is <code>n // 10</code>. Decide whether the last digit counts, then let the recursive call handle the rest.</p>'),
    'count_bills': dict(
        body='<p>Implement <code>count_bills</code>, which takes a positive integer <code>total</code> and returns the number of ways to pay <code>total</code> dollars with 1, 2, 5 and 10 dollar bills. Ways that use the same bills in a different order count once: 2 + 1 + 1 and 1 + 2 + 1 are the same way.</p>\n<p>The function <code>next_smaller_bill</code> returns the next smaller bill value, or <code>None</code> after the 1 dollar bill.</p>',
        hint='<p>Count with a helper that also knows the largest bill still allowed. Either at least one bill of that size is used, or none is.</p>'),
    'max_spaced_sum': dict(
        body='<p>Implement <code>max_spaced_sum</code>, which takes a non-negative integer <code>n</code> and returns the largest sum of digits of <code>n</code> that can be formed by choosing digits no two of which are next to each other in <code>n</code>.</p>\n<p>For example, in 5135 we may choose the first and last digits, 5 + 5 = 10; in 19 the two digits are neighbors, so the best is 9.</p>',
        hint='<p>Split on the last digit of <code>n</code>: either it is chosen, and then its neighbor cannot be, or it is not chosen.</p>'),
    'deep_reverse': dict(
        body='<p>A nested list is a list whose items are numbers or nested lists. Implement <code>deep_reverse</code>, which takes a nested list <code>s</code> and returns a new nested list whose items are in reverse order, with every list inside it reversed in the same way.</p>\n<p>The input must not change, and the result must not share any list with it.</p>',
        hint=''),
    'remove_all': dict(
        body='<p>Implement <code>remove_all</code>, which takes a linked list <code>s</code> and a value <code>value</code> and returns a new linked list of the elements of <code>s</code> that are not equal to <code>value</code>, in order. The original <code>s</code> must not change.</p>',
        hint=''),
    'link_to_number': dict(
        body='<p>Implement <code>link_to_number</code>, which takes a non-empty linked list of digits and returns the number whose digits, from left to right, are those elements. <code>str</code> and <code>int</code> may not be used.</p>\n<p>For example, the list <code>(2 0 2 6)</code> gives 2026.</p>',
        hint=''),
    'every_other': dict(
        body='<p>Implement <code>every_other</code>, which takes a linked list <code>s</code> and returns a new linked list of the elements at positions 0, 2, 4, and so on. The original <code>s</code> must not change.</p>',
        hint=''),
    'min_leaf_path': dict(
        body='<p>Implement <code>min_leaf_path</code>, which takes a tree <code>t</code> whose labels are numbers and returns the smallest sum of labels along a path from the root to a leaf. A path must end at a leaf.</p>\n<p>For example, in <code>Tree(1, [Tree(5), Tree(2, [Tree(4), Tree(-3)])])</code> the cheapest path is 1, 2, -3, with sum 0.</p>',
        hint=''),
    'prune_below': dict(
        body="<p>Implement <code>prune_below</code>, which takes a tree <code>t</code> and a number <code>k</code>. It returns a new tree in which every node whose label is less than <code>k</code> is gone, together with everything below it. If the root's label is less than <code>k</code>, it returns <code>None</code>. The original <code>t</code> must not change.</p>",
        hint=''),
    'clamp_all': dict(
        body='<p>Implement <code>clamp_all</code>, which takes a nested list of numbers <code>s</code> and two numbers <code>lo &lt;= hi</code>. It replaces each number below <code>lo</code> with <code>lo</code> and each number above <code>hi</code> with <code>hi</code>. It mutates <code>s</code> and returns <code>None</code>; it creates no new lists (the doctest checks that an inner list is the same object afterward).</p>',
        hint=''),
    'add_one': dict(
        body='<p>Implement <code>add_one</code>, which takes a list <code>x</code> of the digits of a non-negative number, most significant digit first, mutates it so that it holds the digits of that number plus 1, and returns <code>x</code>.</p>\n<p>For example, <code>[1, 2, 9]</code> becomes <code>[1, 3, 0]</code>, and <code>[9, 9]</code> becomes <code>[1, 0, 0]</code>: the result can have one more digit.</p>',
        hint=''),
    'remove_items': dict(
        body='<p>Implement <code>remove_items</code>, which removes every element equal to <code>x</code> from the list <code>s</code> and returns <code>s</code>. It mutates <code>s</code> and creates no new lists.</p>\n<p>Removing elements while a <code>for</code> loop walks over the same list skips the element right after each removal, so <code>[2, 2]</code> would keep one 2.</p>',
        hint=''),
    'ticket_machine': dict(
        body='<p>Complete the <code>TicketMachine</code> class. A machine sells tickets at one <code>price</code>, starts with a balance of 0 dollars, and has sold no tickets.</p>\n<ul><li><code>insert(amount)</code> adds <code>amount</code> to the balance and reports the new balance.</li>\n<li><code>buy(n)</code> sells <code>n</code> tickets if the balance covers them: it returns the change, resets the balance to 0 and adds <code>n</code> to <code>sold</code>. Otherwise it asks for the missing amount and changes nothing.</li></ul>\n<p>Each method returns a string; the doctest shows them exactly.</p>',
        hint=''),
    'first_drop': dict(
        body='<p>Implement <code>first_drop</code>, which takes an iterator <code>t</code> and returns the first value that is smaller than the value just before it. Such a value is guaranteed to exist.</p>\n<p>Call <code>next</code> on <code>t</code> only as many times as needed: a later <code>next(t)</code> continues right after the value returned.</p>',
        hint=''),
    'dedupe': dict(
        body='<p>Implement the generator function <code>dedupe</code>, which takes an iterator <code>t</code> and yields its values in order, skipping each value that equals the value just before it in <code>t</code>. The iterator may be infinite, so the generator must yield values as it goes rather than collect them first.</p>',
        hint=''),
    'largest_digit': dict(
        body='<p>Implement <code>largest_digit</code>, which takes a non-negative integer <code>n</code> and returns its largest digit. Gleam has no loops, so the repetition is a recursive helper that carries the best digit found so far.</p><p>In Gleam, <code>n / 10</code> on integers drops the last digit and <code>n % 10</code> is the last digit.</p>',
        hint=''),
    'is_sorted': dict(
        body='<p>Implement <code>is_sorted</code>, which takes a list of integers and returns <code>True</code> when each element is at most the element after it. Lists with fewer than two elements are sorted.</p>',
        hint=''),
    'longest_run': dict(
        body='<p>Implement the helper <code>run</code> so that <code>longest_run</code> returns the length of the longest run of equal adjacent elements. <code>run(s, last, current, best)</code> gets the rest of the list, the previous element, the length of the run that ends at that element, and the longest run so far.</p><p>For example, <code>[1, 1, 2, 2, 2, 1]</code> has runs of lengths 2, 3 and 1, so the answer is 3.</p>',
        hint='<p>Each new element either continues the current run (it equals <code>last</code>) or starts a new run of length 1. Update <code>best</code> whenever the current run grows past it.</p>'),
    'remove_first': dict(
        body='<p>Implement the missing cases of <code>remove_first</code>, which takes a list <code>s</code> and a value <code>x</code> and returns <code>s</code> without its first element equal to <code>x</code>. Later elements equal to <code>x</code> stay.</p>',
        hint=''),
    'swap_pairs': dict(
        body='<p>Implement <code>swap_pairs</code>, which takes a list and returns a list with the first and second elements swapped, the third and fourth swapped, and so on. A last element without a partner stays at the end.</p>',
        hint=''),
    'total_area': dict(
        body='<p>A <code>Shape</code> is a <code>Square</code>, a <code>Rect</code>, or a <code>Group</code> of shapes, which may contain groups. Implement <code>total_area</code>, which returns the area of a shape; the area of a group is the sum of the areas of its shapes, and an empty group has area 0.</p>',
        hint=''),
    'scale_shape': dict(
        body='<p>Implement <code>scale</code>, which takes a <code>Shape</code> and a positive integer <code>k</code> and returns a new shape of the same structure with every side length multiplied by <code>k</code>. Groups keep their shapes in the same order.</p>',
        hint=''),
    'long_trips': dict(
        body='<p>The bike-share tables below record riders and their plans, stations and their fare zones, and trips (who rode, where the trip started, and how long it took). A rider can take many trips; a station can start many trips or none.</p>\n<p>Create the table <code>long_trips</code> with columns <code>rider</code> and <code>minutes</code>, one row per trip longer than 20 minutes, from the longest to the shortest.</p>',
        hint=''),
    'trip_zones': dict(
        body="<p>Create the table <code>trip_zones</code> with columns <code>rider</code>, <code>start</code> and <code>zone</code>: one row for each of the 9 trips, with the zone of its start station. Rows may come in any order; ben's two trips from oak are two rows.</p>",
        hint=''),
    'rider_totals': dict(
        body='<p>Create the table <code>rider_totals</code> with columns <code>rider</code>, <code>trips</code> (the number of trips) and <code>total</code> (the total minutes), one row per rider who took at least one trip.</p>',
        hint=''),
    'busy_starts': dict(
        body='<p>Create the table <code>busy_starts</code> with columns <code>start</code> and <code>n</code>: one row for each station where at least two trips started, with the number of trips that started there.</p>',
        hint=''),
    'plan_minutes': dict(
        body='<p>Create the table <code>plan_minutes</code> with columns <code>plan</code> and <code>avg_minutes</code>: for each plan, the average length of the trips taken by riders on that plan, rounded with <code>ROUND(..., 1)</code>.</p>',
        hint=''),
    'shared_start': dict(
        body='<p>Create the table <code>shared_start</code> with columns <code>first</code> and <code>second</code>: one row for each pair of different riders who both started at least one trip at the same station. Put the alphabetically smaller name in <code>first</code>, and list each pair once, even if the two riders share more than one station.</p>',
        hint=''),
    'no_trips': dict(
        body='<p>Create the table <code>no_trips</code> with one column <code>name</code>, listing the riders who never took a trip.</p>',
        hint=''),
    'zone_trips': dict(
        body='<p>Create the table <code>zone_trips</code> with columns <code>zone</code> and <code>trips</code>: for each zone in which at least one trip started, the number of such trips, in increasing order of zone.</p>',
        hint=''),
}

EDITORIALS = {
    # Python
    "match_k": "Compare the units digit <code>x % 10</code> with the digit <code>k</code> places left <code>(x // 10**k) % 10</code> until <code>x // 10**k</code> reaches zero, returning <code>False</code> on the first mismatch.",
    "max_product": "Using adjacent elements is forbidden, so either multiply <code>s[0]</code> by the optimum starting at <code>s[2:]</code> or skip <code>s[0]</code> and recurse on <code>s[1:]</code> (with base case <code>1</code> on empty lists).",
    "sums": "Choose each valid first value <code>k</code> in <code>1..min(n, m)</code>: build <code>[k]</code> when <code>k == n</code>, or prepend <code>k</code> onto every list summing to <code>n - k</code> whose first element is not <code>k</code>.",
    "only_paths": "Subtract <code>t.label</code> from target <code>n</code> at every step: return <code>t</code> when at a matching leaf (<code>n == 0</code>), or keep only non-<code>None</code> surviving subtrees (returning <code>None</code> if none survive).",
    "smart_fridge": "Store counts in an instance dictionary <code>self.items</code>; on <code>use_item</code>, zero out depleted keys and return the low-stock warning whenever <code>quantity &gt;= available</code>.",
    "counter": "Link each spawned child to <code>parent=self</code>; inside <code>inc</code>, walk <code>parent</code> pointers upward to increment <code>self</code> and every ancestor.",
    "yield_paths": "Yield <code>[t.label]</code> whenever a node's label matches <code>value</code>, and also prepend <code>t.label</code> onto every path yielded recursively from each branch.",
    "stair_ways": "Treat step counts <code>0</code> and <code>&lt; 0</code> separately: yield <code>[]</code> for <code>0</code>, and prepend <code>1</code> or <code>2</code> onto every suffix yielded by <code>stair_ways(n - 1)</code> and <code>stair_ways(n - 2)</code>.",
    # SQL
    "late": "Filter the joined <code>pizzas</code> and <code>meals</code> rows to <code>meal = 'snack'</code> and <code>close &gt;= time</code> without hardcoding any numeric threshold.",
    "double": "Self-join <code>meals</code> with <code>m2.time - m1.time &gt; 6</code> (ordering <code>first</code> before <code>second</code>), then join <code>pizzas</code> requiring both meal times to fall within <code>[open, close]</code>.",
    "sharing": "Self-join <code>finals</code> on equal <code>hall</code> and require <code>a.course &lt; b.course</code> so each course pair appears once in alphabetical order.",
    "pairs": "Self-join <code>sizes</code> with <code>a.room &lt; b.room</code> and <code>a.seats + b.seats &gt;= 1000</code>, then order descending by the combined seat sum.",
    # Gleam
    "repeat": "Recursive composition: return identity <code>fn(x) { x }</code> when <code>n == 0</code>, otherwise evaluate <code>repeat(f, n - 1)(x)</code> inside <code>f(...)</code>.",
    "no_repeats": "At each head <code>first</code>, filter all copies of <code>first</code> out of <code>rest</code> before recursing so only the earliest occurrence of every value survives.",
    "find_repeated": "Maintain a count map via <code>dict.get(counts, x) |> result.unwrap(0)</code>; increment on each head, return <code>Ok(x)</code> immediately upon hitting <code>n</code>, else recurse with <code>dict.insert</code>.",
    "remove_lets": "Rewrite <code>Let(name, val, body)</code> into <code>Call(Lambda([name], remove_lets(body)), [remove_lets(val)])</code> while recursively transforming sub-expressions in <code>Call</code>, <code>Lambda</code>, and <code>Let</code>.",
    "group": "Take up to <code>n</code> items with <code>take(s, n)</code> returning <code>#(chunk, rest)</code>, then prepend <code>chunk</code> onto <code>group(rest, n)</code> until <code>s</code> is empty.",
    'count_divisors': 'Try every candidate <code>k</code> from 1 to <code>n</code> and count the ones with <code>n % k == 0</code>. The loop must include <code>n</code> itself; stopping at <code>k &lt; n</code> undercounts by one.',
    'apply_until': 'The returned function needs its own <code>x</code> to update, so the loop lives inside the inner function <code>g</code>; <code>f</code> and <code>done</code> come from the enclosing frame. Testing <code>done</code> before the first call to <code>f</code> handles a starting value that is already done.',
    'sum_cond': 'The returned function closes over <code>condition</code> and keeps its own running total. It adds <code>i</code>, not 1: this is a sum of the qualifying integers, not a count of them.',
    'sum_odd_digits': 'Base case <code>n == 0</code> returns 0. Otherwise the last digit <code>n % 10</code> either joins the sum (when it is odd) or does not, and <code>n // 10</code> carries the remaining digits into the recursive call.',
    'count_bills': 'Fixing the largest bill allowed is what stops order from mattering: every way either uses at least one <code>largest</code> bill (pay it and keep the same limit) or uses none (lower the limit with <code>next_smaller_bill</code>). The base cases are <code>total == 0</code> (one way, pay nothing more) and a negative total or no bills left (no way).',
    'max_spaced_sum': 'Choosing the last digit rules out the digit next to it, so the rest of the choice happens in <code>n // 100</code>; skipping it leaves <code>n // 10</code> free. A one-digit number is its own best sum.',
    'deep_reverse': 'Build a new list item by item, putting each item in front. A list item is replaced by its own deep reversal, which is a new list; <code>s[::-1]</code> alone would reverse only the top level and share the inner lists with <code>s</code>.',
    'remove_all': 'Recursively remove from the rest first. Then the first element is either dropped (return that result as it is) or put in front with a new <code>Link</code>; assigning to <code>s.rest</code> would change the input.',
    'link_to_number': 'Reading left to right, each new digit shifts the number so far one place left: <code>total = 10 * total + s.first</code>. Leading zeros disappear on their own.',
    'every_other': 'Keep the first element and skip two links ahead with <code>s.rest.rest</code>. That step needs <code>s.rest</code> to be a <code>Link</code>, so a list of length one is its own base case.',
    'min_leaf_path': "A leaf's only path is itself. Otherwise the cheapest path goes through the branch with the cheapest path, so add <code>t.label</code> to the minimum over the branches. Stopping early is not allowed, which is why there is no comparison with 0 or with the root alone.",
    'prune_below': 'Decide the root first: if it goes, the whole tree goes. Otherwise prune each branch, keep the results that are not <code>None</code>, and build a new <code>Tree</code> with them, so <code>t</code> keeps all its branches.',
    'clamp_all': 'Loop over the indices so that a number can be replaced with <code>s[i] = ...</code>; a loop over the values gives only a name for each number, and assigning to that name changes nothing in <code>s</code>. Inner lists are recursed into, not rebuilt.',
    'add_one': 'Adding 1 turns every trailing 9 into 0 and carries; the first digit that is not 9 goes up by one. If every digit was 9, the carry needs a new leading digit, inserted at index 0 of the same list.',
    'remove_items': 'Use an index and a <code>while</code> loop. After a removal, the next element slides into position <code>i</code>, so <code>i</code> stays; it moves forward only when nothing was removed.',
    'ticket_machine': 'The state is three instance attributes. <code>buy</code> compares the balance with the cost before changing anything, so a refused purchase leaves the balance and the count as they were.',
    'first_drop': 'Keep the previous value in <code>last</code> and draw one new value per pass. Returning as soon as <code>x &lt; last</code> leaves the iterator positioned just after the answer.',
    'dedupe': 'Remember the last value seen, not the last value yielded; they are the same here because a skipped value equals the last one. A separate flag handles the first value, so an iterator that starts with <code>None</code> still works.',
    'largest_digit': "The helper's second argument is the largest digit seen so far; each call compares the next digit with it and recurses on <code>n / 10</code>. When no digits are left, the answer is the best one seen.",
    'is_sorted': 'The pattern <code>[a, b, ..rest]</code> matches lists with at least two elements and names the first two. Recurse on <code>[b, ..rest]</code>, not on <code>rest</code>, so that <code>b</code> is compared with its own successor.',
    'longest_run': 'The four accumulators replace the variables a loop would update. A guard (<code>if x == last</code>) distinguishes the two cases on the same list shape, and the empty list returns the best run seen.',
    'remove_first': 'When the first element matches, return the rest unchanged; that is where this differs from removing every copy, which would recurse on the rest as well. Otherwise keep the first element and recurse.',
    'swap_pairs': 'The pattern <code>[a, b, ..rest]</code> takes two elements at a time; every other shape (empty or one element) is returned as it is.',
    'total_area': 'One case per constructor. A <code>Group</code> holds a list, so the recursion runs over that list: <code>list.fold</code> starts at 0 and adds the area of each shape, which may itself be a group.',
    'scale_shape': 'Each case rebuilds the same constructor with scaled lengths. For a group, <code>list.map</code> scales every member and the result is wrapped in a new <code>Group</code>; nothing is changed in place, because Gleam values cannot change.',
    'long_trips': '<code>WHERE</code> keeps rows before anything is sorted, and <code>ORDER BY minutes DESC</code> sorts the kept rows from largest to smallest. Without <code>ORDER BY</code>, SQL promises no order at all.',
    'trip_zones': 'Listing two tables pairs every trip with every station (45 rows); the join condition <code>start = station</code> keeps the one pairing that matches each trip. Forgetting it is the most common join bug, and the result is far too long.',
    'rider_totals': '<code>GROUP BY rider</code> makes one group per rider, and the aggregate functions collapse each group to one row. Riders with no trips have no rows in <code>trips</code>, so they form no group.',
    'busy_starts': 'The condition is about a group (its count), so it goes in <code>HAVING</code>, which filters groups after they are formed. <code>WHERE COUNT(*) &gt;= 2</code> is an error: <code>WHERE</code> filters single rows before any group exists.',
    'plan_minutes': "The plan lives in <code>riders</code> and the minutes in <code>trips</code>, so we join first and then group the joined rows by plan. The average is over trips, not riders: ana's three trips count three times.",
    'shared_start': 'Joining <code>trips</code> with itself pairs every trip with every trip. <code>a.start = b.start</code> keeps pairs from the same station, and <code>a.rider &lt; b.rider</code> drops a rider paired with themselves and keeps one order of each pair. ana and cy share three stations, so <code>DISTINCT</code> is needed to list them once.',
    'no_trips': 'A join can only produce rows that match, so a rider with no trips never appears in <code>riders</code> joined with <code>trips</code>. A subquery lists the riders who did ride, and <code>NOT IN</code> keeps everyone else.',
    'zone_trips': "Join to learn each trip's zone, then group by zone and count. The grouping column is <code>zone</code>, not <code>start</code>: two stations, oak and elm, share zone 1, and their trips belong in one row.",
    'short_circuit': "<code>and</code> returns its first false operand, or its last operand if all are true; <code>or</code> returns its first true operand, or its last operand if none is. Both stop evaluating as soon as the answer is known, so <code>0 and 1 / 0</code> never divides, and <code>print('a') and 4</code> prints <code>a</code>, gets <code>None</code> (false), and displays nothing more.",
    'short_circuit_f': 'Each call of <code>g</code> prints its argument before returning, so the printed lines show which calls happened: <code>g(0) and g(2)</code> stops after <code>g(0)</code> returns <code>False</code>, and <code>g(2) or g(3)</code> stops after <code>g(2)</code> returns <code>True</code>.',
    'lambda_wwpd': '<code>add(3)</code> returns a function that remembers <code>x = 3</code>. <code>twice(twice(add(1)))</code> applies <code>add(1)</code> four times. <code>get_k</code> looks up <code>k</code> when it is called, not when it is defined, so it sees 20.',
    'lists_ranges': 'Indexing returns an element, which can itself be a list; slicing always returns a new list. <code>in</code> checks the top-level elements only, so <code>3 in t</code> is <code>False</code> although 3 is inside <code>t[1]</code>.',
    'comprehensions': 'A comprehension with two <code>for</code> clauses runs the second loop inside the first, so <code>x</code> changes slowest. The <code>if</code> clause filters before the expression is computed.',
}
