-- State = immutable synthetic trial g, mask of received answers m, premise near.
-- g partitions trials. Only disclosed positions feed the bounds within a trial.
CREATE VIEW verdict AS
WITH RECURSIVE
 pos(n) AS (SELECT 0 UNION ALL SELECT n+1 FROM pos WHERE n<200),
 limits AS (
   SELECT g,m,near,target,
   max(CASE near WHEN 1 THEN target*2-1 ELSE 0 END,
       coalesce(max(CASE WHEN y<target THEN x+1 END),0)) lo,
   min(CASE near WHEN 1 THEN target*2+1 ELSE 200 END,
       coalesce(min(CASE WHEN y>target THEN x-1 END),200)) hi
   FROM stage CROSS JOIN (SELECT 56 target UNION ALL SELECT 69)
   LEFT JOIN seen USING(g,m)
   GROUP BY g,m,near,target
 ),
 points AS (
   SELECT g,m,near,target,n FROM limits JOIN pos ON n BETWEEN lo AND hi
 ),
 counter AS (
   SELECT a.g,a.m,a.near,a.n p,b.n t
   FROM points a JOIN points b USING(g,m,near)
   WHERE a.target=56 AND b.target=69 AND b.n>200-a.n
     AND b.n-a.n BETWEEN 12 AND 24
 ),
 examples AS (
   SELECT c.g,c.m,c.near,min(201*c.p+c.t) AS pair
   FROM counter c JOIN seen u ON c.g=u.g AND c.m=u.m AND c.p=u.x AND u.y=56
   JOIN seen v ON c.g=v.g AND c.m=v.m AND c.t=v.x AND v.y=69
   GROUP BY c.g,c.m,c.near
 )
 SELECT s.g,s.m,s.near,
   CASE WHEN e.pair IS NOT NULL THEN 'witness'
        WHEN EXISTS(SELECT 1 FROM counter c WHERE c.g=s.g AND c.m=s.m AND c.near=s.near)
        THEN 'hold' ELSE 'lead' END answer,e.pair
 FROM stage s LEFT JOIN examples e USING(g,m,near);
