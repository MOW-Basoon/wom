"""Finite-study research prototype. Standard Python, no parser, no network or further I/O.
A rule is evaluated on every world ONCE and frozen; it must be a pure total function.
None denotes undefined result. None in an observation denotes no observation.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from math import prod
from types import MappingProxyType
import json

class StudyError(ValueError):
    pass

def require(test, why):
    if not test:
        raise StudyError(why)

def token(value):
    if value is None:
        return ('undefined',None)
    require(type(value) in (bool,int,str),'only bool, int, str and None')
    return type(value).__name__,value

def first(mask):
    return (mask & -mask).bit_length()-1

def union(masks):
    out=0
    for m in masks:
        out |= m
    return out

def restrict(all_rows,facts):
    for f in facts:
        all_rows &= f.mask
    return all_rows

class NoTruth:
    __slots__=()
    def __bool__(self):
        raise TypeError('select an explicit decision, or use & | ~ within a study')
    def __eq__(self,other):
        raise TypeError('use equals for a measure; inspect status for a finding')
    __hash__=None

@dataclass(frozen=True,eq=False,slots=True)
class Measure(NoTruth):
    frame: object
    title: str
    kind: str
    parts: tuple
    def match(self,value):
        item=token(value)
        return next((s for key,s in self.parts if key==item),0)
    def equals(self,value):
        require(token(value)[0]==self.kind,'mismatched literal type')
        return self.frame.logic('equals('+self.title+','+repr(value)+')',
                       self.match(value), self.match(None))
    def _logical(self):
        require(self.kind=='bool','a Boolean statement is required')
    def _pair(self,other):
        self._logical()
        require(type(other) is Measure and other.frame is self.frame,'different study or raw value')
        other._logical()
        return self.match(None)|other.match(None)
    def __and__(self,other):
        undefined=self._pair(other)
        return self.frame.logic('('+self.title+' & '+other.title+')',
                          self.match(True)&other.match(True),undefined)
    def __or__(self,other):
        undefined=self._pair(other)
        return self.frame.logic('('+self.title+' | '+other.title+')',
                         (self.match(True)|other.match(True))&~undefined,undefined)
    def __invert__(self):
        self._logical()
        return self.frame.logic('~('+self.title+')',self.match(False),self.match(None))

@dataclass(frozen=True,slots=True)
class Fact:
    name: str
    role: str
    version: str
    detail: str
    mask: int
    owner: object
    def describe(self):
        return [self.name,self.role,self.version,self.detail]

class Frame:
    def __init__(self,identifier,**domains):
        require(type(identifier) is str and identifier and domains,'explicit study and fields required')
        self.identifier=identifier
        entries={k:tuple(v) for k,v in domains.items()}
        for k,values in entries.items():
            require(values and all(v is not None for v in values),'nonempty known alternatives required')
            require(len(set(map(token,values)))==len(values) and len(set(map(type,values)))==1,
                    'distinct values of one type per field')
        n=prod(map(len,entries.values()))
        require(n<=65536,'outside the stated finite experiment budget')
        self.domains=MappingProxyType(entries)
        self.rows=tuple(MappingProxyType(dict(zip(entries,row,strict=True)))
                        for row in product(*entries.values()))
        self.all=(1<<n)-1
        self._fields={k:self.measure(k,lambda r,k=k:r[k],type(v[0])) for k,v in entries.items()}
    def measure(self,title,fn,kind=bool):
        require(type(title) is str and title and kind in (bool,str,int),'bad measure')
        masks={}
        for i,w in enumerate(self.rows):
            v=fn(w)
            require(v is None or type(v) is kind,'wrong value type in '+title)
            key=token(v)
            masks[key]=masks.get(key,0)|(1<<i)
        return Measure(self,title,kind.__name__,tuple(masks.items()))
    def logic(self,title,yes,undefined):
        require(not yes&undefined and (yes|undefined)&~self.all==0,'invalid truth table')
        return Measure(self,title,'bool',tuple((token(v),mask) for v,mask in (
            (False,self.all^(yes|undefined)),(True,yes),(None,undefined)) if mask))
    def observe(self,key,value,version):
        require(key in self.domains,'unknown field')
        mask=self.all if value is None else self._fields[key].match(value)
        require(mask,'observation outside domain')
        return Fact(key,'observation',version,repr(value),mask,self)
    def assume(self,key,statement,version):
        require(type(statement) is Measure and statement.frame is self,'foreign premise')
        statement._logical()
        require(not statement.match(None),'assumption undefined in at least one world')
        return Fact(key,'assumption',version,statement.title,statement.match(True),self)
    def field(self,key):
        return self._fields[key]

def classify(q,codes):
    undef=token(None)
    if not codes:
        return 'conflict'
    if undef in codes:
        return 'undefined' if len(codes)==1 else 'partial'
    if len(codes)>1:
        return 'open'
    if q.kind!='bool':
        return 'exact'
    return 'yes' if token(True) in codes else 'no'

@dataclass(frozen=True,eq=False,slots=True)
class Finding(NoTruth):
    question: str
    revision: int
    status: str
    support: tuple
    examples: tuple
    reused: bool
    owner: object

@dataclass(frozen=True,slots=True)
class Request:
    action: str
    field: str|None
    cost: int
    pair: tuple=()

@dataclass(frozen=True,slots=True)
class Snapshot:
    facts: tuple
    possible: int

class Book:
    """A book binds a registered question catalog and immutable evidence revisions."""
    def __init__(self,frame,questions,edition):
        require(questions and type(edition) is str and edition,'name this catalog')
        for name,q in questions.items():
            require(type(name) is str and name and type(q) is Measure and q.frame is frame,'wrong question')
            require(sum(mask.bit_count() for _,mask in q.parts)==len(frame.rows)
                    and union(mask for _,mask in q.parts)==frame.all,'incomplete partition')
        self.frame=frame
        self.edition=edition
        self.catalog=MappingProxyType(dict(questions))
        self._archive=[]
        self._cache={}
    @property
    def head(self):
        return len(self._archive)-1
    def snapshot(self,rev=None):
        r=self.head if rev is None else rev
        require(type(r) is int and 0<=r<=self.head,'unknown revision')
        return self._archive[r]
    def commit(self,facts):
        # Atomic, complete snapshots: an omitted fact is a deliberate withdrawal here.
        table={}
        for f in facts:
            require(type(f) is Fact and f.owner is self.frame,'wrong study')
            require(type(f.name) is str and f.name and f.name not in table,'bad or duplicate key')
            require(type(f.version) is str and f.version,'unversioned input')
            require(f.role in ('observation','assumption') and
                    ((f.role=='observation')==(f.name in self.frame.domains)),'incorrect role')
            table[f.name]=f
        require(set(self.frame.domains)<=table.keys(),'missing field, record unknown explicitly')
        records=tuple(table[k] for k in sorted(table))
        self._archive.append(Snapshot(records,restrict(self.frame.all,records)))
        return self.head
    def _calculate(self,name,rev):
        q=self.catalog[name]
        s=self.snapshot(rev)
        samples=tuple((c,first(mask&s.possible)) for c,mask in q.parts if mask&s.possible)
        allowed=union(mask for _,mask in q.parts if mask&s.possible)
        # Show enough facts to exclude all OTHER outputs. One minimal sufficient set.
        keep=list(s.facts)
        for fact in s.facts:
            test=[f for f in keep if f is not fact]
            if restrict(self.frame.all,test)&~allowed==0:
                keep=test
        return Finding(name,rev,classify(q,{c for c,_ in samples}),tuple(keep),samples,False,self)
    def check(self,name,rev=None):
        require(name in self.catalog,'unknown question')
        r=self.head if rev is None else rev
        s=self.snapshot(r)
        if rev is not None:
            return self._calculate(name,r)
        old=self._cache.get(name)
        if old is not None and old.revision==r:
            return old
        if (old is not None and all(f in s.facts for f in old.support)
                and all(s.possible&(1<<i) for _,i in old.examples)):
            # Support excludes new answers, and each old answer is still witnessed.
            result=Finding(name,r,old.status,old.support,old.examples,True,self)
        else:
            result=self._calculate(name,r)
        self._cache[name]=result
        return result
    def explain(self,finding):
        require(type(finding) is Finding and finding.owner is self,'foreign finding')
        return [(c,dict(self.frame.rows[i])) for c,i in finding.examples]
    def valid(self,finding):
        if type(finding) is not Finding or finding.owner is not self:
            return False
        if finding.question not in self.catalog or finding.revision!=self.head:
            return False
        q=self.catalog[finding.question]
        s=self.snapshot()
        if not all(f in s.facts for f in finding.support):
            return False
        codes={c for c,_ in finding.examples}
        if len(codes)!=len(finding.examples) or classify(q,codes)!=finding.status:
            return False
        expected=dict(q.parts)
        for c,i in finding.examples:
            if (c not in expected or type(i) is not int or not 0<=i<len(self.frame.rows)
                    or not (expected[c]&s.possible&(1<<i))):
                return False
        return restrict(self.frame.all,finding.support)&~union(expected[c] for c in codes)==0
    def needed(self,names,permitted,rev=None):
        qs=tuple(self.catalog[k] for k in names)
        fields=tuple(permitted)
        require(qs and len(set(fields))==len(fields) and all(k in self.frame.domains for k in fields),
                'specify distinct answerable fields')
        initial=self.snapshot(rev).possible
        if not initial:
            return Request('conflict',None,0)
        def fixed(mask):
            return all(sum(bool(m&mask) for _,m in q.parts)==1 for q in qs)
        if fixed(initial):
            return Request('done',None,0)
        # If two admissible worlds agree on all obtainable answers but differ on
        # the requested claim, no sequence of these questions can settle the claim.
        grouped={}
        rest=initial
        while rest:
            i=first(rest)
            rest &= rest-1
            key=tuple(self.frame.rows[i][k] for k in fields)
            if key in grouped and not fixed((1<<i)|(1<<grouped[key])):
                return Request('insufficient',None,0,(grouped[key],i))
            grouped[key]=i
        @lru_cache(None)
        def plan(mask):
            if fixed(mask):
                return (0,None)
            options=[]
            for name in fields:
                split=[m&mask for _,m in self.frame.field(name).parts if m&mask]
                if len(split)>1:
                    cost=mask.bit_count()+sum(plan(chunk)[0] for chunk in split)
                    options.append((cost,name))
            return min(options)
        cost,field=plan(initial)
        return Request('ask',field,cost)
    def receipt(self,name,rev=None):
        # Fresh canonical evidence for deterministic comparisons across processes.
        r=self.head if rev is None else rev
        result=self.check(name,r)
        s=self.snapshot(r)
        return {'study':self.frame.identifier,'catalog':self.edition,'revision':r,
            'question':name,'definition':self.catalog[name].title,
            'inputs':[f.describe() for f in s.facts],
            'support':[f.name for f in result.support],
            'status':result.status,'examples':[[list(c),w] for c,w in self.explain(result)]}
    def verify(self,name,raw,rev=None):
        # Requires an independent local copy of the catalog and input.
        def distinct(pairs):
            result=dict(pairs)
            require(len(pairs)==len(result),'duplicate field')
            return result
        require(type(raw) is str,'use JSON text')
        given=json.loads(raw,object_pairs_hook=distinct)
        want=self.receipt(name,rev)
        encode=lambda x:json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':'))
        require(encode(want)==encode(given),'not the registered result')
        return want
