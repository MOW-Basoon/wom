-- Input rows hold fictional paired checks only. No individual response enters the checker.
CREATE TABLE states(z INTEGER PRIMARY KEY, w INTEGER);
CREATE TABLE alternatives(h INTEGER PRIMARY KEY,z INTEGER,f INTEGER,t INTEGER);
CREATE TABLE policies(p INTEGER PRIMARY KEY);
CREATE TABLE bit(x INTEGER PRIMARY KEY);
INSERT INTO bit VALUES(0),(1);
-- All 15 partitions. Labels are canonical in order of first appearance.
CREATE VIEW groups4 AS
 SELECT 16*b.z+4*c.z+d.z AS id,v.z,v.w,
 CASE v.z WHEN 0 THEN 0 WHEN 1 THEN b.z WHEN 2 THEN c.z ELSE d.z END AS receipt
 FROM states b CROSS JOIN states c CROSS JOIN states d CROSS JOIN states v
 WHERE b.z<=1 AND c.z<=1+b.z AND d.z<=1+MAX(b.z,c.z);
CREATE VIEW priors AS
 SELECT id,z,w,receipt,COUNT(*) OVER (PARTITION BY id,receipt) AS old_size FROM groups4;
CREATE VIEW messages AS
 SELECT id,p,x,h,a.z,w,old_size,receipt,
 CASE WHEN x=0 THEN -1 ELSE f END AS target,
 CASE WHEN ((p>>h)&1)=1 THEN t ELSE -1 END AS msg
 FROM priors b JOIN alternatives a ON b.z=a.z CROSS JOIN policies CROSS JOIN bit;
CREATE VIEW risks AS
 WITH cells AS (
 SELECT id,p,x,receipt,target,msg,MAX(old_size) AS n,
 COUNT(DISTINCT z) AS remaining,SUM(w) AS weight
 FROM messages GROUP BY id,p,x,receipt,target,msg)
 SELECT id,p,x,SUM(weight) AS total,SUM(weight*(n>1 AND remaining=1)) AS newly_known
 FROM cells GROUP BY id,p,x;
