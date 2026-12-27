-- Compare responses after a known first field and assigned value.
CREATE TEMP VIEW after_step AS
WITH RECURSIVE small(n) AS (VALUES (0) UNION ALL SELECT n+1 FROM small WHERE n<7),
fields(f,b) AS (VALUES(0,4),(1,2),(2,1)),
post AS (
 SELECT f,(x.n&b)>0 AS v,x.n AS x,a.n AS allowed,
    (x.n=7)*8 + (a.n & (((x.n|4)=7)+2*((x.n|2)=7)+4*((x.n|1)=7))) AS pat
 FROM fields CROSS JOIN small x CROSS JOIN small a
), mapped AS (
 SELECT o.f,o.v,o.allowed a,n.allowed b,o.pat old_code,min(n.pat)=max(n.pat) ok
 FROM post o JOIN post n ON o.f=n.f AND o.x=n.x
 GROUP BY o.f,o.v,o.allowed,n.allowed,o.pat
)
SELECT f,a,b,min(CASE WHEN v=0 THEN ok END) ok0,min(CASE WHEN v=1 THEN ok END) ok1
FROM mapped GROUP BY f,a,b;

-- A bit for each unordered pair, with both directions considered.
CREATE TEMP TABLE rules AS
WITH RECURSIVE all_rules(i) AS (VALUES(0) UNION ALL SELECT i+1 FROM all_rules WHERE i<511)
SELECT i, ((i&10)<>0)+2*((i&68)<>0)+4*((i&160)<>0) support FROM all_rules;
CREATE TEMP TABLE row_tests AS SELECT * FROM after_step;
CREATE UNIQUE INDEX by_pair ON row_tests(f,a,b);
CREATE TEMP VIEW transfer AS
SELECT count(*) changed,sum((b.support&~a.support)=0) initial,
 sum((b.support&~a.support)=0 AND NOT (r.ok0 AND r.ok1 AND p.ok0 AND p.ok1 AND t.ok0 AND t.ok1)) lost,
 sum(r.ok0 AND r.ok1 AND p.ok0 AND p.ok1 AND t.ok0 AND t.ok1) safe_after
FROM rules a CROSS JOIN rules b
JOIN row_tests r ON r.f=0 AND r.a=(a.i&7) AND r.b=(b.i&7)
JOIN row_tests p ON p.f=1 AND p.a=((a.i>>3)&7) AND p.b=((b.i>>3)&7)
JOIN row_tests t ON t.f=2 AND t.a=(a.i>>6) AND t.b=(b.i>>6)
WHERE a.i<>b.i;
