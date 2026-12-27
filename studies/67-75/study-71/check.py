"""Equivalent owner masks, lossy union and finite-catalog recovery."""
from collections import Counter, defaultdict
from contextlib import closing
from functools import lru_cache
from hashlib import sha256
import json, sqlite3
from model import (QUESTIONS,INITIAL,HERE,answer,atoms,catalog,check_links,
                   events,labels,matches,pack,unpack)
if not __debug__: raise SystemExit('assertions required')
status=lru_cache(None)(answer)


def coding(specs):
    groups=defaultdict(list)
    for v,t,u in specs:
        groups[v,t[0]|u[0]].append((t[0],u[0]))
    counts=[]
    for (v,union),pairs in sorted(groups.items()):
        uniqueness={tuple(int(bool(x&1))+int(bool(x&2)) for x in pack(p)) for p in pairs}
        counts.append(dict(v=v,union=labels(v,union),choices=len(pairs),
                           minimum_extra_bits=(len(pairs)-1).bit_length(),
                           distinct_frequencies=len(uniqueness)))
    return groups,counts


def sql_check(received,examples,expected):
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((HERE/'check.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO received VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)',reversed(received))
        db.executemany('INSERT INTO examples VALUES(?,?,?)',sorted(examples))
        got=db.execute('SELECT * FROM verdict ORDER BY i,q').fetchall()
    assert got==expected
    return sha256(json.dumps(got,separators=(',',':')).encode()).hexdigest()


def receive(groups,v,union,lost,*,rank=None,freq=None):
    # No case number, question assignment, or sender state is available here.
    pool=groups.get((v,union),[])
    if rank is not None:
        if type(rank)!=int or not 0<=rank<len(pool): raise ValueError('index')
        pool=pool[rank:rank+1]
    if freq is not None:
        pool=[p for p in pool if tuple(x.bit_count() for x in pack(p))==freq]
    if not pool: raise ValueError('catalog')
    return {(a&lost,b&lost) for a,b in pool}


def one(v,t,u,op,lost,groups):
    masks=t[0],u[0]
    both=masks[0]|masks[1]
    pool=groups[v,both]
    rank=pool.index(masks)
    # All catalog candidates see the same initial observations, question, examples and corrections.
    assert masks==unpack(pack(masks))
    links=check_links(pack(masks),lost)
    raw=tuple(m&lost for m in masks)
    assert raw==links
    # Reference implementation over immutable source identifiers.
    ceased={s for s,c in zip(atoms(v),op) if c!='K' and s!='.'}
    for j,m in enumerate(masks):
        assert set(labels(v,raw[j]))==set(labels(v,m))&ceased
    # No owner tags, but recipients still know the finite catalog of allowable reports.
    outcomes=receive(groups,v,both,lost)
    assert raw in outcomes
    freq=tuple(x.bit_count() for x in pack(masks))
    assert receive(groups,v,both,lost,rank=rank)=={raw}
    assert receive(groups,v,both,lost,freq=freq)=={raw}
    return raw,outcomes


def run():
    specs=catalog()
    groups,cost=coding(specs)
    received,examples,expected=[],set(),[]
    ledger=Counter()
    classes=Counter()
    records=Counter()
    contrast={}
    patterns={}
    for v,t,u in specs:
        masks=t[0],u[0]
        tag=str(v)+'-'+labels(v,t[0])+'-'+labels(v,u[0])
        hits=Counter()
        for op,now,lost in events(v):
            i=len(received)
            live=tuple(int(x=='K' and a!='.') for x,a in zip(op,atoms(v)))
            received.append((i,v,*now,*live,*pack(masks)))
            raw,outcomes=one(v,t,u,op,lost,groups)
            shared=(masks[0]&masks[1])&lost
            kinds={tuple(map(bool,y)) for y in outcomes}
            records.update({'total':1,'union_unsure_locations':len(outcomes)>1,
                            'union_unsure_questions':len(kinds)>1,
                            'both_lost_one_shared_or_more':bool(shared),
                            'one_owner_only_missed_links':shared.bit_count()})
            if v==2 and op=='WKKK' and (masks[0]|masks[1])==15:
                contrast[tag]=dict(supports=[labels(v,m) for m in masks],
                    unavailable=[labels(v,m) for m in raw],new=now,
                    status=[status(now,q) for q in QUESTIONS])
            for j,(m,old,ws) in enumerate((t,u)):
                q=QUESTIONS[j]
                current=status(now,q)
                witness=all(matches(now,w) for w in ws)
                affected=bool(raw[j])
                same=old==current
                key=('same' if same else 'changed')+('_lost' if affected else '_intact')
                classes[key]+=1
                hits[key]+=1
                eq=all(INITIAL[v][a]==now[a] for a in range(4) if m&(1<<a))
                # Equality of cited values is weaker than continuity of IDs.
                assert eq or affected
                if not affected and witness: assert same
                ledger.update({'total':1,'withdrawn_links':raw[j].bit_count(),
                    'all_examples_retained':witness,'can_reuse_cites_and_examples':not affected and witness,
                    'value_test_missed':eq and affected,
                    'retire_both_false_alarms':bool(lost&(t[0]|u[0])) and not affected,
                    'owner_unknown':len({bool(r[j]) for r in outcomes})>1,
                    'which_link_unknown':len({r[j] for r in outcomes})>1})
                expected.append((i,j+1,raw[j],current,int(witness)))
                examples.update((v,j+1,w) for w in ws)
        patterns[tag]=hits
    # Independent count of uncertainty, invariant to ordering of SQL rows.
    assert records['union_unsure_locations']==3*(4**4-4)
    assert records['union_unsure_questions']==3*3*3
    assert ledger['which_link_unknown']==records['union_unsure_locations']
    assert ledger['owner_unknown']==records['union_unsure_questions']
    assert records['one_owner_only_missed_links']==(3+2+0+2+2+3+2)*3*(4**3)
    bad_inputs=[(2,15,dict(rank=3)),(2,15,dict(freq=(0,0,0,0))),(2,0,dict())]
    for stage,union,args in bad_inputs:
        try: receive(groups,stage,union,15,**args)
        except ValueError: pass
        else: raise AssertionError('malformed projection')
    for a in range(16):
        for b in range(16):
            assert unpack(pack((a,b)))==(a,b)
    assert len(received)==6*(4**4)+3*(4**3)
    assert sum(classes.values())==ledger['total']==len(expected)==2*len(received)
    assert len(contrast)==3 and len({tuple(c['unavailable']) for c in contrast.values()})==2
    pin=sql_check(received,examples,expected)
    return dict(inputs=records,by_question=ledger,classes=classes,
                alternatives=patterns,withdraw_A=contrast,codebook=cost,rows_sha256=pin)


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
