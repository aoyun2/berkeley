# Week 1 exercises (CS 61A)

Python exercises on expressions, integer arithmetic with `//` and `%`, `min` and `max`, and composition. Every problem is exam level: plan the approach before writing code.

| ID | Function | Objective |
| --- | --- | --- |
| 1.1 | `ceil_div` | Turn floor division into ceiling division, including negative operands. |
| 1.2 | `round_to_multiple` | Round to a multiple with ties going up, using floor division for negative numbers too. |
| 1.3 | `circle_distance` | Measure distance around a circle in both directions with `%`. |
| 1.4 | `second_largest` | Pick out the second largest of four numbers with `min` and `max` alone, in every order of the inputs. |
| 1.5 | `overlap_length` | Combine `min`, `max` and subtraction so one expression covers every way two intervals can sit. |
| 1.6 | `swap_last_two` | Take a number apart with `//` and `%` and put the pieces back in a new order. |
| 1.7 | `clock_after` | Convert to one unit, wrap with `%`, and convert back; reason about `%` on negative numbers. |

## Setup and checks
Requires Python 3.8+ (standard library only). From this folder run:

    python3 tests.py
    python3 tests.py ../solutions
    python3 -m doctest -v week01.py

The reference solutions are in `../solutions/week01.py`.
