"""A closed simulation of exact policy questions about 15 synthetic classifications, with and without missing replies."""
from pathlib import Path
from functools import lru_cache
from itertools import product,combinations
from contextlib import closing
import sqlite3,json
if not __debug__:raise SystemExit('enable assertions')
D=Path(__file__).resolve().parent
from collections import defaultdict
R=D
POL=range(256)
Z=tuple(range(4))
U=(1<<15)-1
PAIRS=list(combinations(range(15),2))

def maps():
    def standard(code):
        labels=list(dict.fromkeys(code))
        return tuple(labels.index(x) for x in code)
    raw={standard(code) for code in product(Z,repeat=4)}
    table={sum(x*4**(3-i) for i,x in enumerate(r)):r for r in raw}
    assert len(table)==len(raw)==15
    return dict(sorted(table.items()))


def compute(w,h,mapping,policy,target):
    # For each observation ask whether a DIFFERENT old state still explains it.
    messages=[t if policy&(1<<i) else -1 for i,(_,_,_,t) in enumerate(h)]
    risk=0
    for i,(z,f,_,_) in enumerate(h):
        peers=[j for j,(u,g,_,_) in enumerate(h)
               if z!=u and mapping[z]==mapping[u] and (not target or f==g)]
        if peers and all(messages[j]!=messages[i] for j in peers):risk+=w[z]
    return risk


def evaluate(db,w,h,m):
    db.executescript((R/'partitions.sql').read_text(encoding='utf8'))
    db.executemany('INSERT INTO states VALUES (?,?)',reversed(list(enumerate(w))))
    db.executemany('INSERT INTO policies VALUES (?)',[(p,) for p in reversed(POL)])
    db.executemany('INSERT INTO alternatives VALUES (?,?,?,?)',[(i,z,f,t) for i,(z,f,q,t) in enumerate(h)])
    sql={}
    for k,p,x,n,r in db.execute('SELECT * FROM risks ORDER BY newly_known DESC,p'):
        assert n==484 and (k,p,x) not in sql
        sql[k,p,x]=r
    assert len(sql)==15*256*2
    risk={}
    for k,p,x in product(m,POL,(0,1)):
        v=compute(w,h,m[k],p,x)
        assert v==sql.pop((k,p,x))
        risk[k,p,x]=v
    assert not sql
    return risk



def prior():
    w=[75,45,45,77]
    h=[]
    for z,f in product(Z,(0,1)):
        n,s=divmod(z,2)
        h.append([z,f,int(n!=s),1-(n if f==0 else s)])
    maps_by_id=maps()
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('PRAGMA temp_store=MEMORY')
        risk=evaluate(db,w,h,maps_by_id)
    return list(maps_by_id),[(i,p,x,int(risk[k,p,x]==0))
        for (i,k),p,x in product(enumerate(maps_by_id),POL,range(2))]


def fixed(cuts):
    # Hitting all 105 pairs. Any solution must include a test for an unresolved pair.
    cover={p:sum(1<<j for j,(a,b) in enumerate(PAIRS) if (s>>a^s>>b)&1) for p,s in cuts.items()}
    choices=sorted([(tuple(p for p,v in cover.items() if v>>j&1),j) for j in range(105)],key=lambda t:(len(t[0]),t))
    assert choices[0][0]
    @lru_cache(None)
    def search(rest,budget):
        if not rest:return ()
        if not budget:return None
        # Every clique of indistinguishable rows needs a different future answer string per row.
        sizes=[1]*15
        for j,(a,b) in enumerate(PAIRS):
            if rest>>j&1:
                sizes[a]+=1
                sizes[b]+=1
        if max(sizes)>2**budget:return None
        options=next(c for c,j in choices if rest>>j&1)
        for p in sorted(options,key=lambda p: (-(rest&cover[p]).bit_count(),p)):
            sub=search(rest&~cover[p],budget-1)
            if sub is not None:return (p,)+sub
        return None
    for depth in range(15):
        found=search((1<<105)-1,depth)
        if found is not None:
            assert len(found)==depth
            return sorted(found)
    raise AssertionError('no separation')


def adaptive(cuts):
    @lru_cache(None)
    def ask(group,budget):
        if group.bit_count()>2**budget:return None
        if not group&(group-1):return group.bit_length()-1
        # Collapse only splits with the same yes-set. Complementary yes-sets are distinct.
        splits={group&s:p for p,s in reversed(list(cuts.items())) if group&s and group&~s}
        for yes,p in sorted(splits.items(),key=lambda item:(abs(group.bit_count()-2*item[0].bit_count()),item[1])):
            no=group^yes
            left=ask(no,budget-1)
            if left is not None:
                right=ask(yes,budget-1)
                if right is not None:return [p,left,right]
        return None
    for d in range(15):
        tree=ask(U,d)
        if tree is not None:break
    depths=[]
    for i in range(15):
        branch=tree
        steps=0
        while isinstance(branch,list):
            p=branch[0]
            branch=branch[1+((cuts[p]>>i)&1)]
            steps+=1
        assert branch==i
        depths.append(steps)
    assert max(depths)==d
    return d,tree,depths


def bounds(cuts,labels,x):
    # Short certificates, without the two optimisation recurrences.
    if not x:
        balanced=[p for p,m in cuts.items() if m.bit_count() in (7,8)]
        size=[len({tuple((cuts[p]>>i)&1 for p in group) for i in range(15)})
               for group in combinations(balanced,4)]
        assert len(balanced)==6 and len(size)==15 and max(size)<15
        assert 2**3<15
        return dict(balanced=balanced,distinct=size)
    center=labels.index(20)
    leaves=[]
    for i in range(15):
        options=[p for p,s in cuts.items() if (s>>center^s>>i)&1]
        if len(options)==1:leaves.append([labels[i],options[0]])
    assert len({p for k,p in leaves})==6
    return dict(center=20,leaves=leaves)


def test(db,labels,answers,x):
    masks={p:0 for p in range(256)}
    for i,p,t,ok in answers:
        if x==t and ok:masks[p]|=1<<i
    reduced={}
    for p,s in masks.items():reduced.setdefault(s,p)
    cuts={p:s for s,p in reduced.items() if s!=U}
    assert 0 not in reduced and reduced[U]==0
    assert cuts==dict(db.execute('SELECT p,support FROM representative WHERE x=?',(x,)))
    pairs={(p,a,b) for p,s in cuts.items() for a,b in PAIRS if (s>>a^s>>b)&1}
    assert pairs==set(db.execute('SELECT p,l,r FROM distinguishes WHERE x=?',(x,)))
    selected=fixed(cuts)
    db.executemany('INSERT INTO picked VALUES (?,?)',[(x,p) for p in selected])
    sql={(l,r):a^b for l,r,a,b in db.execute('SELECT l,r,bits,alternative FROM loss WHERE x=?',(x,))}
    assert len(sql)==105
    signatures=[tuple((cuts[p]>>k)&1 for p in selected) for k in range(15)]
    assert len(set(signatures))==15
    for (a,b),delta in sql.items():
        assert delta and delta==sum((u^v)<<j for j,(u,v) in enumerate(zip(signatures[a],signatures[b])))
    # One missing answer. Every selected test has a pair that agrees on all others.
    losses=[]
    for j,p in enumerate(selected):
        indist=[(a,b) for (a,b),v in sql.items() if v==1<<j]
        a,b=min(indist)
        common=[v if t!=j else None for t,v in enumerate(signatures[a])]
        keep=[i for i,s in enumerate(signatures) if all(v is None or v==s[t] for t,v in enumerate(common))]
        assert keep==[a,b]
        disputed=[q for q,s in masks.items() if (s>>a^s>>b)&1]
        assert p in disputed
        losses.append(dict(missing=p,known=common,possible=[labels[a],labels[b]],unresolved=len(disputed),
                           other=next((q for q in disputed if q!=p),None),ambiguous_pairs=len(indist)))
    bad=next((p,q) for p,q in combinations(cuts,2) if cuts[p]&~cuts[q]==0 or cuts[q]&~cuts[p]==0)
    p,q=sorted(bad,key=lambda i:cuts[i].bit_count())
    assert cuts[p] and U&~cuts[q] and cuts[p]&~cuts[q]==0
    contradiction=[[p,1],[q,0]]
    lengths,tree,depths=adaptive(cuts)
    # Decode every profile into all of its original decisions, including equivalent policy IDs.
    recovered={sig:i for i,sig in enumerate(signatures)}
    for i,p,t,ok in answers:
        if t==x:assert (masks[p]>>recovered[signatures[i]])&1==ok
    cert=bounds(cuts,labels,x)
    assert (len(selected),lengths)==[(5,4),(6,6)][x]
    # Wrong but admissible input is different from a contradiction.
    false_ok=[]
    for i,s in enumerate(signatures):
        for col,p in enumerate(selected):
            flip=s[:col]+(1-s[col],)+s[col+1:]
            if flip in recovered:false_ok.append([labels[i],p,labels[recovered[flip]]])
    assert len(false_ok)==2*sum(r['ambiguous_pairs'] for r in losses)
    return dict(certificate=cert,accepted_errors=len(false_ok),flips=len(selected)*15,example=false_ok[0],
        distinct=len(reduced),varying=len(cuts),separations=len(pairs),minimum=len(selected),
        selected=selected,depth=lengths,tree=tree,depths=depths,losses=losses,contradiction=contradiction,
        constant_error=[[0,0]],signatures=signatures)


def six(cuts):
    # All tests must have distinct answer columns at length six.
    # Track pairs that need two / at least one further distinction.
    cover=[sum(1<<j for j,(a,b) in enumerate(PAIRS) if (s>>a^s>>b)&1) for s in cuts]
    options=[sum(1<<i for i,v in enumerate(cover) if v>>j&1) for j in range(105)]
    index=sorted(range(105),key=lambda j:options[j].bit_count())
    incident=[sum(1<<j for j,ab in enumerate(PAIRS) if k in ab) for k in range(15)]
    calls=[0]*7
    def find(twice,once,available,b):
        calls[b]+=1
        if not once:return True
        if not b or (twice and b<2):return False
        if any((twice&v).bit_count()>=1<<(b-1) for v in incident):return False
        need=twice or once
        required=next(j for j in index if need>>j&1)
        choices=options[required]&available
        while choices:
            bit=choices&-choices
            choices^=bit
            available^=bit
            col=cover[bit.bit_length()-1]
            if find(twice&~col,(once&~col)|twice,available,b-1):return True
        return False
    assert not find((1<<105)-1,(1<<105)-1,(1<<len(cuts))-1,6)
    return calls


def inspect(db,policy,masks):
    db.execute('DELETE FROM chosen')
    db.executemany('INSERT INTO chosen VALUES (?,?)',enumerate(policy))
    def test(i,p):return masks[p]>>i&1
    sql={(i,j):[a,b,c] for i,j,a,b,c in db.execute('SELECT * FROM gap')}
    assert len(sql)==105
    for i,j in PAIRS:
        diff=[p for p in policy if test(i,p)!=test(j,p)]
        assert sql[i,j]==[len(diff),len(set(diff)),len({masks[p] for p in diff})]
    counts=[len({tuple(test(k,p) for i,p in enumerate(policy) if i!=lost)
                 for k in range(15)}) for lost in range(len(policy))]
    assert list(enumerate(counts))==db.execute('SELECT * FROM drop_one ORDER BY missing').fetchall()
    minimum=list(map(min,zip(*sql.values())))
    assert (min(counts)==15)==(minimum[0]>=2)
    return {'list':policy,'distinct_after_one_missing':counts,'min_gap':minimum}


def context(db,x,labels,answers,profile):
    data=[(i,p,t) for i,p,z,t in answers if z==x]
    db.execute('DELETE FROM source')
    db.executemany('INSERT INTO source VALUES (?,?,?)',data)
    masks={p:0 for p in range(256)}
    for i,p,t in data:masks[p]|=t<<i
    assert masks==dict(db.execute('SELECT * FROM columns_by_policy'))
    groups=defaultdict(list)
    for p,s in masks.items():groups[s].append(p)
    cuts=[s for s in groups if s!=32767]
    original=profile['selected']
    assert len(original)==[5,6][x]
    result={'baseline':inspect(db,original,masks),'repeat':inspect(db,original+original,masks)}
    if not x:
        assert len(cuts)==50
        result['not_six']=six(cuts)
        proposed=[1,4,5,16,24,64,72]
        assert len(set(masks[p] for p in proposed))==7
    else:
        forced=[]
        for i,j in PAIRS:
            options=[s for s in cuts if (s>>i^s>>j)&1]
            if len(options)==1:forced.append([labels[i],labels[j],groups[options[0]]])
        assert len(forced)==6 and len(set(p for _,_,g in forced for p in g))==18
        assert all(len(g)==3 and (i==20 or j==20) for i,j,g in forced)
        proposed=sorted(p for _,_,g in forced for p in g[:2])
        result['forced']=forced
    result['proposed']=inspect(db,proposed,masks)
    assert result['proposed']['min_gap']==[2,2,2-x]
    assert result['repeat']['min_gap']==[2,1,1]
    return result



def run():
    labels,answers=prior()
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('PRAGMA temp_store=MEMORY')
        db.executescript((D/'questions.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO answer VALUES (?,?,?,?)',reversed(answers))
        profiles=[test(db,labels,answers,x) for x in range(2)]
        db.executescript((D/'loss.sql').read_text(encoding='utf8'))
        contexts=[context(db,x,labels,answers,p) for x,p in enumerate(profiles)]
    return {'67':dict(labels=labels,inputs=len(answers),profiles=profiles),
            '68':dict(contexts=contexts)}


if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
