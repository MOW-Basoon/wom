-- A recipient is given the pattern and visible values, never a specific hidden row.
CREATE TABLE layouts(s TEXT PRIMARY KEY);
CREATE TABLE worlds AS
WITH l(x) AS (VALUES('-'),('A'),('B'),('C'),('D')),
votes AS (
 SELECT a.x AS a,b.x AS b,c.x AS c,d.x AS d,
 (a.x='B')+(c.x='B')+(d.x='B') AS vb,
 (b.x='A')+(c.x='A')+(d.x='A') AS va,
 (a.x='C')+(b.x='C')+(d.x='C') AS vc,
 (a.x='D')+(b.x='D')+(c.x='D') AS vd
 FROM l a CROSS JOIN l b CROSS JOIN l c CROSS JOIN l d
 WHERE a.x<>'A' AND b.x<>'B' AND c.x<>'C' AND d.x<>'D'
)
SELECT a,b,c,d,vb=2 AS e,vb>=2 AS g,vb>MAX(va,vc,vd) AS t FROM votes;

CREATE VIEW versions AS
SELECT s,
 (CASE substr(s,1,1) WHEN 'V' THEN a ELSE '?' END)||
 (CASE substr(s,2,1) WHEN 'V' THEN b ELSE '?' END)||
 (CASE substr(s,3,1) WHEN 'V' THEN c ELSE '?' END)||
 (CASE substr(s,4,1) WHEN 'V' THEN d ELSE '?' END) AS visible,
 (CASE substr(s,1,1) WHEN 'D' THEN '?' ELSE a END)||
 (CASE substr(s,2,1) WHEN 'D' THEN '?' ELSE b END)||
 (CASE substr(s,3,1) WHEN 'D' THEN '?' ELSE c END)||
 (CASE substr(s,4,1) WHEN 'D' THEN '?' ELSE d END) AS usable,
 q,CASE q WHEN 'E' THEN e WHEN 'G' THEN g ELSE t END AS truth
FROM worlds CROSS JOIN layouts CROSS JOIN (SELECT 'E' AS q UNION ALL SELECT 'G' UNION ALL SELECT 'T');
CREATE VIEW issuer AS
SELECT q,s,visible,usable,MAX(NOT truth)+2*MAX(truth) AS verdict
FROM versions GROUP BY q,s,visible,usable;
CREATE VIEW recipient AS
SELECT q,s,visible,MAX((verdict&1)>0)+2*MAX((verdict&2)>0) AS flat,
       SUM(DISTINCT (1<<(verdict-1))) AS possible,COUNT(*) AS records
FROM issuer GROUP BY q,s,visible;
CREATE VIEW checks AS
WITH claims(c) AS (VALUES(1),(2),(3))
SELECT q,s,visible,usable,verdict,flat,possible,c,
       CASE WHEN possible=(1<<(c-1)) THEN 'certified'
            WHEN (possible&(1<<(c-1)))=0 THEN 'refuted'
            ELSE 'unresolved' END AS result
FROM issuer JOIN recipient USING(q,s,visible) CROSS JOIN claims;

CREATE VIEW only_counts AS
SELECT q,visible,length(s)-length(replace(s,'H','')) AS h,
       SUM(DISTINCT (1<<(verdict-1))) AS possible
FROM issuer GROUP BY q,visible,h;
