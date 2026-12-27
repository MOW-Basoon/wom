from itertools import combinations
import machine as old


def encoding(m):
    status,edges=old.validate(old.declaration(m))
    assert status=='ready'
    source,_=old.build(edges)
    return tuple(source[x] for x in old.STATES)


def supports(m):
    e=old.validate(old.declaration(m))[1]
    return {a+b for a,b in combinations(old.FIELDS,2) if a+b in e or b+a in e}
