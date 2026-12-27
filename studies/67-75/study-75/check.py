"""Small finite side conditions for E=no, G=yes => T=yes. Synthetic ballots only."""
from collections import Counter
from contextlib import closing
from hashlib import sha256
from pathlib import Path
from itertools import product
import json,sqlite3
if not __debug__:raise SystemExit('enable assertions')
D=Path(__file__).resolve().parent
slots=[(n,m,k) for n in range(4,7) for m in range(1<<n) for k in (1,2)]
profiles=sorted({(n,m) for n,m,k in slots})
# Prior shape-checked finite table. None=omitted; 0 as cap=explicitly unknown.
# ref 1 means the same rules, 2 is stale. Not evidence of identity or authenticity.
requests=[(n,m,ref,cap) for n,m in profiles for ref,cap in product((None,1,2),(None,0,1,2,3))]

def direct(n,m,k):
    voters=[i for i in range(n) if m>>i&1]
    if sum(i!=1 for i in voters)<3:return 'vacuous'
    # Try to give B exactly three votes. Another candidate needs at least three.
    for j in range(n):
        if j==1:continue
        if k==1 and len(voters)>=6:return 'counterexample'
        if k==2 and sum(i!=j for i in voters)>=3:return 'counterexample'
    return 'valid'

def lookup(table,n,m,ref,cap):
    if ref!=1 or cap not in (0,1,2):return 'reject'
    values={table[n,m,k] for k in (1,2) if cap in (0,k)}
    return next(iter(values)) if len(values)==1 else 'unknown'

def build():
    # Independent of the shortcut, enumerate only marks for B and one rival.
    # Zero and unused slots are always allowed.
    out={}
    for n,m,k in slots:
        possible=False
        bad=False
        for j in range(n):
            if j==1:continue
            choices=[[(b,t) for b,t in product((0,1),repeat=2)
                       if b+t<=k*((m>>i)&1) and not (i==1 and b) and not (i==j and t)] for i in range(n)]
            for marks in product(*choices):
                x=sum(b for b,t in marks)
                if x>=3:
                    possible=True
                    if sum(t for b,t in marks)>=x:bad=True
        out[n,m,k]='counterexample' if bad else 'valid' if possible else 'vacuous'
    return out

def votes(*rows):
    people='ABCDEF'[:len(rows)]
    assert all(p not in ys and len(set(ys))==len(ys) and set(ys)<=set(people) for p,ys in zip(people,rows))
    return {p:sum(p in ys for ys in rows) for p in people}

def enact(details,receiver,apply):
    # Identical adapter for the three implementations. No application before validation.
    if (type(details)!=dict or set(details)!={'n','m','ref','cap'} or
        any(type(z)!=int for z in details.values())):return 'reject'
    n,m,ref,cap=(details[k] for k in ('n','m','ref','cap'))
    if n not in (4,5,6) or m not in range(1<<n) or ref not in (1,2) or cap not in (0,1,2,3):
        return 'reject'
    outcome=receiver(n,m,ref,cap)
    if outcome=='valid':apply()
    return outcome

def preflight(statuses,from_sql,table):
    # Declarative candidate uses the same enumerated obligations, with no new syntax.
    def library(n,m,ref,cap):
        if ref!=1 or cap not in (0,1,2):return 'reject'
        outcomes={direct(n,m,k) for k in ((1,2) if cap==0 else (cap,))}
        return outcomes.pop() if len(outcomes)==1 else 'unknown'
    def candidate(n,m,ref,cap):
        if ref!=1 or cap not in (0,1,2):return 'reject'
        return lookup(table,n,m,ref,cap)
    engines=[library,lambda *row:from_sql[row],candidate]
    sample={'n':4,'m':15,'ref':1,'cap':1}
    faults=[{x:y for x,y in sample.items() if x!=k} for k in sample]
    faults.extend({**sample,k:x} for k in sample for x in (True,None,'1',1.0))
    faults.extend([{},[],None,dict(sample,extra=0),dict(sample,m=16),dict(sample,n=7)])
    trials=[]
    for engine in engines:
        calls=[]
        def mark():calls.append(1)
        for row,expected in statuses.items():
            details={k:z for k,z in zip(('n','m','ref','cap'),row) if z is not None}
            before=len(calls)
            assert enact(details,engine,mark)==expected and len(calls)-before==int(expected=='valid')
        assert all(enact(v,engine,mark)=='reject' for v in faults)
        assert len(calls)==45
        # A valid-looking statement of the wrong cap is indistinguishable before ballots arrive.
        assert enact(sample,engine,mark)=='valid'
        assert enact(dict(sample,cap=2),engine,mark)=='counterexample'
        trials.append(dict(applications=len(calls)-1,malformed_rejected=len(faults),unverified_cap_accepted=True))
    assert trials[0]==trials[1]==trials[2]
    return dict(zip(('library','sql','candidate'),trials))

def run():
    table=build()
    assert table=={row:direct(*row) for row in slots}
    statuses={x:lookup(table,*x) for x in requests}
    with closing(sqlite3.connect(':memory:')) as db:
        # Load the population before materializing the recursive tally.
        sql=(D/'gate.sql').read_text(encoding='utf8')
        init,rest=sql.split('CREATE TEMP TABLE reach AS')
        db.executescript(init)
        db.executemany('INSERT INTO slots VALUES(?,?,?)',slots)
        db.executemany('INSERT INTO want VALUES(?,?,?,?)',requests)
        db.executescript('CREATE TEMP TABLE reach AS'+rest)
        observed={(n,m,k):('counterexample' if bad else 'valid' if can else 'vacuous')
                  for n,m,k,can,bad in db.execute('SELECT * FROM reach')}
        assert observed==table
        rows=list(db.execute('SELECT * FROM gate'))
        assert len(rows)==len(statuses) and {tuple(r[:-1]):r[-1] for r in rows}==statuses
    execution=preflight(statuses,{tuple(r[:-1]):r[-1] for r in rows},table)
    a=Counter(statuses.values())
    assert a=={'counterexample':45,'reject':1344,'unknown':42,'vacuous':204,'valid':45}
    known=Counter(table.values())
    weak={name:Counter() for name in ('size','budget','rival')}
    for n,m,k in slots:
        state=table[n,m,k]
        for name,would in [('size',n<=5),('budget',m.bit_count()*k<6),('rival',direct(n,m,k)!='counterexample')]:
            if would and state=='counterexample':weak[name]['unsound']+=1
            elif not would and state=='valid':weak[name]['missed_nonvacuous']+=1
            elif not would and state=='vacuous':weak[name]['missed_vacuous']+=1
            else:weak[name]['other']+=1
    assert weak['size']['unsound']==11 and weak['size']['missed_nonvacuous']==31
    assert weak['budget']['unsound']==0 and weak['budget']['missed_nonvacuous']==1
    assert [(n,m,k) for (n,m,k),v in table.items() if v=='valid' and m.bit_count()*k>=6]==[(4,13,2)]
    assert statuses[4,15,1,0]=='unknown'
    assert statuses[4,15,1,1]=='valid' and statuses[4,15,1,2]=='counterexample'
    assert statuses[4,13,1,0]=='valid' and statuses[4,13,1,None]=='reject'
    assert statuses[6,63,1,1]=='counterexample' and statuses[6,31,1,1]=='valid'
    assert statuses[4,15,2,1]=='reject'
    examples={'four_double':votes('BC','C','B','BC'),'six_single':votes(*'CCBBBC'),
              'four_limited':votes('B','','B','B')}
    assert all(v['B']==3 for v in examples.values())
    assert [v['C'] for v in examples.values()]==[3,3,0]
    return dict(preflight=execution,known=known,requests=a,examples=examples,controls=weak,
        unknown_cap=Counter(x for (n,m,ref,cap),x in statuses.items() if ref==1 and cap==0),
        counterexamples_by_size={str(n):sum(t=='counterexample' for (z,m,k),t in table.items() if z==n)
                                 for n in (4,5,6)},
        digest=sha256(json.dumps(list(statuses.items())).encode()).hexdigest())
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
