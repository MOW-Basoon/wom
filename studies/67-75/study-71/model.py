"""Synthetic, finite nomination records. No prior experiment is executed."""
from itertools import combinations, product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PEOPLE = 'ABCD'
QUESTIONS = ('two','top')
INITIAL = ('B--B','B-?B','B-BB')
DOMAINS = [tuple(y for y in '-ABCD' if y!=x) for x in PEOPLE]
WORLDS = tuple(''.join(w) for w in product(*DOMAINS))


def matches(row, w):
    return all(a=='?' or a==b for a,b in zip(row,w,strict=True))


def truth(w, q):
    if q=='two': return w.count('B')==2
    assert q=='top'
    return all(w.count('B')>w.count(p) for p in 'ACD')


def answer(row, q):
    possible = {truth(w,q) for w in WORLDS if matches(row,w)}
    assert possible
    return sum(1<<x for x in possible)


def sources():
    previous=json.loads((HERE.parent/'results.json').read_bytes())
    old,cost=previous['69'],previous['70-cost']
    assert cost['group_sizes']==[1,2,3,4,1,4]
    return old['rows']


def atoms(v):
    # Slot C is an assumption at 0, no active item at 1 and an observation at 2.
    return ('ABZD','AB.D','ABCD')[v]


def labels(v,mask):
    return ''.join(x for i,x in enumerate(atoms(v)) if mask&(1<<i))


def catalog():
    # Keep the original examples fixed even when a different adequate support is used.
    src=sources()
    out=[]
    for v,row in enumerate(INITIAL):
        pairs=[]
        for q in QUESTIONS:
            r,=[r for r in src if r['version']==v and r['question']==q]
            needed=len(r['canonical_support'])
            given={bool(a[1]):''.join(w[p] for p in PEOPLE) for a,w in r['canonical_examples']}
            old=answer(row,q)
            assert sum(1<<x for x in given)==old
            assert all(matches(row,w) and truth(w,q)==t for t,w in given.items())
            supports=[]
            for indices in combinations([i for i,x in enumerate(row) if x!='?'],needed):
                subset=''.join(a if i in indices else '?' for i,a in enumerate(row))
                if answer(subset,q)==old:
                    supports.append(sum(1<<i for i in indices))
            chosen=sum(1<<atoms(v).index('Z' if n=='zero-C' else n) for n in r['canonical_support'])
            assert chosen in supports
            pairs.append([(m,old,tuple(sorted(given.values()))) for m in supports])
        out.extend((v,t,u) for t,u in product(*pairs))
    assert [sum(r[0]==v for r in out) for v in range(3)]==[2,1,4]
    return out


def events(v):
    # K keeps the original ID. R reissues the same value. W removes it. X changes it.
    # At v=0, R replaces the assumption by an explicit answer of no nomination.
    old=INITIAL[v]
    changed='-AB-' if v==0 else '-A--'
    for ops in product(*(('K','N','B') if x=='?' else tuple('KRWX') for x in old)):
        row=''.join(dict(K=x,R=x,W='?',X=y,N='-',B='B')[op]
                    for op,x,y in zip(ops,old,changed,strict=True))
        lost=sum(1<<i for i,(op,x) in enumerate(zip(ops,old)) if op!='K' and x!='?')
        yield ''.join(ops),row,lost


def pack(masks):
    return tuple(sum(1<<j for j,m in enumerate(masks) if (1<<i)&m) for i in range(4))


def unpack(bits):
    assert len(bits)==4 and all(type(x) is int and 0<=x<4 for x in bits)
    return tuple(sum(1<<i for i,owner in enumerate(bits) if owner&(1<<j)) for j in range(2))


def check_links(bits,lost):
    return unpack(tuple(flag if lost&(1<<i) else 0 for i,flag in enumerate(bits)))
