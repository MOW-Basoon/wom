-- The policy scores are recomputed from the synthetic partitions before insertion.
CREATE TABLE answer(k INTEGER, p INTEGER, x INTEGER, ok INTEGER, PRIMARY KEY (k,p,x));
CREATE VIEW classes AS SELECT x,p,SUM(ok*(1<<k)) AS support FROM answer GROUP BY x,p;
CREATE VIEW representative AS
 SELECT x,MIN(p) AS p,support FROM classes GROUP BY x,support HAVING MIN(support)<>32767;
CREATE VIEW distinguishes AS
 SELECT a.x,a.p,a.k AS l,b.k AS r
 FROM representative v JOIN answer a USING(x,p)
 JOIN answer b ON a.p=b.p AND a.x=b.x AND a.k<b.k WHERE a.ok<>b.ok;
CREATE TABLE picked(x INTEGER,p INTEGER,PRIMARY KEY(x,p));
CREATE VIEW pattern AS
 SELECT x,k,SUM(ok*(1<<slot)) AS bits
 FROM answer JOIN (
 SELECT x,p,ROW_NUMBER() OVER(PARTITION BY x ORDER BY p)-1 AS slot FROM picked)
 USING(x,p) GROUP BY x,k;
CREATE VIEW loss AS
 SELECT a.x,a.k AS l,b.k AS r,a.bits,b.bits AS alternative
 FROM pattern a JOIN pattern b ON a.x=b.x AND a.k<b.k;
