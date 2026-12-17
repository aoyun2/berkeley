-- CS 61A Fall 2026 final review: SQL exercises.
-- Run in sqlite3:  .read final_review.sql

-- Long Trips
-- The bike-share tables below record riders and their plans, stations and
-- their fare zones, and trips (who rode, where the trip started, and how long
-- it took). A rider can take many trips; a station can start many trips or
-- none.
-- Create the table long_trips with columns rider and minutes, one row per trip
-- longer than 20 minutes, from the longest to the shortest.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS long_trips;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE long_trips AS
  SELECT rider, minutes FROM trips WHERE minutes > 20 ORDER BY minutes DESC;

-- Trip Zones
-- Create the table trip_zones with columns rider, start and zone: one row for
-- each of the 9 trips, with the zone of its start station. Rows may come in
-- any order; ben's two trips from oak are two rows.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS trip_zones;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE trip_zones AS
  SELECT rider, start, zone FROM trips, stations WHERE start = station;

-- Rider Totals
-- Create the table rider_totals with columns rider, trips (the number of
-- trips) and total (the total minutes), one row per rider who took at least
-- one trip.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS rider_totals;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE rider_totals AS
  SELECT rider, COUNT(*) AS trips, SUM(minutes) AS total FROM trips GROUP BY rider;

-- Busy Starts
-- Create the table busy_starts with columns start and n: one row for each
-- station where at least two trips started, with the number of trips that
-- started there.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS busy_starts;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE busy_starts AS
  SELECT start, COUNT(*) AS n FROM trips GROUP BY start HAVING COUNT(*) >= 2;

-- Minutes by Plan
-- Create the table plan_minutes with columns plan and avg_minutes: for each
-- plan, the average length of the trips taken by riders on that plan, rounded
-- with ROUND(..., 1).
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS plan_minutes;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE plan_minutes AS
  SELECT plan, ROUND(AVG(minutes), 1) AS avg_minutes
    FROM trips, riders WHERE rider = name GROUP BY plan;

-- Shared Start
-- Create the table shared_start with columns first and second: one row for
-- each pair of different riders who both started at least one trip at the same
-- station. Put the alphabetically smaller name in first, and list each pair
-- once, even if the two riders share more than one station.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS shared_start;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE shared_start AS
  SELECT DISTINCT a.rider AS first, b.rider AS second
    FROM trips AS a, trips AS b
    WHERE a.start = b.start AND a.rider < b.rider;

-- No Trips
-- Create the table no_trips with one column name, listing the riders who never
-- took a trip.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS no_trips;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE no_trips AS
  SELECT name FROM riders WHERE name NOT IN (SELECT rider FROM trips);

-- Trips per Zone
-- Create the table zone_trips with columns zone and trips: for each zone in
-- which at least one trip started, the number of such trips, in increasing
-- order of zone.
DROP TABLE IF EXISTS riders; DROP TABLE IF EXISTS stations; DROP TABLE IF EXISTS trips; DROP TABLE IF EXISTS zone_trips;
CREATE TABLE riders AS
  SELECT 'ana' AS name, 'monthly' AS plan UNION
  SELECT 'ben', 'single' UNION
  SELECT 'cy', 'monthly' UNION
  SELECT 'dee', 'single' UNION
  SELECT 'eli', 'monthly';

CREATE TABLE stations AS
  SELECT 'oak' AS station, 1 AS zone UNION
  SELECT 'elm', 1 UNION
  SELECT 'bay', 2 UNION
  SELECT 'pier', 2 UNION
  SELECT 'hill', 3;

CREATE TABLE trips AS
  SELECT 'ana' AS rider, 'oak' AS start, 12 AS minutes UNION ALL
  SELECT 'ana', 'bay', 25 UNION ALL
  SELECT 'ana', 'elm', 9 UNION ALL
  SELECT 'ben', 'oak', 8 UNION ALL
  SELECT 'ben', 'oak', 30 UNION ALL
  SELECT 'cy', 'elm', 15 UNION ALL
  SELECT 'cy', 'bay', 40 UNION ALL
  SELECT 'cy', 'oak', 5 UNION ALL
  SELECT 'dee', 'hill', 22;
CREATE TABLE zone_trips AS
  SELECT zone, COUNT(*) AS trips FROM trips, stations
    WHERE start = station GROUP BY zone ORDER BY zone;

-- Late Night Snack
-- Create a table late with one column, status, containing a sentence for each
-- pizza place that closes at or after snack time, in the form Cheeseboard
-- closes at 23. Use no numbers in the query: snack time comes from the meals
-- table.
-- Hint:
-- Join pizzas with meals, keep the row for the snack, and compare its time
-- with each place's closing time.
DROP TABLE IF EXISTS pizzas; DROP TABLE IF EXISTS meals; DROP TABLE IF EXISTS late;
CREATE TABLE pizzas AS
  SELECT 'Artichoke' AS name, 12 AS open, 15 AS close UNION
  SELECT 'La Val''s'        , 11        , 22          UNION
  SELECT 'Sliver'           , 11        , 20          UNION
  SELECT 'Cheeseboard'      , 16        , 23          UNION
  SELECT 'Emilia''s'        , 13        , 18;

CREATE TABLE meals AS
  SELECT 'breakfast' AS meal, 11 AS time UNION
  SELECT 'lunch'            , 13         UNION
  SELECT 'dinner'           , 19         UNION
  SELECT 'snack'            , 22;
CREATE TABLE late AS
  SELECT name || ' closes at ' || close AS status
    FROM pizzas, meals WHERE meal = 'snack' AND close >= time;

-- Double Pizza
-- Create a table double with columns first, second and name, with one row for
-- each pair of meals more than 6 hours apart and each pizza place that is open
-- for both meals. first is the earlier meal. The rows may be in any order.
-- Hint:
-- Join meals with itself so that each row holds two meals, keep pairs whose
-- times differ by more than 6, then join pizzas and keep places open at both
-- times.
DROP TABLE IF EXISTS pizzas; DROP TABLE IF EXISTS meals; DROP TABLE IF EXISTS double;
CREATE TABLE pizzas AS
  SELECT 'Artichoke' AS name, 12 AS open, 15 AS close UNION
  SELECT 'La Val''s'        , 11        , 22          UNION
  SELECT 'Sliver'           , 11        , 20          UNION
  SELECT 'Cheeseboard'      , 16        , 23          UNION
  SELECT 'Emilia''s'        , 13        , 18;

CREATE TABLE meals AS
  SELECT 'breakfast' AS meal, 11 AS time UNION
  SELECT 'lunch'            , 13         UNION
  SELECT 'dinner'           , 19         UNION
  SELECT 'snack'            , 22;
CREATE TABLE double AS
  SELECT a.meal AS first, b.meal AS second, name
    FROM meals AS a, meals AS b, pizzas
    WHERE b.time - a.time > 6 AND open <= a.time AND b.time <= close;

-- Room Sharing
-- Create a table sharing with columns hall, first and second, with one row for
-- each pair of different courses whose finals are in the same hall. first
-- comes before second alphabetically. The query should work for any contents
-- of finals.
-- Hint:
-- Join finals with itself on equal hall names, and use a strict alphabetical
-- inequality between the two course columns to avoid duplicates and self-
-- pairs.
DROP TABLE IF EXISTS finals; DROP TABLE IF EXISTS sharing;
CREATE TABLE finals AS
  SELECT 'RSF' AS hall, '61A' AS course UNION
  SELECT 'Wheeler'    , '61A'           UNION
  SELECT 'Pimentel'   , '61A'           UNION
  SELECT 'Li Ka Shing', '61A'           UNION
  SELECT 'Stanley'    , '61A'           UNION
  SELECT 'RSF'        , '61B'           UNION
  SELECT 'Wheeler'    , '61B'           UNION
  SELECT 'Morgan'     , '61B'           UNION
  SELECT 'Wheeler'    , '61C'           UNION
  SELECT 'Pimentel'   , '61C'           UNION
  SELECT 'Soda 310'   , '61C'           UNION
  SELECT 'Soda 306'   , '10'            UNION
  SELECT 'RSF'        , '70';
CREATE TABLE sharing AS
  SELECT a.hall, a.course AS first, b.course AS second
    FROM finals AS a, finals AS b
    WHERE a.hall = b.hall AND a.course < b.course;

-- Two Rooms
-- Create a table pairs with one column, rooms, containing a sentence for each
-- pair of different rooms that together have at least 1,000 seats, in the form
-- RSF and Wheeler together have 1600 seats. The two names are in alphabetical
-- order, and the rows are ordered by total seats, most first.
-- Hint:
-- Join sizes with itself using a strict inequality on room names so each
-- unordered pair appears once in alphabetical order, filter on combined
-- capacity, and sort descending by that sum.
DROP TABLE IF EXISTS sizes; DROP TABLE IF EXISTS pairs;
CREATE TABLE sizes AS
  SELECT 'RSF' AS room, 900 AS seats UNION
  SELECT 'Wheeler'    , 700          UNION
  SELECT 'Pimentel'   , 500          UNION
  SELECT 'Li Ka Shing', 300          UNION
  SELECT 'Stanley'    , 300          UNION
  SELECT 'Morgan'     , 100          UNION
  SELECT 'Soda 306'   , 80           UNION
  SELECT 'Soda 310'   , 40           UNION
  SELECT 'Soda 320'   , 30;
CREATE TABLE pairs AS
  SELECT a.room || ' and ' || b.room || ' together have ' || (a.seats + b.seats) || ' seats' AS rooms
    FROM sizes AS a, sizes AS b
    WHERE a.room < b.room AND a.seats + b.seats >= 1000
    ORDER BY a.seats + b.seats DESC;
