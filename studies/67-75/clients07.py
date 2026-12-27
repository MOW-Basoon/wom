"""Two ordinary clients of evidence07. No new syntax."""
import evidence07
from itertools import combinations
from functools import lru_cache

PEOPLE='ABCD'
def network(limit=1,api=evidence07):
    Frame,Book=api.Frame,api.Book
    allowed={p:tuple(''.join(g) or '-' for k in range(limit+1)
                     for g in combinations(PEOPLE.replace(p,''),k)) for p in PEOPLE}
    f=Frame('nomination.'+str(limit),**allowed)
    def votes(w,x):
        return sum(x in peers for peers in w.values())
    two=f.measure('B receives exactly two',lambda w:votes(w,'B')==2)
    top=f.measure('B is the unique leader',lambda w:all(votes(w,p)<votes(w,'B') for p in 'ACD'))
    def mutual(x,y):
        return f.measure(x+' and '+y+' name each other',lambda w:x in w[y] and y in w[x])
    bc=mutual('B','C')
    return Book(f,dict(two=two,top=top,BC=bc,two_top=two&top,top_BC=top&bc,AD=mutual('A','D')),'nom.1')

@lru_cache(maxsize=32)
def total(frame,n):
    return frame.measure('nominations='+str(n),
         lambda w:sum(len(z) for z in w.values() if z!='-')==n)
def nomination_facts(book,obs,mode='free',versions=None):
    f=book.frame
    versions=versions or {}
    out=[]
    for p,x in zip(PEOPLE,obs,strict=True):
        out.append(f.observe(p,None if x=='?' else x,versions.get(p,'source-1')))
        if mode=='zero' and x=='?':
            out.append(f.assume('zero-'+p,f.field(p).equals('-'),'what-if-1'))
    if mode!='free' and mode!='zero':
        out.append(f.assume('total',total(f,int(mode)),'count-1'))
    return out

def panel(api=evidence07):
    Frame,Book=api.Frame,api.Book
    f=Frame('panel-five',pre=range(6),a=range(3),b=range(4),codeA=[0,1],codeB=[0,1])
    def a(w):
        return w['a'] if w['codeA'] else 2-w['a']
    def b(w):
        return w['b'] if w['codeB'] else 3-w['b']
    increase=f.measure('the share increased',lambda w:a(w)+b(w)>w['pre'])
    majority=f.measure('strict majority',lambda w:a(w)+b(w)>2)
    higher=f.measure('A has a higher share than B',lambda w:3*a(w)>2*b(w))
    difference=f.measure('net change in fifths',lambda w:a(w)+b(w)-w['pre'],int)
    return Book(f,dict(increase=increase,majority=majority,higher=higher,difference=difference,
                  joint=increase&higher),'panel.1')
def panel_facts(book,counts,codes):
    return [book.frame.observe(k,v,'form-1' if k.startswith('code') else 'data-1')
        for k,v in zip(('pre','a','b','codeA','codeB'),(*counts,*codes),strict=True)]
