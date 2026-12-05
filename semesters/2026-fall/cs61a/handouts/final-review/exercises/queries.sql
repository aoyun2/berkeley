-- Starter file for CS 61A Final Review SQL exercises (S1-S4).
-- Keep source tables (students, assignments, submissions) unmodified.

-- S1: For each student with at least 2 graded (score IS NOT NULL) submissions whose assignment title matches LIKE 'Lab__',
-- return columns: name, graded_count, total_score
-- ordered by total_score DESC, name ASC.
CREATE TABLE s1 AS
  SELECT 'YOUR QUERY HERE' AS unfinished;

-- S2: Self-join / aggregation transfer.
-- For each (student, mentor) pair where BOTH have at least one graded submission
-- (score IS NOT NULL) and the student's highest graded score across all assignments
-- is strictly greater than the mentor's highest graded score,
-- return columns: mentee, mentor, mentee_max, mentor_max
-- ordered by mentee ASC, mentor ASC.
CREATE TABLE s2 AS
  SELECT 'YOUR QUERY HERE' AS unfinished;

-- S3: NULL-safe anti-join.
-- Return columns: sid, name, track
-- for every student who does NOT mentor any other student (never appears as mentor_sid),
-- ordered by sid ASC. (Must remain accurate even when mentor_sid contains NULL!)
CREATE TABLE s3 AS
  SELECT 'YOUR QUERY HERE' AS unfinished;

-- S4: Top-2 per track with deterministic tie-breaking.
-- Using only graded submissions (score IS NOT NULL), compute each student's
-- total_graded across all assignments (exclude students with 0 graded submissions).
-- Keep the top 2 students per track ranked by total_graded DESC, sid ASC.
-- Return columns: track, sid, name, total_graded
-- ordered by track ASC, total_graded DESC, sid ASC.
CREATE TABLE s4 AS
  SELECT 'YOUR QUERY HERE' AS unfinished;
