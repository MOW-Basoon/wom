-- One question and revision at a time. Scope and immutable metadata were checked before insertion.
CREATE TABLE people(p TEXT PRIMARY KEY);
INSERT INTO people VALUES ('-'),('A'),('B'),('C'),('D');
CREATE TABLE trials(id INTEGER PRIMARY KEY, support INTEGER, neg TEXT, pos TEXT);
CREATE TABLE config(version INTEGER, top INTEGER);
CREATE VIEW worlds AS
WITH all_four AS (
 SELECT a.p AS a,b.p AS b,c.p AS c,d.p AS d,
        (a.p='B')+(c.p='B')+(d.p='B') AS vb,
        (b.p='A')+(c.p='A')+(d.p='A') AS va,
        (a.p='C')+(b.p='C')+(d.p='C') AS vc,
        (a.p='D')+(b.p='D')+(c.p='D') AS vd,
        version, top
 FROM people a CROSS JOIN people b CROSS JOIN people c CROSS JOIN people d CROSS JOIN config
 WHERE a.p<>'A' AND b.p<>'B' AND c.p<>'C' AND d.p<>'D'
)
SELECT c, CASE WHEN top THEN vb>MAX(va,vc,vd) ELSE vb=2 END AS answer,
       (a<>'B')+2*(b<>'-')+4*(version=2 AND c<>'B')+8*(d<>'B')+16*(version=0 AND c<>'-') AS violated
FROM all_four;
CREATE VIEW verdict AS
WITH evidence AS (
 SELECT t.id,t.neg,t.pos,
        MAX((t.support&w.violated)=0 AND NOT answer) AS can_no,
        MAX((t.support&w.violated)=0 AND answer) AS can_yes,
        MAX(w.violated=0 AND NOT answer AND w.c IS t.neg) AS no_example,
        MAX(w.violated=0 AND answer AND w.c IS t.pos) AS yes_example
 FROM trials t CROSS JOIN worlds w GROUP BY t.id
), required AS (
 SELECT MAX(NOT answer) AS need_no, MAX(answer) AS need_yes FROM worlds WHERE violated=0
)
SELECT id,(can_no=need_no AND can_yes=need_yes) AS sufficient,
       ((CASE WHEN need_no THEN no_example ELSE neg IS NULL END)
        AND (CASE WHEN need_yes THEN yes_example ELSE pos IS NULL END)) AS witnessed
FROM evidence CROSS JOIN required;
