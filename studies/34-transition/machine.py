"""An output table for the finite synthetic correction policies."""
from itertools import product

FIELDS='RPT'
STATES=tuple(''.join(t) for t in product('01',repeat=3))
ACTIONS=tuple(f+b for f in FIELDS for b in '01')
PAIRS=tuple(''.join(t) for t in product(FIELDS,repeat=2))


def declaration(m):
    return [(p,(m>>i)&1) for i,p in enumerate(PAIRS)]


def validate(rows):
    # Boundary: typed pairs (str, integer or None). No parsing claim.
    flags={}
    for p,v in rows:
        if p not in PAIRS or p in flags or v not in (0,1,None):
            return 'conflict',None
        flags[p]=v
    if len(flags)!=9:
        return 'missing',None
    if None in flags.values():
        return 'unknown',None
    return 'ready',frozenset(p for p,v in rows if v==1)


def change(x,a):
    i=FIELDS.index(a[0])
    return x[:i]+a[1]+x[i+1:]


def output(x,h):
    for a in h:
        x=change(x,a)
    return int(x=='111')


def build(edges):
    # Work backwards. A row is (answer now, transitions to classes at next step).
    initial={}
    table={}
    for stage in ('end',*FIELDS,'start'):
        mapping={}
        for x in STATES:
            choices=tuple((a,initial[a[0] if stage=='start' else 'end'][change(x,a)])
                          for a in ACTIONS if stage=='start' or stage+a[0] in edges)
            mapping[x]=(output(x,()),choices)
        keys=sorted(set(mapping.values()))
        initial[stage]={x:keys.index(y) for x,y in mapping.items()}
        table[stage]=tuple((value,dict(jumps)) for value,jumps in keys)
    return initial['start'],table
