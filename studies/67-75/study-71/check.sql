-- Same ordered slots as Python. Every 2-bit owner is the sum of tags 1 (two), 2 (top).
CREATE TABLE received(i INTEGER PRIMARY KEY,v INTEGER,a TEXT,b TEXT,c TEXT,d TEXT,
  ia INTEGER,ib INTEGER,ic INTEGER,id INTEGER,ua INTEGER,ub INTEGER,uc INTEGER,ud INTEGER);
CREATE TABLE examples(v INTEGER,q INTEGER,w TEXT,PRIMARY KEY(v,q,w));
CREATE VIEW links AS
WITH questions(q) AS (VALUES(1),(2))
SELECT i,q, (ia=0 AND (ua&q)<>0)+2*(ib=0 AND (ub&q)<>0)
  +4*(ic=0 AND (uc&q)<>0)+8*(id=0 AND (ud&q)<>0) AS invalid
FROM received CROSS JOIN questions;

CREATE TABLE answers AS
WITH l(x) AS (VALUES('-'),('A'),('B'),('C'),('D')),
world AS (
 SELECT p.x AS a,r.x AS b,s.x AS c,t.x AS d,
        (p.x='B')+(s.x='B')+(t.x='B') AS vb,
        (r.x='A')+(s.x='A')+(t.x='A') AS va,
        (p.x='C')+(r.x='C')+(t.x='C') AS vc,
        (p.x='D')+(r.x='D')+(s.x='D') AS vd
 FROM l p CROSS JOIN l r CROSS JOIN l s CROSS JOIN l t
 WHERE p.x<>'A' AND r.x<>'B' AND s.x<>'C' AND t.x<>'D'
)
SELECT a,b,c,d,vb=2 AS two,vb>MAX(va,vc,vd) AS top FROM world;
CREATE VIEW recomputed AS
SELECT r.i,MAX(NOT two)+2*MAX(two) AS t,MAX(NOT top)+2*MAX(top) AS u
FROM received r JOIN answers w
 ON r.a IN ('?',w.a) AND r.b IN ('?',w.b) AND r.c IN ('?',w.c) AND r.d IN ('?',w.d)
GROUP BY r.i;
CREATE VIEW still_examples AS
SELECT r.i,q,MIN(a IN ('?',substr(w,1,1)) AND b IN ('?',substr(w,2,1))
  AND c IN ('?',substr(w,3,1)) AND d IN ('?',substr(w,4,1))) AS available
FROM received r JOIN examples USING(v) GROUP BY r.i,q;
CREATE VIEW verdict AS
SELECT i,q,invalid,CASE q WHEN 1 THEN t ELSE u END AS status,available
FROM links JOIN recomputed USING(i) JOIN still_examples USING(i,q);
