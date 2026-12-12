# Week 4 exercises (CS 61A)

Python exercises on recursion and tree recursion. Every problem is exam level: plan the approach before writing code.

| ID | Function | Objective |
| --- | --- | --- |
| 4.1 | `decode_count` | Tree recursion on the last one or two digits, with zeros ruling out choices. |
| 4.2 | `alternating_stairs` | Carry the previous choice in a parameter so the recursion can rule out a repeat. |
| 4.3 | `fewest_squares` | Tree recursion that minimizes instead of counting, with a bound on the next part. |
| 4.4 | `min_moves` | Tree recursion that returns a minimum or None, with a depth limit. |
| 4.5 | `distinct_sums` | Count sums with distinct parts. |
| 4.6 | `longest_increasing_digits` | Find the longest increasing digit sequence that skips digits. |
| 4.7 | `interleaves` | Decide whether one digit sequence merges two others. |

## Setup and checks
Requires Python 3.8+ (standard library only). From this folder run:

    python3 tests.py
    python3 tests.py ../solutions
    python3 -m doctest -v week04.py

The reference solutions are in `../solutions/week04.py`.
