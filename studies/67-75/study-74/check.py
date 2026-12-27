"""Which joint claims survive checking only their projections? Synthetic data."""
from collections import Counter,defaultdict
from contextlib import closing
from hashlib import sha256
from itertools import product,combinations
from pathlib import Path
import json,runpy,sqlite3,sys

D=Path(__file__).resolve().parent
R=D.parent/'study-73'
if not __debug__:raise SystemExit('enable assertions')
pins={'check.py':'26142b9b5a3c563ac8251aa16d03ae3af0b73e489f80b1e1a7bb40f3ee7f21c3',
      'views.sql':'5b980a72538bd49f550aac38af4957fe0c20db4c0b3b8ee918cc413b605d71a8',
      '../study-71/model.py':'97804dca37718181e8fa9366650ddfd545f1b73545269920c73bce47bb5b149d'}
for n,v in pins.items():assert sha256((R/n).read_bytes()).hexdigest()==v
old=runpy.run_path(str(R/'check.py'))
Q='EGT'
fields=list(combinations(range(3),2))
allclaims=[''.join(c) for c in product('123',repeat=3)]

def project(t,index):
    return ''.join(t[i] for i in index)

def supports(allowed,c):
    singles=all(any(t[i]==c[i] for t in allowed) for i in range(3))
    pairs=all(any(project(t,ij)==project(c,ij) for t in allowed) for ij in fields)
    joint=c in allowed
    assert singles>=pairs>=joint
    return (int(singles),int(pairs),int(joint),int(joint and len(allowed)==1))

def generate():
    for s in old['layouts']():
        for shown in old['fill']('????',[x=='V' for x in s]):
            byreport=defaultdict(list)
            for row in old['fill'](shown,[x=='H' for x in s]):
                v=''.join(str(old['verdict'](q,row)) for q in Q)
                byreport[v].append(row)
            assert sum(map(len,byreport.values()))==4**s.count('H')
            for i,q in enumerate(Q):
                assert {int(x[i]) for x in byreport}==old['inspect'](q,s,shown)[1]
            yield (s,shown),dict(byreport)

def boundary():
    # Additional finite possibility sets, distinct from the four-person experiment.
    ballots={'111':'------','122':'B-BB--','221':'CCBB--','222':'B-B---','121':'CCBBBC'}
    def vector(w):
        people='ABCDEF'
        assert len(w)==6 and all(y in people+'-' and y!=p for p,y in zip(people,w))
        b=w.count('B')
        return ''.join(str(1+int(yes)) for yes in (b==2,b>=2,all(b>w.count(p) for p in 'ACDEF')))
    assert all(vector(v)==t for t,v in ballots.items())
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('CREATE TABLE ballots(c,w)')
        db.executemany('INSERT INTO ballots VALUES(?,?)',ballots.items())
        got=dict(db.execute("""
          WITH V AS (SELECT c,substr(w,i,1) nominee FROM ballots CROSS JOIN
                   (SELECT 1 i UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4 UNION ALL SELECT 5 UNION ALL SELECT 6)),
          tally AS (SELECT c,nominee,COUNT(*) votes FROM V GROUP BY c,nominee),
          score AS (SELECT c,MAX(CASE WHEN nominee='B' THEN votes ELSE 0 END) b,
                 MAX(CASE WHEN nominee NOT IN ('B','-') THEN votes ELSE 0 END) other
                 FROM tally GROUP BY c)
          SELECT c,(1+(b=2))||(1+(b>=2))||(1+(b>other)) FROM score"""))
        assert got=={k:k for k in ballots}
    left=set(ballots)-{'121'}
    right=set(ballots)
    assert all({project(t,p) for t in left}=={project(t,p) for t in right} for p in fields)
    return dict(witnesses=ballots,first=sorted(left),second=sorted(right))

def cross(data,results):
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((R/'views.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO layouts VALUES(?)',[(s,) for s in old['layouts']()])
        db.executescript((D/'bundle.sql').read_text(encoding='utf8'))
        actual=list(db.execute('SELECT s,visible,usable,e||g||t FROM triples ORDER BY 1,2,3'))
        expected=sorted((s,v,w,x) for (s,v),d in data.items() for x,ws in d.items() for w in ws)
        assert actual==expected and len(actual)==3936
        tests=list(db.execute('SELECT * FROM outcomes ORDER BY 1,2,3'))
        assert tests==sorted(results) and len(tests)==31104
        assert db.execute("SELECT count(*) FROM outcomes WHERE (pairs AND claim NOT IN ('121','123'))<>possible").fetchone()==(0,)
        assert db.execute("SELECT count(*) FROM outcomes WHERE pairs AND NOT possible").fetchone()==(9,)

def run():
    data=dict(generate())
    assert len(data)==1152
    results=[]
    count=Counter()
    by=defaultdict(Counter)
    repro={}
    costs=Counter()
    shapes=[defaultdict(set) for _ in range(3)]
    maxsize=0
    failures=[]
    for (s,v),bag in data.items():
        triples=frozenset(bag)
        sizes=[tuple(''.join(sorted({project(t,is_) for t in bag})) for is_ in combinations(range(3),k)) for k in (1,2,3)]
        # Each projection has known width k. Tuple boundaries distinguish the different fields.
        costs['truth_rows']+=sum(map(len,bag.values()))
        costs['distinct_triples']+=len(triples)
        costs['single_entries']+=sum(len(x) for x in sizes[0])
        costs['pair_entries']+=sum(len(x)//2 for x in sizes[1])
        maxsize=max(maxsize,len(bag))
        for j,rep in enumerate(sizes):shapes[j][rep].add(triples)
        for c in allclaims:
            tests=supports(triples,c)
            results.append((s,v,c,*tests))
            # A fixed condition on the entire report, independent of any hidden values.
            rule=(c[:2]!='12' or c[2]=='2')
            assert (bool(tests[1]) and rule)==bool(tests[2])
            if tests[1] and not tests[2]:failures.append([s,v,c])
            tag=('refuted_by_one','single_only','pair_only','joint_possible','certified')[sum(tests)]
            count[tag]+=1
            by[str(s.count('H'))+str(s.count('D'))][tag]+=1
            if tag in ('single_only','pair_only'):
                key=(4-s.count('V'),s.count('D'),s,v,c)
                if tag not in repro or key<repro[tag][0]:
                    repro[tag]=(key,dict(layout=s,visible=v,claim=c,possible=bag))
    cross(data,results)
    for column in (1,2):
        assert len(shapes[column])==34 and all(len(x)==1 for x in shapes[column].values())
    assert len(failures)==9 and all(x[2]=='121' and x[0].count('H')==2 for x in failures)
    assert count=={'certified':846,'refuted_by_one':28302,'single_only':1248,'pair_only':9,'joint_possible':699}
    counts=[dict(k=j+1,messages=len(x),conflicting=sum(len(y)>1 for y in x.values()),
                 max_alternatives=max(map(len,x.values()))) for j,x in enumerate(shapes)]
    return dict(rule_rejections=failures,extension=boundary(),total=len(results),views=len(data),counts=count,by_hidden_dropped=by,
        examples={k:v for k,(key,v) in repro.items()},projection_classes=counts,costs=costs,
        max_triples=maxsize,ordered_digest=sha256(json.dumps(sorted(results),separators=(',',':')).encode()).hexdigest())
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
