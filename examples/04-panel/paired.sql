-- SQL engine for every fully specified metadata triple. Rebuild from raw rows.
-- The two NULL identifiers are joined only under an explicit link hypothesis.
WITH
  bits(v) AS (VALUES (0), (1)),
  hypotheses(same, early, late) AS (
    SELECT x.v, y.v, z.v FROM bits x CROSS JOIN bits y CROSS JOIN bits z
  ),
  counts AS (
    SELECT a.sample, h.same, h.early, h.late, count(*) AS n,
           sum(CASE WHEN b.answer=h.late THEN 1 ELSE 0 END)
           - sum(CASE WHEN a.answer=h.early THEN 1 ELSE 0 END) AS d,
           count(*)-count(a.answer) AS missing_before,
           count(*)-count(b.answer) AS missing_after
    FROM survey a JOIN survey b ON a.sample=b.sample
    JOIN hypotheses h ON a.person=b.person
      OR (h.same=1 AND a.person IS NULL AND b.person IS NULL)
    WHERE a.wave=0 AND b.wave=1
    GROUP BY a.sample, h.same, h.early, h.late
  )
SELECT sample, same, early, late, n, d, d-missing_before, d+missing_after
FROM counts ORDER BY sample, same, early, late;
