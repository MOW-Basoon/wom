"""Costs here are counts of stored items, not bytes, review time or search steps."""
from contextlib import closing
from pathlib import Path
from hashlib import sha256
from itertools import product,combinations
from collections import Counter
import json, sqlite3, sys
P=Path(__file__).resolve().parent.parent/'study-70'
if not __debug__: raise SystemExit('assertions required')
sys.path.insert(0,str(P))
import check as t


def trial():
    prev=t.inputs()
    old=t.originals(prev)
    new=list(t.targets())
    groups=[]
    chosen=[]
    for r in prev['rows']:
        m=sum(1<<t.TAGS.index(x) for x in r['canonical_support'])
        examples={key[1]:w['C'] for key,w in r['canonical_examples']}
        base=(r['version'],r['question'],m,examples.get(False),examples.get(True))
        chosen.append(old.index(base))
        group=[i for i,row in enumerate(old) if row[:2]==base[:2]
               and row[2].bit_count()==m.bit_count()
               and tuple(y is None for y in row[3:])==tuple(y is None for y in base[3:])]
        assert chosen[-1] in group
        groups.append(group)
    feasible={i:{k for k,x in enumerate(new) if t.reuse(row,x)[-1]} for i,row in enumerate(old)}
    def coverage(selected):
        return {(j,k) for j,i in enumerate(selected) for k in feasible[i]}
    first=coverage(chosen)
    full={(j,k) for j,g in enumerate(groups) for i in g for k in feasible[i]}
    assert first<=full
    # For each fixed portfolio, compute coverage and lost/gained cells against the canonical one.
    matrix=[]
    policies=list(product(*groups))
    for seq in policies:
        c=coverage(seq)
        matrix.append((len(c),len(c-first),len(first-c)))
    # SQL regenerates the eligible pool, does not read the Python verdict flags.
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((P/'reuse.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO old VALUES(?,?,?,?,?,?)',[(i,*x) for i,x in enumerate(old)])
        db.executemany('INSERT INTO target VALUES(?,?,?,?,?,?)',[(i,*r,z) for i,(r,z) in enumerate(new)])
        db.execute('CREATE TABLE registered(g INTEGER PRIMARY KEY, idx INTEGER)')
        db.executemany('INSERT INTO registered VALUES(?,?)',enumerate(chosen))
        db.executescript((Path(__file__).parent/'compare.sql').read_text(encoding='utf8'))
        listed=db.execute('SELECT g,i FROM eligible ORDER BY g,i').fetchall()
        assert listed==[(j,i) for j,g in enumerate(groups) for i in g]
        rows=db.execute('SELECT * FROM scores ORDER BY a,b,c,d,e,f').fetchall()
        assert rows==[seq+ms for seq,ms in zip(policies,matrix,strict=True)]
        pairs=db.execute('SELECT DISTINCT g,k FROM eligible JOIN check_old USING(i) WHERE status_only').fetchall()
        assert set(pairs)==full
    base_count=len(first)
    histogram=Counter(n for n,_,_ in matrix)
    gains=sorted(set(matrix))
    assert all(n==base_count+a-b for n,a,b in matrix)
    best=max(histogram)
    assert all(b>0 for n,a,b in matrix if n>base_count)
    # Choose one comparison varying only the last report, with no access to individual targets.
    pick=next(seq for seq,score in zip(policies,matrix,strict=True)
              if score[0]==best and tuple(chosen[:-1])==seq[:-1])
    alt=coverage(pick)
    def example(i):
        v,q,m,n,p=old[i]
        return dict(v=v,q=q,support=[x for j,x in enumerate(t.TAGS) if m&(1<<j)],neg=n,pos=p)
    # Direct evaluations: each reported success must have the original truth set.
    for j,k in full:
        v,q,m,n,p=old[chosen[j]]
        assert t.answers(t.matching(*new[k]),q)==(n is not None)+2*(p is not None)
    additional=0
    sizes=[]
    for g in groups:
        combined=set().union(*(feasible[i] for i in g))
        size=next(s for s in range(1,len(g)+1) if any(
            set().union(*(feasible[i] for i in bundle))==combined for bundle in combinations(g,s)))
        sizes.append(size)
        additional+=size-1
    assert len(full)==json.loads((P.parent/'results.json').read_bytes())['70']['grouped']['any_old']
    return dict(group_sizes=list(map(len,groups)),portfolios=len(matrix),histogram=histogram,
        scores=gains,baseline=base_count,best=best,no_loss_best=max(n for n,a,b in matrix if not b),
        pivot=dict(old=example(chosen[-1]),alternative=example(pick[-1]),
                   gained=[new[k] for j,k in sorted(alt-first)],lost=[new[k] for j,k in sorted(first-alt)]),
        expanded=dict(covered=len(full),min_reports_by_group=sizes,extra=additional))


if __name__=='__main__':
    print(json.dumps(trial(),sort_keys=True,indent=2))
