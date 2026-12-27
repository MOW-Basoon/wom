"""Object withdrawal vs permission withdrawal. Prior scripts are not run."""
from collections import Counter, defaultdict
from contextlib import closing
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json, sqlite3, sys

if not __debug__: raise SystemExit('assertions required')
ROOT=Path(__file__).resolve().parent
prev=ROOT.parent/'study-71'
assert sha256((prev/'model.py').read_bytes()).hexdigest()=='97804dca37718181e8fa9366650ddfd545f1b73545269920c73bce47bb5b149d'
sys.path.insert(0,str(prev))
from model import WORLDS, INITIAL, pack, check_links, labels
ROW=INITIAL[2]
assert ROW=='B-BB'


@lru_cache(None)
def evaluate(q,allow):
    assert q in 'EGT' and 0<=allow<=15
    possible=set()
    for w in WORLDS:
        if any(a!=b and allow&(1<<i) for i,(a,b) in enumerate(zip(ROW,w))):
            continue
        votes=Counter(w)
        possible.add({'E':votes['B']==2,'G':votes['B']>=2,
                      'T':votes['B']>max(votes[p] for p in 'ACD')}[q])
    assert possible
    return sum(1<<x for x in possible)


def profiles(q):
    adequate=lambda test:[m for m in range(16) if m.bit_count()==3 and
                          evaluate(test,m)==evaluate(test,15)]
    return list(product(adequate(q),adequate('T')))


def edits():
    # Position 0..3 first query, 4..7 second query. C = citation, D = both.
    for n in range(3):
        for positions in combinations(range(8),n):
            for changes in product('CD',repeat=n):
                c=[0,0]
                d=[0,0]
                for p,s in zip(positions,changes):
                    c[p//4] |= 1<<(p%4)
                    if s=='D': d[p//4] |= 1<<(p%4)
                yield (c[0],d[0],c[1],d[1])


def omit(pair):
    # Exactly three cited items per question.
    assert all(0<=v<=15 and v.bit_count()==3 for v in pair)
    a,b=((15-v).bit_length()-1 for v in pair)
    return a+4*b


def restore(token):
    assert type(token)==int and 0<=token<16
    return 15-(1<<(token%4)),15-(1<<(token//4))


def frequency(pair):
    return tuple(flag.bit_count() for flag in pack(pair))


def change(pair,policy):
    ca,da,cb,db=policy
    return pair[0]&ca,pair[1]&cb


def independent_sql(policies,rows):
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((ROOT/'rights.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO policies VALUES(?,?,?,?,?)',
                       [(i,*p) for i,p in reversed(list(enumerate(policies)))])
        db.execute("""INSERT INTO cells SELECT q,i,a,b,either,shared,a&ca,b&cb
                      FROM profiles CROSS JOIN policies""")
        got=db.execute('SELECT * FROM audit ORDER BY q,i,a,b').fetchall()
        assert got==sorted(rows)
        assert db.execute('SELECT q,m,result FROM truth ORDER BY q,m').fetchall()==[
            (q,m,evaluate(q,m)) for q in 'EGT' for m in range(16)]
    return sha256(json.dumps(got,separators=(',',':')).encode()).hexdigest()


def experiment(q,policies,rows):
    prior=(evaluate(q,15),evaluate('T',15))
    pool=profiles(q)
    by_freq=defaultdict(list)
    for pair in pool:
        by_freq[frequency(pair)].append(pair)
    counts=Counter()
    kinds=Counter()
    by_n=[Counter() for _ in range(3)]
    for i,policy in enumerate(policies):
        ca,da,cb,db=policy
        n=ca.bit_count()+cb.bit_count()
        now=(evaluate(q,15-da),evaluate('T',15-db))
        naive=(evaluate(q,15-(da|db)),evaluate('T',15-(da|db)))
        strict=(evaluate(q,15-ca),evaluate('T',15-cb))
        for a,b in pool:
            exact=change((a,b),policy)
            assert restore(omit((a,b)))==(a,b)
            assert change(restore(omit((a,b))),policy)==exact
            marked=pack((a,b))
            assert (check_links(marked,ca)[0],check_links(marked,cb)[1])==exact
            compatible=by_freq[frequency((a,b))]
            losses={change(pair,policy) for pair in compatible}
            hits={tuple(map(bool,k)) for k in losses}
            assert exact in losses
            rows.append((q,i,a,b,*exact,*now,len(losses),len(hits)))
            bucket=dict(combinations=1,unknown_links=len(losses)>1,unknown_questions=len(hits)>1)
            by_n[n].update(bucket)
            counts.update(bucket)
            for j in range(2):
                lost=bool(exact[j])
                same=now[j]==prior[j]
                kinds[('same' if same else 'changed')+('_lost' if lost else '_intact')]+=1
                # Original sufficient triples force singleton conclusions if untouched.
                assert lost or same
                all_cited=(a,b)[j]&(ca|cb)
                counts.update(dict(questions=1,global_extra_links=(all_cited&~exact[j]).bit_count(),
                    global_false_alert=bool(all_cited) and not lost,
                    global_wrong_status=naive[j]!=now[j],
                    citation_as_data_wrong=strict[j]!=now[j],
                    data_as_citation_wrong=not same,
                    use_only_missed_alert=lost and not ((a,b)[j]&(da,db)[j])))
    return dict(pairs=len(pool),count_patterns=len(by_freq),max_multiplicity=max(map(len,by_freq.values())),
                totals=counts,classes=kinds,by_changes=by_n)


def controls():
    # Same query, values, examples, citation frequencies, and one edit.
    a,b=(7,14),(14,7)
    assert a in profiles('G') and b in profiles('G')
    assert frequency(a)==frequency(b) and omit(a)!=omit(b)
    assert change(a,(1,0,0,0))==(1,0) and change(b,(1,0,0,0))==(0,0)
    assert change(a,(0,0,0,0))==change(b,(0,0,0,0))
    assert sorted(omit(x) for x in profiles('G'))==list(range(16))
    # Different profiles require different encodings for an arbitrary future edit.
    distinct=0
    for x,y in combinations(profiles('G'),2):
        assert any(change(x,p)!=change(y,p) for p in edits() if p[0].bit_count()+p[2].bit_count()==1)
        distinct+=1
    e=profiles('E')
    assert len(set(frequency(p) for p in e))==len(e)
    return dict(swap=[[labels(2,m) for m in p] for p in (a,b)],frequency=frequency(a),
                citation_A_first=[change(p,(1,0,0,0)) for p in (a,b)],
                E_A_cite_only=evaluate('E',15),E_A_data_removed=evaluate('E',14),
                T_A_data_removed=evaluate('T',14),separated=distinct)


def main():
    policies=list(edits())
    assert len(policies)==len(set(policies))==1+16+112
    rows=[]
    results={q:experiment(q,policies,rows) for q in 'EG'}
    assert len(rows)==20*129
    # For each of 12 off-diagonal cases, one of four differing slots is needed.
    g=results['G']['totals']
    assert g['unknown_links']==12*(4*2+(28-6)*4)
    assert g['unknown_questions']==12*(4*2+(16-4)*4)
    assert results['E']['totals']['unknown_links']==0
    return dict(groups=results,controls=controls(),row_pin=independent_sql(policies,rows))


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
