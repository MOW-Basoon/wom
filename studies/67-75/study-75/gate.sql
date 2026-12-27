-- Can the antecedent occur? Can a rival tie or beat B in any such completion?
-- B is index 1. Each active voter may select zero to k distinct people other than self.
CREATE TABLE slots(n,m,k,PRIMARY KEY(n,m,k));
CREATE TEMP TABLE want(n,m,ref,cap);
CREATE TEMP TABLE reach AS
WITH RECURSIVE
r(j) AS (VALUES(0),(2),(3),(4),(5)),
choices(b,t) AS (VALUES(0,0),(0,1),(1,0),(1,1)),
votes(n,m,k,j,i,x,y) AS (
 SELECT n,m,k,j,0,0,0 FROM slots CROSS JOIN r WHERE j<n
 UNION
 SELECT n,m,k,j,i+1,x+b,y+t FROM votes CROSS JOIN choices
 WHERE i<n AND b+t<=k*((m>>i)&1) AND (i<>1 OR b=0) AND (i<>j OR t=0)
)
SELECT n,m,k,MAX(x>=3) can,MAX(x>=3 AND y>=x) bad FROM votes WHERE i=n GROUP BY n,m,k;

CREATE TEMP VIEW gate AS
SELECT w.n,w.m,w.ref,w.cap,
 CASE WHEN w.ref IS NULL OR w.ref<>1 OR w.cap IS NULL OR w.cap NOT IN (0,1,2) THEN 'reject'
      WHEN MIN(bad)<>MAX(bad) THEN 'unknown'
      WHEN MAX(bad)=1 THEN 'counterexample'
      WHEN MAX(can)=0 THEN 'vacuous' ELSE 'valid' END AS status
FROM want w JOIN reach r ON r.n=w.n AND r.m=w.m AND (w.cap=r.k OR w.cap=0 OR w.cap IS NULL OR w.cap NOT IN (1,2))
GROUP BY w.n,w.m,w.ref,w.cap;
