-- 0..7 code for each edition. Only 7 passes. Preserve multiplicity.
CREATE TEMP TABLE base AS
WITH RECURSIVE codes(k) AS (VALUES(0) UNION ALL SELECT k+1 FROM codes WHERE k<7),
 catalog(n,s) AS (
 VALUES(0,0) UNION ALL SELECT n+1,s|((k=7)<<n) FROM catalog CROSS JOIN codes WHERE n<4
 ), units AS (SELECT n,s,count(*) weight FROM catalog WHERE n>0 GROUP BY n,s),
 first(n,s,weight,i,rest) AS (SELECT n,s,weight,s&(-s),s&(s-1) FROM units)
SELECT n,s,weight,i|(rest&(-rest)) entry FROM first;

CREATE TEMP VIEW histories AS
WITH ids(b) AS (VALUES(1),(2),(4),(8)), mode(keep) AS (VALUES(0),(1)),
 steps(stage) AS (VALUES(1),(2),(3)), events AS (
 SELECT n,s,weight,entry,a.b i,
        CASE WHEN stage=3 THEN b.b ELSE 0 END j,stage,keep
 FROM base CROSS JOIN ids a CROSS JOIN ids b CROSS JOIN steps CROSS JOIN mode
 WHERE a.b<(1<<n) AND ((stage<3 AND b.b=1) OR (stage=3 AND b.b<(1<<n) AND b.b<>a.b))
 )
SELECT n,i,j,stage,keep,weight,
 CASE WHEN keep THEN entry ELSE entry&~i&~j END packet,
 (s & ~(CASE WHEN stage=1 THEN i ELSE j END))<>0 present
FROM events;
CREATE TEMP VIEW summary AS
WITH buckets AS (
 SELECT stage,keep,n,i,j,packet,sum(weight) w,min(present)<>max(present) ambiguous
 FROM histories GROUP BY stage,keep,n,i,j,packet
)
SELECT stage,keep,count(*) groups_n,sum(ambiguous),sum(w),sum(w*ambiguous)
FROM buckets GROUP BY stage,keep ORDER BY stage,keep;
