-- New records use raw C ('?' for nonresponse) and a separate imputation flag.
CREATE TABLE target(k INTEGER PRIMARY KEY, a TEXT,b TEXT,c TEXT,d TEXT,z INTEGER);
CREATE TABLE old(i INTEGER PRIMARY KEY, v INTEGER, q TEXT, m INTEGER, neg TEXT, pos TEXT);
CREATE VIEW check_old AS
WITH parts AS (
 SELECT i,k,neg IS NOT NULL AND pos IS NOT NULL AS both,
   ((m&16)=0 OR z) AS names,
   ((m&1)=0 OR a='B') AND ((m&2)=0 OR b='-') AND ((m&8)=0 OR d='B')
     AND ((m&4)=0 OR v<>2 OR c='B') AND ((m&16)=0 OR z OR c='-') AS entailed,
   ((m&1)=0 OR a='B') AND ((m&2)=0 OR b='-') AND ((m&8)=0 OR d='B')
     AND ((m&4)=0 OR c=CASE WHEN v=2 THEN 'B' ELSE '?' END) AND ((m&16)=0 OR z) AS raw_matches,
   a IN ('B','?') AND b IN ('-','?') AND d IN ('B','?')
     AND (neg IS NULL OR ((NOT z OR neg='-') AND (c='?' OR neg=c)))
     AND (pos IS NULL OR ((NOT z OR pos='-') AND (c='?' OR pos=c))) AS examples
 FROM old CROSS JOIN target
)
SELECT i,k,names,entailed,raw_matches,examples,
       entailed AND examples AS all_parts,
       CASE WHEN both THEN examples ELSE entailed END AS status_only
FROM parts;

-- Separate oracle. No references from the reuse procedure to this view.
CREATE VIEW recompute AS
WITH letters(x) AS (VALUES ('-'),('A'),('B'),('C'),('D')),
world AS (
 SELECT k,(aa.x='B')+(cc.x='B')+(dd.x='B') AS vb,
        (bb.x='A')+(cc.x='A')+(dd.x='A') AS va,
        (aa.x='C')+(bb.x='C')+(dd.x='C') AS vc,
        (aa.x='D')+(bb.x='D')+(cc.x='D') AS vd
 FROM target t CROSS JOIN letters aa CROSS JOIN letters bb CROSS JOIN letters cc CROSS JOIN letters dd
 WHERE aa.x<>'A' AND bb.x<>'B' AND cc.x<>'C' AND dd.x<>'D'
   AND t.a IN ('?',aa.x) AND t.b IN ('?',bb.x)
   AND t.c IN ('?',cc.x) AND t.d IN ('?',dd.x) AND (NOT t.z OR cc.x='-')
)
SELECT k, COUNT(*) AS feasible, MAX(vb<>2)+2*MAX(vb=2) AS two,
       MAX(vb<=MAX(va,vc,vd))+2*MAX(vb>MAX(va,vc,vd)) AS top
FROM world GROUP BY k;
