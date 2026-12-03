-- Schema and sample dataset for CS 61A Final Review SQL exercises (E7-E8).

CREATE TABLE students (
  sid INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  track TEXT NOT NULL,
  mentor_sid INTEGER
);

CREATE TABLE assignments (
  aid INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  category TEXT NOT NULL,
  max_pts INTEGER NOT NULL
);

CREATE TABLE submissions (
  sub_id INTEGER PRIMARY KEY,
  sid INTEGER NOT NULL,
  aid INTEGER NOT NULL,
  score INTEGER
);

INSERT INTO students (sid, name, track, mentor_sid) VALUES
  (1, 'Ada', 'systems', NULL),
  (2, 'Ben', 'systems', 1),
  (3, 'Cam', 'theory', 1),
  (4, 'Dia', 'theory', 2),
  (5, 'Eli', 'systems', 1),
  (6, 'Fay', 'theory', 4);

INSERT INTO assignments (aid, title, category, max_pts) VALUES
  (10, 'Lab01', 'lab', 100),
  (11, 'Lab02', 'lab', 100),
  (12, 'HW01',  'hw',  100);

INSERT INTO submissions (sub_id, sid, aid, score) VALUES
  (101, 1, 10, 85),
  (102, 1, 11, 90),
  (103, 1, 12, 80),
  (104, 2, 10, 95),
  (105, 2, 11, 80),
  (106, 2, 12, 88),
  (107, 3, 10, 70),
  (108, 3, 11, NULL),
  (109, 3, 12, 96),
  (110, 4, 10, 82),
  (111, 4, 11, 84),
  (112, 6, 10, 86),
  (113, 6, 11, NULL),
  (114, 6, 12, 75);
