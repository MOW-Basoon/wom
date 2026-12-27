-- The source has one answer for each partition and policy for a fixed context.
CREATE TABLE source(k INTEGER,p INTEGER,ok INTEGER,PRIMARY KEY (k,p));
CREATE TABLE chosen(slot INTEGER PRIMARY KEY,p INTEGER);
CREATE VIEW columns_by_policy AS
 SELECT p,SUM(ok<<k) AS support FROM source GROUP BY p;
CREATE VIEW replies AS
 SELECT slot,p,k,ok,support FROM chosen JOIN source USING(p) JOIN columns_by_policy USING(p);
CREATE VIEW gap AS
 SELECT a.k AS l,b.k AS r,
        COUNT(*) AS positions,COUNT(DISTINCT a.p) AS policies,COUNT(DISTINCT a.support) AS types
 FROM replies a JOIN replies b ON a.slot=b.slot AND a.k<b.k
 WHERE a.ok<>b.ok GROUP BY a.k,b.k;
CREATE VIEW drop_one AS
 WITH patterns AS (
    SELECT d.slot AS missing,r.k,SUM(r.ok<<r.slot) AS reply
    FROM chosen d CROSS JOIN replies r WHERE d.slot<>r.slot GROUP BY d.slot,r.k)
 SELECT missing,COUNT(DISTINCT reply) FROM patterns GROUP BY missing;
