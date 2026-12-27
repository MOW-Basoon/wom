"""Independent SQLite reference, default joins, and explicit completions."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import sqlite3

from panel import GOALS, KEYS, ROWS, assess, tallies, values


def reference():
    """Fixed, validated inputs are generated here, not accepted from external files."""
    db = sqlite3.connect(':memory:')
    try:
        db.execute('PRAGMA temp_store=MEMORY')
        db.execute('CREATE TABLE survey(sample INTEGER, wave INTEGER, person TEXT, answer INTEGER)')
        db.executemany('INSERT INTO survey VALUES (?,?,?,?)',
                       ((i, j//3, ('A','B',None)[j%3], x)
                        for i, row in enumerate(ROWS) for j, x in enumerate(row)))
        db.execute('CREATE INDEX waves ON survey(sample,wave)')
        sql = Path(__file__).with_name('paired.sql').read_text(encoding='utf8')
        tables = {r:{} for r in ROWS}
        for i, link, pre, post, n, d, low, high in db.execute(sql):
            assert n == 2 + link
            mine = tables[ROWS[i]]
            assert (link, pre, post) not in mine
            mine[link, pre, post] = (frozenset(Fraction(k, n) for k in range(low, high+1)),
                                     frozenset((Fraction(d, n),)))
        for op, size in (('=',2), ('IS',3)):
            query = ('SELECT a.sample, count(*) FROM survey a JOIN survey b '
                     'ON a.sample=b.sample AND a.person ' + op + ' b.person '
                     'WHERE a.wave=0 AND b.wave=1 GROUP BY a.sample')
            assert db.execute(query).fetchall() == [(i, size) for i in range(len(ROWS))]
        return tables
    finally:
        db.close()


def compare(tables):
    # The link is unresolved here. Codes are known. Ordinary joins choose
    # opposite extremes. Count disagreement with the full uncertainty report.
    different, forced, raw_zero = Counter(), [Counter(), Counter()], Counter()
    witnesses = {}
    for row in ROWS:
        table = tables[row]
        assert table == tallies(row) == {k:values(row,k) for k in KEYS}
        for a, b in product((0,1), repeat=2):
            keys = ((0,a,b), (1,a,b))
            for goal in GOALS:
                joint = assess(table, goal, keys)
                answers = [assess(table, goal, [k]) for k in keys]
                different[goal] += answers[0] != answers[1]
                for i in range(2):
                    forced[i][goal] += answers[i] != joint
                if goal == 'set':
                    if any(v not in joint and min(joint)<v<max(joint)
                           for v in (Fraction(j,6) for j in range(-6,7))):
                        witnesses.setdefault('gap', (row, (a,b), sorted(joint)))
            if None in row:
                filled = tuple(0 if x is None else x for x in row)
                for key in keys:
                    for goal in ('sign','point'):
                        bad = assess(tables[filled], goal, [key])
                        correct = assess(table, 'no_'+goal, [key])
                        raw_zero[goal] += bad != correct
    assert tuple(different[g] for g in GOALS) == (696,520,2860,424,2192)
    assert [tuple(c[g] for g in GOALS) for c in forced] == [
        (512,520,2860,424,2192), (224,200,2716,424,2192)]
    assert (raw_zero['sign'],raw_zero['point']) == (1184,2752)
    print('fully specified metadata, Python enumeration = SQL = counts', len(tables)*8)
    print('link alternatives (known codes) / disagreements per 2916', dict(different))
    print('forced = / IS versus union per 2916', *(dict(c) for c in forced))
    print('impute raw zero instead of semantic no, per 5320 with nonresponse', dict(raw_zero))
    print('possible values need not fill their interval', witnesses['gap'])
    return different, forced, raw_zero
