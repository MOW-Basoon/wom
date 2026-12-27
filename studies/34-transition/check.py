"""A change of policy before versus after one known correction."""
from collections import Counter
from contextlib import closing
from itertools import product
from functools import lru_cache
from pathlib import Path
import json,sqlite3,sys
if not __debug__: raise SystemExit('Use unoptimized Python')
ROOT=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
import transfer as lib
assert Path(lib.__file__).resolve()==ROOT/'transfer.py'
assert Path(lib.old.__file__).resolve()==ROOT/'machine.py'
m=lib.old


def signature(x,row):
    return (int(x=='111'),)+tuple(m.output(x,(a,)) for j,f in enumerate('RPT') if row>>j&1
                                  for a in [f+'0',f+'1'])


@lru_cache(None)
def maps(old,new):
    return len(set(zip(old,new,strict=True)))==len(set(old))


def row_check(f,a,b,value):
    states=[m.change(x,m.FIELDS[f]+str(value)) for x in m.STATES]
    return int(maps(tuple(signature(x,a) for x in states),tuple(signature(x,b) for x in states)))


def run(db):
    db.execute('PRAGMA temp_store=MEMORY')
    db.executescript((ROOT/'step.sql').read_text(encoding='utf8'))
    rows=[]
    for f,a,b in product(range(3),range(8),range(8)):
        zero,one=(row_check(f,a,b,x) for x in (0,1))
        extra=b&~a
        assert zero==int(not (extra&(1<<f)))
        assert one==int(not (extra&~(1<<f)))
        assert (zero and one)==int(not extra)
        rows.append((f,a,b,zero,one))
    assert rows==db.execute('SELECT * FROM row_tests ORDER BY f,a,b').fetchall()
    transition={(f,a,b):bool(z and o) for f,a,b,z,o in rows}
    codes=[lib.encoding(i) for i in range(512)]
    support=[lib.supports(i) for i in range(512)]
    counts=Counter()
    for a,b in product(range(512),repeat=2):
        if a==b: continue
        initial=maps(codes[a],codes[b])
        assert initial==(support[b]<=support[a])
        if codes[a]==codes[b]: counts['same_code']+=1
        safe=all(transition[f,(a>>(3*f))&7,(b>>(3*f))&7] for f in range(3))
        assert safe==((b&~a)==0)
        counts['different']+=1
        counts['approved_before']+=initial
        counts['lost']+=initial and not safe
        counts['safe_both']+=safe
    sql=db.execute('SELECT * FROM transfer').fetchone()
    assert sql==tuple(counts[k] for k in ('different','approved_before','lost','safe_both'))
    assert sql==(261632,140096,120925,19171)
    assert counts['same_code']==31232
    cases=[]
    for x,want in [('000',0),('100',1)]:
        a,b=32,128
        y=m.change(x,'T1')
        z=m.change(y,'P1')
        assert maps(codes[a],codes[b]) and not transition[2,a>>6,b>>6]
        assert m.output(x,('T1','P1'))==want
        cases.append(dict(input=x,old=a,new=b,actions=['T1','P1'],middle=y,
                          old_record=signature(y,a>>6),new_record=signature(y,b>>6),
                          end=z,expected=want,observed=int(z=='111')))
    assert cases[0]['old_record']==cases[1]['old_record']
    assert cases[0]['new_record']!=cases[1]['new_record']
    grid=[sum(z==u and o==v for _,_,_,z,o in rows) for u,v in product((0,1),repeat=2)]
    return dict(counts=counts,sql=sql,cases=cases,rows=rows,
                columns=['field','source','destination','safe_if_zero','safe_if_one'],
                zero_one=['00','01','10','11'],by_value=grid)


if __name__=='__main__':
    with closing(sqlite3.connect(':memory:')) as db:
        output=json.dumps(run(db),indent=2,sort_keys=True)
    saved=(ROOT/'results.json').read_bytes().replace(b'\r\n',b'\n')
    if saved!=(output+'\n').encode('utf-8'):
        raise SystemExit('results.json differs from the computed output')
    print(output)
