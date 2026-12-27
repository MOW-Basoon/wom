"""Do alternative evidence and exact replay answer the same question?"""
from contextlib import closing
from collections import Counter
from itertools import product,combinations
from math import prod
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,sqlite3,sys
if not __debug__:raise SystemExit('enable assertions')
D=Path(__file__).resolve().parent
P=D.parent
for name,h in zip(['checked07.py','clients07.py','evidence07.py'],[
'fff3d76fcd8b7f5788aaa4e2e142f3008c36e1e57b1d6dd2aadf06beddb7595f',
'6bf550fd3774f55d0c25b382aac42da869d79a5f34eeba35b5d6d3bc0344b615',
'4ebe8dbb3b72090ec972d00c8f81e87d6be854efb666726e0947c2ae41f4d31e'],strict=True):
    assert sha256((P/name).read_bytes()).hexdigest()==h
sys.path.insert(0,str(P))
import checked07 as api
from clients07 import network,nomination_facts

KEYS=('A','B','C','D','zero-C')
CANDIDATES=('-', 'A','B','D','C',None)
def ledger():
    b=network(api=api)
    b.commit(nomination_facts(b,'B-?B','zero'))
    b.revise(0,withdraw=['zero-C'])
    b.revise(1,[b.frame.observe('C','B','v2')])
    return b


def table(version,question):
    # Compute truth directly from individual nominations, independent of stored bit sets.
    data=[]
    for values in product(*[tuple(x for x in '-ABCD' if x!=person) for person in 'ABCD']):
        votes=Counter(values)
        truth=votes['B']==2 if question=='two' else votes['B']>max(votes[p] for p in 'ACD')
        a,b,c,d=values
        tests=[a=='B',b=='-',version!=2 or c=='B',d=='B',version!=0 or c=='-']
        wrong={k for k,v in zip(KEYS,tests) if not v}
        data.append((wrong,truth,c))
    assert len(data)==256
    return data


def exact(b,question,version,row):
    try:b.verify(question,json.dumps(row),version)
    except api.StudyError:return False
    return True


def fixed(row):
    return {k:v for k,v in row.items() if k not in ('support','examples')}


def experiment(db,b,sender,v,q):
    expected=b.receipt(q,v)
    assert expected==sender.receipt(q,v)
    data=table(v,q)
    live={(answer,c) for violations,answer,c in data if not violations}
    truth=sorted({a for a,c in live})
    assert expected['status']==('open' if len(truth)>1 else 'yes' if truth[0] else 'no')
    names=[k for k in KEYS if k in b.inputs(v)]
    assert len(names)==(5 if v==0 else 4)
    assert set(names)==set(b.inputs(v))
    db.execute('DELETE FROM config')
    db.execute('DELETE FROM trials')
    db.execute('INSERT INTO config VALUES(?,?)',(v,int(q=='top')))
    counts=Counter()
    observations=[]
    records=[]
    counter={}
    for bits in product((False,True),repeat=len(names)):
        support=[k for k,s in zip(names,bits) if s]
        mask=sum(1<<KEYS.index(k) for k in support)
        possible={ans for violations,ans,c in data if not violations.intersection(support)}
        sufficient=possible==set(truth)
        for vals in product(CANDIDATES,repeat=len(truth)):
            given=dict(zip(truth,vals,strict=True))
            examples=[[['bool',t],dict(A='B',B='-',C=c,D='B')] for t,c in given.items() if c is not None]
            trial={**expected,'support':support,'examples':examples}
            assert fixed(trial)==fixed(expected)
            full=exact(b,q,v,trial)
            witness=all(pair in live for pair in given.items())
            semantic=witness and sufficient
            assert not full or semantic
            i=len(records)
            observations.append((i,int(sufficient),int(witness)))
            records.append((i,mask,given.get(False),given.get(True)))
            if full:counts['exact']+=1
            if semantic:counts['valid']+=1
            if sufficient and not witness:counts['support_only_false']+=1
            if witness and not sufficient:counts['example_only_false']+=1
            if not semantic:counts['bad']+=1
            if support==expected['support'] and examples!=expected['examples'] and semantic:
                counts['different_example_same_support']+=1
                counter.setdefault('alt',dict(support=support,examples=examples))
            if support!=expected['support'] and examples==expected['examples'] and semantic:
                counts['different_support_same_example']+=1
            if witness and not sufficient:counter.setdefault('insufficient',dict(support=support,examples=examples))
    db.executemany('INSERT INTO trials VALUES(?,?,?,?)',reversed(records))
    actual=db.execute('SELECT * FROM verdict ORDER BY id').fetchall()
    assert actual==observations
    # Count combinations by a second route. Support and examples vary independently.
    valid_sets=sum({ans for violations,ans,_ in data if not violations.intersection(f)}==set(truth)
                   for n in range(len(names)+1) for f in combinations(names,n))
    valid_tuples=prod(sum(a==wanted for a,c in live) for wanted in truth)
    assert counts['valid']==valid_sets*valid_tuples
    assert counts['support_only_false']==valid_sets*(len(CANDIDATES)**len(truth)-valid_tuples)
    assert counts['example_only_false']==(2**len(names)-valid_sets)*valid_tuples
    assert counts['exact']==1 and counts['valid']+counts['bad']==len(records)
    request=b.needed([q],['C'],v)
    return dict(version=v,question=q,status=expected['status'],field=request.field,checks=len(records),
                sufficient_subsets=valid_sets,valid_tuples=valid_tuples,canonical_support=expected['support'],canonical_examples=expected['examples'],
                counts=counts,witnesses=counter)


def run():
    b,sender=ledger(),ledger()
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('PRAGMA temp_store=MEMORY')
        db.executescript((D/'conditions.sql').read_text(encoding='utf8'))
        rows=[experiment(db,b,sender,v,q) for v,q in product(range(3),('two','top'))]
    counts=sum((r['counts'] for r in rows),Counter())
    # Preserve the whole fixed metadata envelope when admitting alternative evidence.
    stale=[]
    for (a,z),q in product([(0,1),(1,2)],('two','top')):
        earlier=sender.receipt(q,a)
        now=b.receipt(q,z)
        assert not exact(b,q,z,earlier) and fixed(earlier)!=fixed(now)
        stale.append([a,z,q,earlier['status']==now['status']])
    assert sum(r['checks'] for r in rows)==1248
    explicit=network(api=api)
    explicit.commit(nomination_facts(explicit,'B--B','free'))
    choice=[]
    for q in ('two','top'):
        claim=explicit.receipt(q,0)
        old=sender.receipt(q,0)
        assert claim['status']==old['status']=='yes'
        assert claim['examples']==old['examples']
        assert fixed(claim)!=fixed(old) and not exact(b,q,0,claim)
        choice.append([q,old['status'],claim['status'],False])
    return dict(total=1248,counts=counts,rows=rows,stale_status_agreement=stale,
                explicit_no_instead_of_nonresponse=choice)


if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
