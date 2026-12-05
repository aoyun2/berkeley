-- Reference solutions for CS 61A Final Review SQL exercises (S1-S4).

CREATE TABLE s1 AS
  SELECT st.name AS name,
         COUNT(sub.score) AS graded_count,
         SUM(sub.score) AS total_score
  FROM students AS st
  JOIN submissions AS sub ON st.sid = sub.sid
  JOIN assignments AS a ON sub.aid = a.aid
  WHERE a.title LIKE 'Lab__' AND sub.score IS NOT NULL
  GROUP BY st.sid, st.name
  HAVING COUNT(sub.score) >= 2
  ORDER BY total_score DESC, st.name ASC;

CREATE TABLE s2 AS
  SELECT m.name AS mentee,
         r.name AS mentor,
         MAX(ms.score) AS mentee_max,
         MAX(rs.score) AS mentor_max
  FROM students AS m
  JOIN students AS r ON m.mentor_sid = r.sid
  JOIN submissions AS ms ON m.sid = ms.sid
  JOIN submissions AS rs ON r.sid = rs.sid
  WHERE ms.score IS NOT NULL AND rs.score IS NOT NULL
  GROUP BY m.sid, m.name, r.sid, r.name
  HAVING MAX(ms.score) > MAX(rs.score)
  ORDER BY mentee ASC, mentor ASC;

CREATE TABLE s3 AS
  SELECT s.sid AS sid,
         s.name AS name,
         s.track AS track
  FROM students AS s
  WHERE NOT EXISTS (
    SELECT 1
    FROM students AS m
    WHERE m.mentor_sid = s.sid
  )
  ORDER BY s.sid ASC;

CREATE TABLE s4 AS
  SELECT t1.track AS track,
         t1.sid AS sid,
         t1.name AS name,
         t1.total_graded AS total_graded
  FROM (
SELECT st.sid AS sid,
           st.name AS name,
           st.track AS track,
           SUM(sub.score) AS total_graded
    FROM students AS st
    JOIN submissions AS sub ON st.sid = sub.sid
    WHERE sub.score IS NOT NULL
    GROUP BY st.sid, st.name, st.track
  ) AS t1
  WHERE (
    SELECT COUNT(*)
    FROM (
SELECT st.sid AS sid,
           st.name AS name,
           st.track AS track,
           SUM(sub.score) AS total_graded
    FROM students AS st
    JOIN submissions AS sub ON st.sid = sub.sid
    WHERE sub.score IS NOT NULL
    GROUP BY st.sid, st.name, st.track
    ) AS t2
    WHERE t2.track = t1.track
      AND (
        t2.total_graded > t1.total_graded
        OR (t2.total_graded = t1.total_graded AND t2.sid < t1.sid)
      )
  ) < 2
  ORDER BY t1.track ASC, t1.total_graded DESC, t1.sid ASC;
