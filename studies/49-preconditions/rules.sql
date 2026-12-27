-- Every path that reaches the report needs all four matching premises.
-- There may be repeated identical guards. Extra, inconsistent guards are not equivalent.
WITH bad AS (
 SELECT path,k,v FROM paths CROSS JOIN required
 EXCEPT SELECT path,k,v FROM observed
), extra AS (
 SELECT path,k,v FROM observed
 EXCEPT SELECT path,k,v FROM paths CROSS JOIN required
)
SELECT CASE
 WHEN EXISTS(SELECT 1 FROM bad) THEN 'reject'
 WHEN EXISTS(SELECT 1 FROM extra) THEN 'reject'
 WHEN EXISTS(SELECT 1 FROM paths WHERE impl<>(SELECT v FROM required WHERE k='policy')) THEN 'reject'
 ELSE 'allow' END;
