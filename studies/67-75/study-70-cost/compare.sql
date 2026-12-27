CREATE VIEW cost AS
SELECT *, ((m&1)>0)+((m&2)>0)+((m&4)>0)+((m&8)>0)+((m&16)>0) AS fields,
       (neg IS NOT NULL)+(pos IS NOT NULL) AS cases_n FROM old;
CREATE VIEW eligible AS
SELECT g,idx,x.i AS i
FROM registered r JOIN cost b ON b.i=r.idx JOIN cost x
ON b.v=x.v AND b.q=x.q AND b.fields=x.fields AND b.cases_n=x.cases_n;

CREATE TEMP TABLE counts AS
SELECT g,e.i,SUM(x.status_only) AS n,
       SUM(x.status_only AND NOT b.status_only) AS gained,
       SUM(b.status_only AND NOT x.status_only) AS lost
FROM eligible e JOIN check_old x ON x.i=e.i JOIN check_old b ON b.i=e.idx AND b.k=x.k
GROUP BY g,e.i;

CREATE TEMP VIEW scores AS
SELECT a.i AS a,b.i AS b,c.i AS c,d.i AS d,e.i AS e,f.i AS f,
       a.n+b.n+c.n+d.n+e.n+f.n,
       a.gained+b.gained+c.gained+d.gained+e.gained+f.gained,
       a.lost+b.lost+c.lost+d.lost+e.lost+f.lost
FROM counts a CROSS JOIN counts b CROSS JOIN counts c CROSS JOIN counts d CROSS JOIN counts e CROSS JOIN counts f
WHERE a.g=0 AND b.g=1 AND c.g=2 AND d.g=3 AND e.g=4 AND f.g=5;
