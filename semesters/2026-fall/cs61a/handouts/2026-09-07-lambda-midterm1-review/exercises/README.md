# Week 3 exercises (CS 61A)

Python exercises on lambda expressions, currying, `*args`, and functions that return functions. Every problem is exam level: plan the approach before writing code.

| ID | Function | Objective |
| --- | --- | --- |
| 3.1 | `compose_all` | Compose any number of functions with `*args` and recursion. |
| 3.2 | `safe_pipeline` | Return a function that threads a value through a pipeline and stops at a sentinel. |
| 3.3 | `reverse_curry` | Collect curried arguments in reverse by building up a function instead of a list. |
| 3.4 | `nth_difference` | Return a function that computes a repeated difference with few calls, by expanding it first. |
| 3.5 | `curry_n` | Curry a function of any number of arguments. |
| 3.6 | `longest_run` | Read inputs one call at a time with no lists and no `nonlocal`, keeping every returned function independent. |
| 3.7 | `inverse` | Return a function that inverts an increasing function with a logarithmic number of calls. |

## Setup and checks
Requires Python 3.8+ (standard library only). From this folder run:

    python3 tests.py
    python3 tests.py ../solutions
    python3 -m doctest -v week03.py

The reference solutions are in `../solutions/week03.py`.
