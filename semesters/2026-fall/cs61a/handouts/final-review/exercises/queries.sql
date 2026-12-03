-- Starter file for CS 61A Final Review SQL exercises (E7-E8).
-- Keep source tables (students, assignments, submissions) unmodified.

-- E7: For each student with at least 2 graded (score IS NOT NULL) 'lab' submissions,
-- return columns: name, graded_count, total_score
-- ordered by total_score DESC, name ASC.
CREATE TABLE e7 AS
  SELECT 'YOUR QUERY HERE' AS unfinished;

-- E8: Self-join / subquery transfer.
-- For each (student, mentor) pair where BOTH have at least one graded submission
-- (score IS NOT NULL) and the student's highest graded score across all assignments
-- is strictly greater than the mentor's highest graded score,
-- return columns: mentee, mentor, mentee_max, mentor_max
-- ordered by mentee ASC, mentor ASC.
CREATE TABLE e8 AS
  SELECT 'YOUR QUERY HERE' AS unfinished;
