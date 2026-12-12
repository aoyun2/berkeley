-- CS 61A Fall 2026 final review: SQL exercises.
-- Run in sqlite3:  .read final_review.sql

-- By Parent Height (Homework 9, Q1): https://cs61a.org/fa26/hw/hw09/
-- Create a table by_parent_height with one column, child, that lists the names
-- of all dogs that have a parent, ordered by the height of the parent from
-- tallest to shortest. Dogs whose parents have the same height may appear in
-- any order.
-- For example, hank's parent daisy has height 46, the tallest of all parents,
-- so hank comes first.
-- Hint:
-- Join parents with dogs on the parent's name, then order by that dog's
-- height.
DROP TABLE IF EXISTS parents; DROP TABLE IF EXISTS dogs; DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS by_parent_height;
CREATE TABLE parents AS
  SELECT "ace" AS parent, "bella" AS child UNION
  SELECT "ace"          , "charlie"        UNION
  SELECT "daisy"        , "hank"           UNION
  SELECT "finn"         , "ace"            UNION
  SELECT "finn"         , "daisy"          UNION
  SELECT "finn"         , "ginger"         UNION
  SELECT "ellie"        , "finn";

CREATE TABLE dogs AS
  SELECT "ace" AS name, "long" AS fur, 26 AS height UNION
  SELECT "bella"      , "short"      , 52           UNION
  SELECT "charlie"    , "long"       , 47           UNION
  SELECT "daisy"      , "long"       , 46           UNION
  SELECT "ellie"      , "short"      , 35           UNION
  SELECT "finn"       , "curly"      , 32           UNION
  SELECT "ginger"     , "short"      , 28           UNION
  SELECT "hank"       , "curly"      , 31;

CREATE TABLE sizes AS
  SELECT "toy" AS size, 24 AS min, 28 AS max UNION
  SELECT "mini"       , 28       , 35        UNION
  SELECT "medium"     , 35       , 45        UNION
  SELECT "standard"   , 45       , 60;
-- The size of each dog
CREATE TABLE by_parent_height AS
  SELECT child FROM parents, dogs WHERE name = parent ORDER BY height DESC;

-- Size of Dogs (Homework 9, Q2): https://cs61a.org/fa26/hw/hw09/
-- The sizes table describes size classes: a dog belongs to a class if its
-- height is greater than min and less than or equal to max.
-- Create a table size_of_dogs with columns name and size that gives the size
-- class of every dog.
DROP TABLE IF EXISTS parents; DROP TABLE IF EXISTS dogs; DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS size_of_dogs;
CREATE TABLE parents AS
  SELECT "ace" AS parent, "bella" AS child UNION
  SELECT "ace"          , "charlie"        UNION
  SELECT "daisy"        , "hank"           UNION
  SELECT "finn"         , "ace"            UNION
  SELECT "finn"         , "daisy"          UNION
  SELECT "finn"         , "ginger"         UNION
  SELECT "ellie"        , "finn";

CREATE TABLE dogs AS
  SELECT "ace" AS name, "long" AS fur, 26 AS height UNION
  SELECT "bella"      , "short"      , 52           UNION
  SELECT "charlie"    , "long"       , 47           UNION
  SELECT "daisy"      , "long"       , 46           UNION
  SELECT "ellie"      , "short"      , 35           UNION
  SELECT "finn"       , "curly"      , 32           UNION
  SELECT "ginger"     , "short"      , 28           UNION
  SELECT "hank"       , "curly"      , 31;

CREATE TABLE sizes AS
  SELECT "toy" AS size, 24 AS min, 28 AS max UNION
  SELECT "mini"       , 28       , 35        UNION
  SELECT "medium"     , 35       , 45        UNION
  SELECT "standard"   , 45       , 60;
CREATE TABLE size_of_dogs AS
  SELECT name, size FROM dogs, sizes WHERE height > min AND height <= max;

-- Sentences (Homework 9, Q3): https://cs61a.org/fa26/hw/hw09/
-- Two dogs are siblings if they have the same parent. Create a table sentences
-- with one sentence for each pair of siblings of the same size, in the form
-- shown in the comment in the starter code. Each pair appears once, with the
-- names in alphabetical order.
-- A helper table siblings with one row per pair of siblings makes this easier;
-- the sizes come from the logic of the previous question.
-- Hint:
-- Join parents with itself, using AS to name the two copies, and keep pairs
-- whose first name comes alphabetically before the second; this drops a dog
-- paired with itself and keeps one order of each pair. || joins strings.
DROP TABLE IF EXISTS parents; DROP TABLE IF EXISTS dogs; DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS size_of_dogs; DROP TABLE IF EXISTS siblings; DROP TABLE IF EXISTS sentences;
CREATE TABLE parents AS
  SELECT "ace" AS parent, "bella" AS child UNION
  SELECT "ace"          , "charlie"        UNION
  SELECT "daisy"        , "hank"           UNION
  SELECT "finn"         , "ace"            UNION
  SELECT "finn"         , "daisy"          UNION
  SELECT "finn"         , "ginger"         UNION
  SELECT "ellie"        , "finn";

CREATE TABLE dogs AS
  SELECT "ace" AS name, "long" AS fur, 26 AS height UNION
  SELECT "bella"      , "short"      , 52           UNION
  SELECT "charlie"    , "long"       , 47           UNION
  SELECT "daisy"      , "long"       , 46           UNION
  SELECT "ellie"      , "short"      , 35           UNION
  SELECT "finn"       , "curly"      , 32           UNION
  SELECT "ginger"     , "short"      , 28           UNION
  SELECT "hank"       , "curly"      , 31;

CREATE TABLE sizes AS
  SELECT "toy" AS size, 24 AS min, 28 AS max UNION
  SELECT "mini"       , 28       , 35        UNION
  SELECT "medium"     , 35       , 45        UNION
  SELECT "standard"   , 45       , 60;
CREATE TABLE size_of_dogs AS SELECT name, size FROM dogs, sizes WHERE height > min AND height <= max;
-- [The two siblings, X and Y, have the same size: SIZE]
-- Write a query for siblings first, with the two names of each pair in alphabetical order.
CREATE TABLE siblings AS
  SELECT a.child AS first, b.child AS second
    FROM parents AS a, parents AS b
    WHERE a.parent = b.parent AND a.child < b.child;

CREATE TABLE sentences AS
  SELECT "The two siblings, " || first || " and " || second || ", have the same size: " || x.size
    FROM siblings, size_of_dogs AS x, size_of_dogs AS y
    WHERE first = x.name AND second = y.name AND x.size = y.size;

-- Low Variance (Homework 9, Q4): https://cs61a.org/fa26/hw/hw09/
-- Create a table low_variance with columns fur and height_range, with one row
-- for each fur type in which every dog's height is within 30% of the average
-- height of dogs with that fur (that is, between 0.7 and 1.3 times the
-- average, inclusive). height_range is the tallest height minus the shortest
-- height for that fur.
-- For example, the long-haired dogs average about 39.7, so the allowed range
-- is about 27.8 to 51.6, and ace at 26 is outside it; long fur does not
-- qualify.
-- Hint:
-- Group by fur. A HAVING clause can compare MIN(height) and MAX(height) with
-- multiples of AVG(height).
DROP TABLE IF EXISTS parents; DROP TABLE IF EXISTS dogs; DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS low_variance;
CREATE TABLE parents AS
  SELECT "ace" AS parent, "bella" AS child UNION
  SELECT "ace"          , "charlie"        UNION
  SELECT "daisy"        , "hank"           UNION
  SELECT "finn"         , "ace"            UNION
  SELECT "finn"         , "daisy"          UNION
  SELECT "finn"         , "ginger"         UNION
  SELECT "ellie"        , "finn";

CREATE TABLE dogs AS
  SELECT "ace" AS name, "long" AS fur, 26 AS height UNION
  SELECT "bella"      , "short"      , 52           UNION
  SELECT "charlie"    , "long"       , 47           UNION
  SELECT "daisy"      , "long"       , 46           UNION
  SELECT "ellie"      , "short"      , 35           UNION
  SELECT "finn"       , "curly"      , 32           UNION
  SELECT "ginger"     , "short"      , 28           UNION
  SELECT "hank"       , "curly"      , 31;

CREATE TABLE sizes AS
  SELECT "toy" AS size, 24 AS min, 28 AS max UNION
  SELECT "mini"       , 28       , 35        UNION
  SELECT "medium"     , 35       , 45        UNION
  SELECT "standard"   , 45       , 60;
CREATE TABLE low_variance AS
  SELECT fur, MAX(height) - MIN(height) FROM dogs GROUP BY fur
    HAVING MIN(height) >= 0.7 * AVG(height) AND MAX(height) <= 1.3 * AVG(height);

-- Open Early (Lab 10, Q1): https://cs61a.org/fa26/labs/lab10/
-- Lunch is before 1pm. Create a table opening with one column, name, listing
-- the pizza places that open before 13 o'clock, in reverse alphabetical order.
-- Hint:
-- ORDER BY name DESC sorts in reverse alphabetical order.
DROP TABLE IF EXISTS pizzas; DROP TABLE IF EXISTS opening;
CREATE TABLE pizzas AS
  SELECT "Artichoke" AS name, 12 AS open, 15 AS close UNION
  SELECT "La Val's"         , 11        , 22          UNION
  SELECT "Sliver"           , 11        , 20          UNION
  SELECT "Cheeseboard"      , 16        , 23          UNION
  SELECT "Emilia's"         , 13        , 18;
CREATE TABLE opening AS
  SELECT name FROM pizzas WHERE open < 13 ORDER BY name DESC;

-- Study Session (Lab 10, Q2): https://cs61a.org/fa26/labs/lab10/
-- A study session at a pizza place runs from when it opens until 14 o'clock.
-- Create a table study with columns name and duration for every pizza place
-- that opens before 14 o'clock, where duration is the number of hours from
-- opening until 14. The rows may be in any order.
-- Hint:
-- The duration is arithmetic on the open column, named with AS duration.
DROP TABLE IF EXISTS pizzas; DROP TABLE IF EXISTS study;
CREATE TABLE pizzas AS
  SELECT "Artichoke" AS name, 12 AS open, 15 AS close UNION
  SELECT "La Val's"         , 11        , 22          UNION
  SELECT "Sliver"           , 11        , 20          UNION
  SELECT "Cheeseboard"      , 16        , 23          UNION
  SELECT "Emilia's"         , 13        , 18;
CREATE TABLE study AS
  SELECT name, 14 - open AS duration FROM pizzas WHERE open < 14;

-- Late Night Snack (Discussion 11, Q1): https://cs61a.org/fa26/discussions/disc11/
-- Create a table late with one column, status, containing a sentence for each
-- pizza place that closes at or after snack time, in the form Cheeseboard
-- closes at 23. Use no numbers in the query: snack time comes from the meals
-- table.
-- Hint:
-- Join pizzas with meals, keep the row for the snack, and compare its time
-- with each place's closing time.
DROP TABLE IF EXISTS pizzas; DROP TABLE IF EXISTS meals; DROP TABLE IF EXISTS late;
CREATE TABLE pizzas AS
  SELECT "Artichoke" AS name, 12 AS open, 15 AS close UNION
  SELECT "La Val's"         , 11        , 22          UNION
  SELECT "Sliver"           , 11        , 20          UNION
  SELECT "Cheeseboard"      , 16        , 23          UNION
  SELECT "Emilia's"         , 13        , 18;

CREATE TABLE meals AS
  SELECT "breakfast" AS meal, 11 AS time UNION
  SELECT "lunch"            , 13         UNION
  SELECT "dinner"           , 19         UNION
  SELECT "snack"            , 22;
CREATE TABLE late AS
  SELECT name || " closes at " || close AS status
    FROM pizzas, meals WHERE meal = "snack" AND close >= time;

-- Double Pizza (Discussion 11, Q2): https://cs61a.org/fa26/discussions/disc11/
-- Create a table double with columns first, second and name, with one row for
-- each pair of meals more than 6 hours apart and each pizza place that is open
-- for both meals. first is the earlier meal. The rows may be in any order.
-- Hint:
-- Join meals with itself so that each row holds two meals, keep pairs whose
-- times differ by more than 6, then join pizzas and keep places open at both
-- times.
DROP TABLE IF EXISTS pizzas; DROP TABLE IF EXISTS meals; DROP TABLE IF EXISTS double;
CREATE TABLE pizzas AS
  SELECT "Artichoke" AS name, 12 AS open, 15 AS close UNION
  SELECT "La Val's"         , 11        , 22          UNION
  SELECT "Sliver"           , 11        , 20          UNION
  SELECT "Cheeseboard"      , 16        , 23          UNION
  SELECT "Emilia's"         , 13        , 18;

CREATE TABLE meals AS
  SELECT "breakfast" AS meal, 11 AS time UNION
  SELECT "lunch"            , 13         UNION
  SELECT "dinner"           , 19         UNION
  SELECT "snack"            , 22;
CREATE TABLE double AS
  SELECT a.meal AS first, b.meal AS second, name
    FROM meals AS a, meals AS b, pizzas
    WHERE b.time - a.time > 6 AND open <= a.time AND b.time <= close;

-- Room Sharing (Discussion 11, Q3): https://cs61a.org/fa26/discussions/disc11/
-- Create a table sharing with columns hall, first and second, with one row for
-- each pair of different courses whose finals are in the same hall. first
-- comes before second alphabetically. The query should work for any contents
-- of finals.
-- Hint:
-- Join finals with itself on the hall. Requiring a.course < b.course both
-- removes a course paired with itself and keeps one order of each pair.
DROP TABLE IF EXISTS finals; DROP TABLE IF EXISTS sharing;
CREATE TABLE finals AS
  SELECT "RSF" AS hall, "61A" AS course UNION
  SELECT "Wheeler"    , "61A"           UNION
  SELECT "Pimentel"   , "61A"           UNION
  SELECT "Li Ka Shing", "61A"           UNION
  SELECT "Stanley"    , "61A"           UNION
  SELECT "RSF"        , "61B"           UNION
  SELECT "Wheeler"    , "61B"           UNION
  SELECT "Morgan"     , "61B"           UNION
  SELECT "Wheeler"    , "61C"           UNION
  SELECT "Pimentel"   , "61C"           UNION
  SELECT "Soda 310"   , "61C"           UNION
  SELECT "Soda 306"   , "10"            UNION
  SELECT "RSF"        , "70";
CREATE TABLE sharing AS
  SELECT a.hall, a.course AS first, b.course AS second
    FROM finals AS a, finals AS b
    WHERE a.hall = b.hall AND a.course < b.course;

-- Two Rooms (Discussion 11, Q4): https://cs61a.org/fa26/discussions/disc11/
-- Create a table pairs with one column, rooms, containing a sentence for each
-- pair of different rooms that together have at least 1,000 seats, in the form
-- RSF and Wheeler together have 1600 seats. The two names are in alphabetical
-- order, and the rows are ordered by total seats, most first.
-- Hint:
-- Join sizes with itself, keeping a.room < b.room. The total a.seats + b.seats
-- appears in the WHERE clause and in ORDER BY.
DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS pairs;
CREATE TABLE sizes AS
  SELECT "RSF" AS room, 900 AS seats UNION
  SELECT "Wheeler"    , 700          UNION
  SELECT "Pimentel"   , 500          UNION
  SELECT "Li Ka Shing", 300          UNION
  SELECT "Stanley"    , 300          UNION
  SELECT "Morgan"     , 100          UNION
  SELECT "Soda 306"   , 80           UNION
  SELECT "Soda 310"   , 40           UNION
  SELECT "Soda 320"   , 30;
CREATE TABLE pairs AS
  SELECT a.room || " and " || b.room || " together have " || (a.seats + b.seats) || " seats" AS rooms
    FROM sizes AS a, sizes AS b
    WHERE a.room < b.room AND a.seats + b.seats >= 1000
    ORDER BY a.seats + b.seats DESC;

-- Total Seats (Lab 11, Q4): https://cs61a.org/fa26/labs/lab11/
-- Create a table seats with columns course and total, with one row for each
-- course whose final uses at least two rooms, where total is the number of
-- seats in all of that course's rooms.
-- Hint:
-- Join finals with sizes on the room, group by course, and keep groups with at
-- least two rows.
DROP TABLE IF EXISTS finals; DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS seats;
CREATE TABLE finals AS
  SELECT "RSF" AS hall, "61A" AS course UNION
  SELECT "Wheeler"    , "61A"           UNION
  SELECT "Pimentel"   , "61A"           UNION
  SELECT "Li Ka Shing", "61A"           UNION
  SELECT "Stanley"    , "61A"           UNION
  SELECT "RSF"        , "61B"           UNION
  SELECT "Wheeler"    , "61B"           UNION
  SELECT "Morgan"     , "61B"           UNION
  SELECT "Wheeler"    , "61C"           UNION
  SELECT "Pimentel"   , "61C"           UNION
  SELECT "Soda 310"   , "61C"           UNION
  SELECT "Soda 306"   , "10"            UNION
  SELECT "RSF"        , "70";

CREATE TABLE sizes AS
  SELECT "RSF" AS room, 900 AS seats UNION
  SELECT "Wheeler"    , 700          UNION
  SELECT "Pimentel"   , 500          UNION
  SELECT "Li Ka Shing", 300          UNION
  SELECT "Stanley"    , 300          UNION
  SELECT "Morgan"     , 100          UNION
  SELECT "Soda 306"   , 80           UNION
  SELECT "Soda 310"   , 40           UNION
  SELECT "Soda 320"   , 30;
CREATE TABLE seats AS
  SELECT course, SUM(seats) AS total FROM finals, sizes
    WHERE hall = room GROUP BY course HAVING COUNT(*) > 1;

-- Shared Rooms (Lab 11, Q5): https://cs61a.org/fa26/labs/lab11/
-- Create a table shared with columns course and shared, with one row for each
-- course that uses a room also used by a different course. shared is the
-- number of that course's rooms that some other course also uses.
-- For example, 61B's final is in RSF, Wheeler and Morgan; RSF and Wheeler are
-- also used by other courses, so 61B's shared value is 2.
-- Hint:
-- Join finals with itself on the hall, for different courses, and group by the
-- first course. A hall shared with several courses must be counted once: use
-- COUNT(DISTINCT ...).
DROP TABLE IF EXISTS finals; DROP TABLE IF EXISTS shared;
CREATE TABLE finals AS
  SELECT "RSF" AS hall, "61A" AS course UNION
  SELECT "Wheeler"    , "61A"           UNION
  SELECT "Pimentel"   , "61A"           UNION
  SELECT "Li Ka Shing", "61A"           UNION
  SELECT "Stanley"    , "61A"           UNION
  SELECT "RSF"        , "61B"           UNION
  SELECT "Wheeler"    , "61B"           UNION
  SELECT "Morgan"     , "61B"           UNION
  SELECT "Wheeler"    , "61C"           UNION
  SELECT "Pimentel"   , "61C"           UNION
  SELECT "Soda 310"   , "61C"           UNION
  SELECT "Soda 306"   , "10"            UNION
  SELECT "RSF"        , "70";
CREATE TABLE shared AS
  SELECT a.course, COUNT(DISTINCT a.hall) AS shared FROM finals AS a, finals AS b
    WHERE a.hall = b.hall AND a.course != b.course GROUP BY a.course;
