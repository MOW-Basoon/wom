-- Bind :registry and :incoming to the original JSON texts, never to parsed maps.
WITH
  names(shared, js, db) AS (VALUES
    ('measure','question','item'), ('unit','baseUnit','den_unit'),
    ('window','lookback','period'), ('roster','idSpace','id_family'),
    ('order','direction','time_dir'), ('pre','yes0','early_y'),
    ('post_a','yes1A','late_a'), ('post_b','yes1B','late_b'),
    ('frame','target','people'), ('missing','unknowns','na'),
    ('claim','kind','target'), ('batch','note','export_tag')
  ),
  allowed AS (
    SELECT shared, CASE :layout WHEN 'shared' THEN shared WHEN 'js' THEN js
                               WHEN 'db' THEN db END AS name FROM names
  ),
  documents(side, raw) AS (VALUES (0,:registry), (1,:incoming)),
  checked AS (
    SELECT side, CASE WHEN typeof(raw)='text' AND instr(raw,char(0))=0 AND json_valid(raw)
                      THEN CASE WHEN json_type(raw)='object' THEN raw END END AS doc
    FROM documents
  ),
  -- json_each emits a separate row for each occurrence of a decoded key.
  pairs AS MATERIALIZED (
    SELECT side, j.key AS name, j.type AS kind, j.value AS val
    FROM checked, json_each(doc) AS j
  ),
  guard AS (
    SELECT CASE
      WHEN :layout NOT IN ('shared','js','db') OR :layout IS NULL THEN 'layout'
      WHEN EXISTS (SELECT 1 FROM checked WHERE doc IS NULL) THEN 'invalid'
      WHEN EXISTS (SELECT 1 FROM pairs WHERE kind IN ('object','array')) THEN 'invalid'
      WHEN EXISTS (SELECT 1 FROM pairs GROUP BY side, name HAVING count(*)>1) THEN 'duplicate-key'
      WHEN EXISTS (SELECT 1 FROM pairs WHERE name NOT IN (SELECT name FROM allowed)) THEN 'unknown-key'
      WHEN EXISTS (SELECT 1 FROM pairs WHERE kind!='text') THEN 'value-type'
    END AS fault
  ),
  aligned AS (
    SELECT shared, a.val AS x, b.val AS y
    FROM allowed AS k CROSS JOIN guard
    LEFT JOIN pairs AS a ON a.side=0 AND a.name=k.name
    LEFT JOIN pairs AS b ON b.side=1 AND b.name=k.name
    WHERE fault IS NULL
  ),
  tests AS (
    SELECT min(shared='batch' OR (x IS NOT NULL AND y IS NOT NULL)) AS complete,
           min(shared='batch' OR x IS y OR
               (shared='window' AND x IN ('P30D','30d') AND y IN ('P30D','30d'))) AS matches,
           min(x IS y) AS exact
    FROM aligned
  )
SELECT coalesce(complete,0), coalesce(complete AND matches,0), coalesce(complete AND exact,0),
       coalesce(fault, CASE WHEN NOT complete THEN 'missing-field'
                            WHEN NOT matches THEN 'mismatch' ELSE 'ok' END)
FROM guard CROSS JOIN tests;
