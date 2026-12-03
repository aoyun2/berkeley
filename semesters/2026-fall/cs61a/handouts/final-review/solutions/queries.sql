-- Reference solutions for CS 61A Final Review SQL exercises (E7-E8).

CREATE TABLE e7 AS
  SELECT st.name AS name,
         COUNT(sub.score) AS graded_count,
         SUM(sub.score) AS total_score
  FROM students AS st
  JOIN submissions AS sub ON st.sid = sub.sid
  JOIN assignments AS a ON sub.aid = a.aid
  WHERE a.category = 'lab' AND sub.score IS NOT NULL
  GROUP BY st.sid, st.name
  HAVING COUNT(sub.score) >= 2
  ORDER BY total_score DESC, st.name ASC;

CREATE TABLE e8 AS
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
