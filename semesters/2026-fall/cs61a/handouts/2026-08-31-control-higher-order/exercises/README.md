# Week 2 exercises (CS 61A)

Python exercises on conditional statements, digit `while` loops, and higher-order functions. Every problem is exam level: plan the approach before writing code.

| ID | Function | Objective |
| --- | --- | --- |
| 2.1 | `longest_run_digit` | Track the current block and the best block while walking through digits, with a tie rule. |
| 2.2 | `max_split_product` | Use powers of 10 to try every split of a number into two parts. |
| 2.3 | `smallest_with_digit_sum` | Reason about the shape of the answer when a search would take too long. |
| 2.4 | `digit_map` | Splice multi-digit values into a number, counting the digits each one takes up. |
| 2.5 | `keep_digits` | Rebuild a number digit by digit with a `while` loop, keeping place value straight. |
| 2.6 | `cycle_length` | Find the length of a cycle with a fixed amount of memory and a limited number of calls. |
| 2.7 | `smallest_true` | Find the first integer that works with a logarithmic number of calls. |

## Setup and checks
Requires Python 3.8+ (standard library only). From this folder run:

    python3 tests.py
    python3 tests.py ../solutions
    python3 -m doctest -v week02.py

The reference solutions are in `../solutions/week02.py`.
