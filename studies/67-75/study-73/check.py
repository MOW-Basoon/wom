"""Separate an open research finding from a recipient's uncertainty about the finding."""
from collections import Counter, defaultdict
from contextlib import closing
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import json, sqlite3, sys

if not __debug__: raise SystemExit('assertions required')
ROOT=Path(__file__).resolve().parent
model=ROOT.parent/'study-71'/'model.py'
assert sha256(model.read_bytes()).hexdigest()=='97804dca37718181e8fa9366650ddfd545f1b73545269920c73bce47bb5b149d'
sys.path.insert(0,str(model.parent))
from model import DOMAINS, truth


def layouts():
    return [''.join(x) for x in product('VHD',repeat=4) if x.count('V')>=2]


def fill(partial, flags):
    return (''.join(xs) for xs in product(*[
        DOMAINS[i] if flag else (val,) for i,(flag,val) in enumerate(zip(flags,partial,strict=True))]))


@lru_cache(None)
def verdict(q,row):
    answers=set()
    for w in fill(row,[x=='?' for x in row]):
        result=w.count('B')>=2 if q=='G' else truth(w,{'E':'two','T':'top'}[q])
        answers.add(result)
    assert answers
    return sum(1<<x for x in answers)


def inspect(q,s,visible):
    # No claimant-supplied private values or verdicts here.
    assert all((v!='?')==(x=='V') for x,v in zip(s,visible,strict=True))
    options={verdict(q,row) for row in fill(visible,[x=='H' for x in s])}
    flat=verdict(q,visible)
    assert flat in (1,2,3) and options
    assert flat==3 or options=={flat}
    assert (1 in options or 3 in options)==bool(flat&1)
    assert (2 in options or 3 in options)==bool(flat&2)
    return flat,options


def judge(options,claim):
    if claim not in options:return 'refuted'
    if len(options)==1:return 'certified'
    return 'unresolved'


def sql_check(layout,observations,claims,coarse):
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((ROOT/'views.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO layouts VALUES(?)',[(s,) for s in reversed(layout)])
        assert db.execute('SELECT COUNT(*) FROM worlds').fetchone()==(256,)
        got=db.execute('SELECT * FROM recipient ORDER BY q,s,visible').fetchall()
        assert got==sorted(observations)
        reduced=db.execute('SELECT * FROM only_counts ORDER BY q,visible,h').fetchall()
        assert reduced==sorted(coarse)
        rows=db.execute('SELECT * FROM checks ORDER BY q,s,visible,usable,c').fetchall()
        assert rows==sorted(claims)
    return sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()


def only_counts(observations):
    # Follow-up: keep the number of hidden items but forget which missing item it is.
    buckets=defaultdict(list)
    for q,s,visible,flat,code,n in observations:
        buckets[q,visible,s.count('H')].append(code)
    rows=[]
    totals=Counter()
    for (q,v,h),values in buckets.items():
        combined=0
        for code in values:combined|=code
        rows.append((q,v,h,combined))
        assert len(values) in (1,2)
        if len(values)==1:continue
        assert v.count('?')==2 and h==1
        less_known=sum(c.bit_count()==1 and combined.bit_count()!=1 for c in values)
        totals.update(dict(pairs=1,different_sets=len(set(values))>1,
                           disjoint=not values[0]&values[1],formerly_known_views_lost=less_known,
                           extra_claims_unresolved=sum(judge({a for a in (1,2,3) if c&(1<<(a-1))},claim)!='unresolved'
                                 and judge({a for a in (1,2,3) if combined&(1<<(a-1))},claim)=='unresolved'
                                 for c in values for claim in (1,2,3))))
    assert totals['pairs']==3*6*16
    return rows,totals


def controls():
    # Single H. A and D nominate B, B nominates nobody. E is never open for the issuer.
    assert inspect('E','VVHV','B-?B')==(3,{1,2})
    assert inspect('E','VVDV','B-?B')==(3,{3})
    assert inspect('T','VVHV','B-?B')==(2,{2})
    # H and D. B can nominate nobody or C, A unavailable, C and D nominate B.
    assert inspect('T','DHVV','??BB')==(3,{2,3})
    assert verdict('T','?-BB')==2 and verdict('T','?CBB')==3
    assert inspect('E','HDVV','??BB')==(3,{1,2})
    assert inspect('E','DHVV','??BB')==(3,{3})
    return dict(swap={'HDVV':[1,2],'DHVV':[3]},E_hidden=[1,2],E_unused=[3],T_hidden=[2],
                T_mixed={'pattern':'DHVV','visible':'??BB','private_versions':{'?-BB':2,'?CBB':3}})


def run():
    grid=layouts()
    assert len(grid)==33
    observations=[]
    claims=[]
    by_q=defaultdict(Counter)
    by_policy=defaultdict(Counter)
    totals=Counter()
    outcomes=Counter()
    for q in 'EGT':
        for s in grid:
            kinds='H'*s.count('H')+'D'*s.count('D') or 'all'
            for visible in fill('????',[x=='V' for x in s]):
                flat,opts=inspect(q,s,visible)
                code=sum(1<<(val-1) for val in opts)
                count=4**s.count('H')
                observations.append((q,s,visible,flat,code,count))
                # The evaluator observes all admissible senders. The recipient does not know which one.
                obs=Counter(views=1,known=int(len(opts)==1),uncertain=int(len(opts)>1),
                            open_known=int(opts=={3}),open_impossible=int(flat==3 and 3 not in opts),
                            either_open_or_decided=int(3 in opts and len(opts)>1))
                assert obs['uncertain']==obs['open_impossible']+obs['either_open_or_decided']
                for usable in fill(visible,[x=='H' for x in s]):
                    actual=verdict(q,usable)
                    obs['issuers']+=1
                    assert actual in opts
                    for candidate in (1,2,3):
                        check=judge(opts,candidate)
                        valid=candidate==actual
                        assert check!='refuted' or not valid
                        assert check!='certified' or valid
                        assert check!='unresolved' or any((alternative==candidate)!=valid for alternative in opts)
                        claims.append((q,s,visible,usable,actual,flat,code,candidate,check))
                        outcomes[check+('_correct' if valid else '_wrong')]+=1
                        obs.update(dict(offers=1,
                            flat_bad_accept=candidate==flat and not valid,
                            flat_bad_reject=candidate!=flat and valid,
                            flat_matching_unproved=candidate==flat and valid and len(opts)>1,
                            possible_bad_accept=candidate in opts and not valid,
                            honest_unresolved=valid and check=='unresolved'))
                by_q[q].update(obs)
                by_policy[kinds].update(obs)
                totals.update(obs)
    assert len(observations)==3*(256+8*64+24*16)==totals['views']
    assert totals['issuers']==3*(256+4*256+4*64+6*256+12*64+6*16)
    assert len(claims)==3*totals['issuers']
    assert totals['known']+totals['uncertain']==totals['views']
    assert totals['flat_bad_accept']==totals['flat_bad_reject']
    assert not any(by_policy[k]['either_open_or_decided'] for k in ('all','D','H','DD','HH'))
    coarse,cost=only_counts(observations)
    return dict(counts_only=cost,totals=totals,by_question=by_q,by_pattern=by_policy,decisions=outcomes,
                examples=controls(),row_pin=sql_check(grid,observations,claims,coarse))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
