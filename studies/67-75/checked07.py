"""Stronger implementation, same runtime. One typed source of each input.
Conditions identify their finite extensions, not their prose labels alone.
"""
from dataclasses import dataclass
from types import MappingProxyType
import evidence07 as core
from evidence07 import StudyError, require, token

@dataclass(frozen=True,slots=True,eq=False)
class Record:
    owner: object
    name: str
    role: str
    version: str
    raw: object

class Frame(core.Frame):
    def __init__(self,identifier,**domains):
        ordered={k:sorted(v,key=lambda x:repr(token(x))) for k,v in sorted(domains.items())}
        super().__init__(identifier,**ordered)
    def observe(self,key,value,version):
        super().observe(key,value,version)
        return Record(self,key,'observation',version,value)
    def assume(self,key,statement,version):
        super().assume(key,statement,version)
        return Record(self,key,'assumption',version,statement)
    def materialize(self,record):
        require(type(record) is Record and record.owner is self,'source record required')
        if record.role=='observation':
            return super().observe(record.name,record.raw,record.version)
        require(record.role=='assumption','unknown role')
        return super().assume(record.name,record.raw,record.version)

class Book(core.Book):
    def __init__(self,frame,questions,edition):
        require(type(frame) is Frame,'use the checked frame')
        super().__init__(frame,questions,edition)
        self._inputs=[]
    def _install(self,records):
        facts=tuple(self.frame.materialize(r) for r in records)
        index=MappingProxyType({r.name:r for r in records})
        n=super().commit(facts)
        self._inputs.append(index)
        return n
    def inputs(self,rev=None):
        self.snapshot(rev)
        return self._inputs[self.head if rev is None else rev]
    def commit(self,facts):
        require(self.head==-1,'supply the parent for edits')
        return self._install(tuple(facts))
    def revise(self,parent,change=(),withdraw=()):
        require(type(parent) is int and parent==self.head and parent>=0,'stale or missing parent')
        current=dict(self.inputs())
        touched=set()
        for k in withdraw:
            require(k in current and current[k].role=='assumption','withdraw a named assumption')
            del current[k]
            touched.add(k)
        for item in change:
            require(type(item) is Record and item.name not in touched,'duplicate change or cached input')
            current[item.name]=item
            touched.add(item.name)
        require(touched,'empty edit')
        return self._install(tuple(current.values()))
    def receipt(self,name,rev=None):
        value=super().receipt(name,rev)
        q=self.catalog[name]
        # Exact finite tables: equality on every allowed world of the declared
        # frame. Labels are retained as documentation. This does not attest to
        # truth outside the frame or the correctness of the originating survey.
        value['domain']={k:[list(token(v)) for v in vs] for k,vs in self.frame.domains.items()}
        value['extension']=[[list(c),hex(mask)] for c,mask in sorted(q.parts)]
        value['kind']=q.kind
        value['source_filters']=[[f.name,hex(f.mask)] for f in self.snapshot(rev).facts]
        return value
