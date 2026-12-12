# Week 13 exercises (CS 61A)

Original SQL exercises (E1--E7, E9, and the challenge queries E10 and E11; E9 is stored as table `e8`) on tables, `SELECT`, joins, and aggregation.

## Files
- `data.sql`: creates the base example tables `books` and `loans` (shown in the handout).
- `fixtures.json`: defines all four independent test datasets (`example`, `boundary-and-repeated-members`, `empty`, and `ties-and-shared-loans`).
- `week13.sql`: starter file defining tables `e1` through `e8`; replace each `select 'YOUR QUERY HERE' as unfinished;` with a query.
- `tests.py`: offline SQLite test suite that runs every query independently on all three datasets, checking column names, ordering where required, multiplicity, and untouched source tables.

## Contracts
- `e1(title)`: books with `pages > 260`, ordered by `pages desc, title`.
- `e2(author, n, total)`: authors with at least 2 books, ordered by `author`.
- `e3(member, title, author)`: one row per loan (any order; preserve duplicates).
- `e4(first, second)`: distinct pairs `(first < second)` of books by the same author (any order).
- `e5(member, total)`: member with maximum total loan days (break ties alphabetically by `member`; empty for empty `loans`).
- `e6(author)`: authors whose books were borrowed by at least 2 distinct members (any order).
- `e7(decade, n)`: `(year/10)*10` decade and book count, ordered by `decade`.
- `e8(title)`: titles never borrowed, ordered by `title`; must handle `NULL` values in `loans.title`.
- `e10(member, author)` (challenge): for each member, the author with the largest total days over that member's loans (ties: alphabetically first author), ordered by `member`.
- `e11(first, second)` (challenge): pairs of members (`first < second`) who both borrowed at least two of the same distinct titles (any order).

## Running checks
From this folder (uses Python's built-in `sqlite3`, no install required):

    python3 tests.py
    python3 tests.py ../solutions
