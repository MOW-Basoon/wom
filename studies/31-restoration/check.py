"""Reinstating an identifier is not evidence it originally qualified."""
from collections import Counter,defaultdict
from contextlib import closing
from itertools import product
from pathlib import Path
import json,sqlite3
if not __debug__: raise SystemExit('Use unoptimized Python')
ROOT=Path(__file__).resolve().parent
CODES=tuple(f'{x:03b}' for x in range(8))

def mask(indices):
    return sum(1<<(i-1) for i in indices)


def observation(rows):
    yes=tuple(i for i,x in enumerate(rows,1) if x=='111')
    counts=[sum(all(x[j]=='1' for j in axes) for x in rows)
            for axes in [(0,),(1,),(2,),(0,1),(0,2),(1,2)]]
    agg=''.join(map(str,counts))+str(int(bool(yes)))
    n=len(yes)
    first=mask(yes[:1])
    code=mask(yes)
    signatures=(agg,f'{agg}/{n}/{first}',str(n),str(first),str(mask(yes[:2])),
                str(code if n<=1 else -1),str(code if n<=2 else -1),str(code),str(n),str(min(n,2)))
    return frozenset(yes),signatures


def run(db):
    db.execute('PRAGMA temp_store=MEMORY')
    db.executescript((ROOT/'restore.sql').read_text(encoding='utf8'))
    groups=defaultdict(lambda:defaultdict(Counter))
    catalogs=Counter()
    snapshots=Counter()
    final={}
    def step(n,s,i,j,stage):
        first=tuple(sorted(s)[:2])
        D={i} if stage==1 else {j} if stage==3 else set()
        alive=s-D
        kept=set(first)-D
        assert kept<=alive and bool(kept)==bool(alive)
        for preserve,packet in enumerate((tuple(k for k in first if k not in (i,j)),first)):
            groups[stage,preserve][n,i,j,packet][bool(alive)]+=1
        snapshots[stage]+=1
    for n in range(1,5):
        indices=range(1,n+1)
        for rows in product(CODES,repeat=n):
            s,codes=observation(rows)
            assert int(codes[4])==mask(sorted(s)[:2])
            catalogs[n,mask(s),int(codes[4])]+=1
            for i in indices:
                step(n,s,i,0,1)
                step(n,s,i,0,2)
                for j in indices:
                    if j!=i:
                        step(n,s,i,j,3)
                        ans=tuple(v for v in sorted(s)[:2] if v!=j)
                        assert final.setdefault((rows,j),ans)==ans
    assert catalogs==Counter({(n,s,p):w for n,s,p,w in db.execute('SELECT n,s,entry,weight FROM base')})
    rows=[]
    for key,buckets in sorted(groups.items()):
        mixed=[c for c in buckets.values() if len(c)>1]
        rows.append((*key,len(buckets),len(mixed),sum(c.total() for c in buckets.values()),
                     sum(c.total() for c in mixed)))
    assert rows==db.execute('SELECT * FROM summary').fetchall()
    assert rows[2]==(2,0,45,10,18056,12272)
    assert all(r[-1]==0 for r in rows if r[1] or r[0]==1)
    assert rows[4][-1]>0
    assert catalogs.total()==4680
    assert snapshots[3]==sum(n*(n-1)*8**n for n in range(1,5))
    cases=[]
    for raw,want in [(('000','000'),[0,0,0]),(('111','000'),[0,1,1])]:
        s,_=observation(raw)
        entry=sorted(s)[:2]
        observed=[int(bool(s-D)) for D in ({1},set(),{2})]
        assert observed==want and not set(entry)-{1}
        cases.append(dict(input=raw,first=entry,overwritten=[[],[],[]],
                          D=[[1],[],[2]],expected=want,observed=observed))
    # Same catalog and same current exclusion but different paths must agree.
    active=sum(n*8**n for n in range(2,5))
    assert len(final)==active
    return dict(catalogs=catalogs.total(),columns=['stage','preserved','groups','ambiguous_groups',
             'histories','ambiguous_histories'],rows=rows,cases=cases,
             stages=['exclude i','restore i','exclude j different from i'],
             distinct_final_catalog_and_j=active)


if __name__=='__main__':
    with closing(sqlite3.connect(':memory:')) as db:
        output=json.dumps(run(db),indent=2,sort_keys=True)
    saved=(ROOT/'results.json').read_bytes().replace(b'\r\n',b'\n')
    if saved!=(output+'\n').encode('utf-8'):
        raise SystemExit('results.json differs from the computed output')
    print(output)
