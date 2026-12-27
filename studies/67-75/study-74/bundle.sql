-- Keep one common usable row for the three questions.
CREATE TEMP TABLE triples AS
SELECT s,visible,usable,MAX(CASE WHEN q='E' THEN verdict END) e,
       MAX(CASE WHEN q='G' THEN verdict END) g,MAX(CASE WHEN q='T' THEN verdict END) t
FROM issuer GROUP BY s,visible,usable;
CREATE TEMP TABLE outcomes AS
WITH a(k) AS (VALUES(1),(2),(3))
SELECT s,visible,x.k||y.k||z.k AS claim,
       MAX(e=x.k) AND MAX(g=y.k) AND MAX(t=z.k) AS ones,
       MAX(e=x.k AND g=y.k) AND MAX(e=x.k AND t=z.k) AND MAX(g=y.k AND t=z.k) AS pairs,
       MAX(e=x.k AND g=y.k AND t=z.k) AS possible,
       MIN(e=x.k AND g=y.k AND t=z.k) AS certain
FROM triples CROSS JOIN a x CROSS JOIN a y CROSS JOIN a z
GROUP BY s,visible,x.k,y.k,z.k;
