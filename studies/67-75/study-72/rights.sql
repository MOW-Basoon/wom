-- Independent response tables for a fixed observed B,-,B,B. Withheld means unconstrained.
CREATE TABLE policies(i INTEGER PRIMARY KEY, ca INTEGER, da INTEGER, cb INTEGER, db INTEGER);
CREATE TABLE truth AS
WITH RECURSIVE slots(m) AS (VALUES(0) UNION ALL SELECT m+1 FROM slots WHERE m<15),
l(x) AS (VALUES('-'),('A'),('B'),('C'),('D')),
world AS (
 SELECT m,(a.x='B')+(c.x='B')+(d.x='B') AS vb,
 (b.x='A')+(c.x='A')+(d.x='A') AS va,
 (a.x='C')+(b.x='C')+(d.x='C') AS vc,
 (a.x='D')+(b.x='D')+(c.x='D') AS vd
 FROM slots CROSS JOIN l a CROSS JOIN l b CROSS JOIN l c CROSS JOIN l d
 WHERE a.x<>'A' AND b.x<>'B' AND c.x<>'C' AND d.x<>'D'
 AND ((m&1)=0 OR a.x='B') AND ((m&2)=0 OR b.x='-')
 AND ((m&4)=0 OR c.x='B') AND ((m&8)=0 OR d.x='B')
), grid AS (
 SELECT m, MAX(vb<>2)+2*MAX(vb=2) AS e, MAX(vb<2)+2*MAX(vb>=2) AS g,
 MAX(vb<=MAX(va,vc,vd))+2*MAX(vb>MAX(va,vc,vd)) AS t
 FROM world GROUP BY m
)
SELECT 'E' AS q,m,e AS result FROM grid UNION ALL
SELECT 'G',m,g FROM grid UNION ALL SELECT 'T',m,t FROM grid;
CREATE VIEW profiles AS
SELECT x.q,x.m AS a,y.m AS b,x.m|y.m AS either,x.m&y.m AS shared
FROM truth x JOIN truth y ON y.q='T'
WHERE x.q IN ('E','G') AND x.m IN (7,11,13,14) AND y.m IN (7,11,13,14)
AND x.result=(SELECT result FROM truth f WHERE f.m=15 AND f.q=x.q)
AND y.result=2;
CREATE TABLE cells AS
SELECT q,i,a,b,either,shared,a&ca AS ax,b&cb AS bx
FROM profiles CROSS JOIN policies WHERE 0;
CREATE VIEW uncertainty AS
SELECT q,i,either,shared,COUNT(DISTINCT ax+16*bx) AS variants,
       COUNT(DISTINCT (ax<>0)+2*(bx<>0)) AS changed_sets
FROM cells GROUP BY q,i,either,shared;
CREATE VIEW audit AS
SELECT c.q,c.i,a,b,ax,bx,x.result,y.result,u.variants,u.changed_sets
FROM cells c JOIN policies p ON c.i=p.i
JOIN truth x ON x.q=c.q AND x.m=15-p.da
JOIN truth y ON y.q='T' AND y.m=15-p.db
JOIN uncertainty u ON u.q=c.q AND u.i=c.i AND u.either=c.either AND u.shared=c.shared;
