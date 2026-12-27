"""Construct fresh findings using the original 07 library, never as old signed records."""
from collections import Counter
from dataclasses import replace
from pathlib import Path
import sys
P = Path(__file__).resolve().parent.parent


def replay(old, new, cases):
    sys.path.insert(0,str(P))
    import checked07 as api
    from clients07 import network, nomination_facts
    stats = Counter()
    book = network(api=api)
    table = {''.join(w[x] for x in 'ABCD'):j for j,w in enumerate(book.frame.rows)}
    assert len(table)==256
    by_target = [[] for r in new]
    for i,k,previous,now,*flags in cases:
        if flags[-1]: by_target[k].append((old[i],previous,flags))
    for k,(row,z) in enumerate(new):
        changes = nomination_facts(book,row,versions={x:'case-'+str(k) for x in 'ABCD'})
        if z:
            changes.append(book.frame.assume('zero-C',book.frame.field('C').equals('-'),'case-'+str(k)))
        if k==0: book.commit(changes)
        else: book.revise(k-1,changes,withdraw=['zero-C'] if new[k-1][1] and not z else [])
        facts = {f.name:f for f in book.snapshot().facts}
        assert book.head==k and ('zero-C' in facts)==z
        for (v,q,m,n,p),previous,flags in by_target[k]:
            _,ent,_,wit,_,_ = flags
            # A binary open conclusion needs no exclusion. A singleton needs retained constraints.
            names = set()
            if previous!=3:
                assert ent
                for j,x in enumerate('ABCD'):
                    if m & (1<<j) and (j!=2 or v==2): names.add(x)
                if m & 16: names.add('zero-C' if z else 'C')
            support = tuple(facts[x] for x in sorted(names))
            examples = []
            for truth,c in [(False,n),(True,p)]:
                if c is None: continue
                # No search. Fill every remaining unknown with no nomination in this example only.
                ex = 'B-'+c+'B' if wit else row.replace('?','-')
                assert wit or previous!=3
                examples.append((api.token(truth),table[ex]))
            status = ('','no','yes','open')[previous]
            finding = api.core.Finding(q,k,status,support,tuple(examples),False,book)
            assert book.valid(finding)
            assert not book.valid(replace(finding,revision=k-1))
            assert not book.valid(replace(finding,examples=()))
            stats['fresh_valid']+=1
            stats['prior_revision_rejected']+=1
            stats['empty_examples_rejected']+=1
            stats['open' if previous==3 else 'singleton']+=1
    return stats
