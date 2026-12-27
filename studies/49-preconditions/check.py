"""Static comparison over generated cases. Programs are compiled and parsed but never executed."""
import ast,json,sqlite3
from hashlib import sha256
from pathlib import Path
from collections import Counter
from itertools import product
from contextlib import closing

if not __debug__: raise SystemExit('Use unoptimized Python')
ROOT=Path(__file__).resolve().parent
SQL=(ROOT/'rules.sql').read_text(encoding='utf8')
ALLOWED={'origin':'shared','edition':'v1','policy':'A','approval':'yes'}
ALT={'origin':'split','edition':'v0','policy':'B','approval':'no'}


def contracts(p):
    return dict(ALLOWED,policy=p),dict(ALT,policy='B' if p=='A' else 'A')


def programs(p,transfer=False):
    expected,opposite=contracts(p)
    def guard(k,v): return f'need(row, {k!r}, {v!r})'
    lines=[guard(k,v) for k,v in expected.items()]
    end=f'return issue(row, {p!r})'
    def code(tag,kind,body,final=end):
        return tag,kind,'def report(row):\n'+''.join('    '+line+'\n' for line in body+[final])
    if transfer:
        for key in ('unused','approval'):
            valid=key=='unused'
            yield code('break_'+key,'valid' if valid else 'loop_gap',
                       [f'for k, v in {tuple(expected.items())!r}:',
                        f'    if k == {key!r}:','        break','    need(row, k, v)'])
        return
    yield code('direct','valid',lines)
    yield code('reverse','valid',lines[::-1])
    yield code('repeat','valid',lines+lines[:1])
    yield code('arms','valid',["if row['arm']:",'    '+lines[0],'else:','    '+lines[0]]+lines[1:])
    # A second reader can recognize this known, pure helper without running it.
    yield code('batch','valid',[f'bundle(row, {tuple(expected.items())!r})'])
    # A simple loop is supported at the final reading level.
    yield code('loop','valid',[f'for k, v in {tuple(expected.items())!r}:','    need(row, k, v)'])
    yield code('loop_missing','loop_gap',[f'for k, v in {tuple(expected.items())[:-1]!r}:','    need(row, k, v)'])
    for i,k in enumerate(expected):
        rest=lines[:i]+lines[i+1:]
        yield code('drop_'+k,'drop',rest)
        yield code('arm_'+k,'arm_gap',rest+["if row['arm']:",'    '+lines[i]])
        yield code('change_'+k,'wrong',rest+[guard(k,opposite[k])])
    yield code('early','early',["if row['arm']:",'    '+end]+lines)
    yield code('opposite','sink',lines,f"return issue(row, {opposite['policy']!r})")
    yield code('contradiction','excess',lines+[guard('approval','no')])


class Outside(Exception): pass


def literal(node):
    if not isinstance(node,ast.Constant) or type(node.value)!=str: raise Outside
    return node.value


def paths(tree,expand):
    # Not a Python verifier. Only recognizes the shapes generated in programs().
    def unpack(pairs):
        for a in pairs.elts:
            if not isinstance(a,ast.Tuple) or len(a.elts)!=2: raise Outside
            yield tuple(map(literal,a.elts))
    def trace(block,arm):
        guards=[]
        for st in block:
            if isinstance(st,ast.If) and ast.unparse(st.test)=="row['arm']":
                branch=st.body if arm else st.orelse
                extra,impl=trace(branch,arm)
                guards.extend(extra)
                if impl is not None: return guards,impl
                continue
            if expand>=2 and isinstance(st,ast.For):
                if (ast.unparse(st.target)!='(k, v)' or not isinstance(st.iter,ast.Tuple)
                    or len(st.body)!=1 or ast.unparse(st.body[0])!='need(row, k, v)'
                    or st.orelse): raise Outside
                guards.extend(unpack(st.iter))
                continue
            if not isinstance(st,(ast.Expr,ast.Return)): raise Outside
            call=st.value
            if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Name): raise Outside
            if call.keywords or not call.args or ast.unparse(call.args[0])!='row': raise Outside
            fn=call.func.id
            args=call.args[1:]
            if isinstance(st,ast.Return):
                if fn!='issue' or len(args)!=1: raise Outside
                return guards,literal(args[0])
            if fn=='need' and len(args)==2:
                guards.append(tuple(map(literal,args)))
            elif expand and fn=='bundle' and len(args)==1 and isinstance(args[0],ast.Tuple):
                guards.extend(unpack(args[0]))
            else: raise Outside
        return guards,None
    assert len(tree.body)==1 and isinstance(tree.body[0],ast.FunctionDef)
    result=[trace(tree.body[0].body,b) for b in (False,True)]
    assert all(impl is not None for guards,impl in result)
    return result


def preflight(db,tree,expected,expand):
    try: routes=paths(tree,expand)
    except Outside: return ['outside','outside']
    # Standard Python sets and a relational specification of the same contract.
    ok=all(set(gs)==set(expected.items()) and dest==expected['policy'] for gs,dest in routes)
    py='allow' if ok else 'reject'
    for table in ['required','observed','paths']: db.execute('DELETE FROM '+table)
    db.executemany('INSERT INTO required VALUES (?,?)',expected.items())
    db.executemany('INSERT INTO paths VALUES (?,?)',[(i,dest) for i,(_,dest) in enumerate(routes)])
    db.executemany('INSERT INTO observed VALUES (?,?,?)',
                   [(i,k,v) for i,(gs,_) in enumerate(routes) for k,v in gs])
    sql=db.execute(SQL).fetchone()[0]
    assert sql==py
    return [py,sql]


def run(db):
    db.executescript("""PRAGMA temp_store=MEMORY;
    CREATE TEMP TABLE required(k TEXT PRIMARY KEY,v TEXT NOT NULL);
    CREATE TEMP TABLE paths(path INTEGER PRIMARY KEY,impl TEXT NOT NULL);
    CREATE TEMP TABLE observed(path INTEGER NOT NULL,k TEXT NOT NULL,v TEXT NOT NULL);""")
    cases=[]
    for p,transfer in product('AB',(False,True)):
        expected,_=contracts(p)
        for tag,kind,code in programs(p,transfer):
            # No program definition or row inspection until both passes complete.
            compile(code,'<generated>','exec')
            tree=ast.parse(code)
            simple=preflight(db,tree,expected,False)
            expanded=preflight(db,tree,expected,True)
            unrolled=preflight(db,tree,expected,2)
            relaxed=None
            if tag=='drop_approval':
                relaxed=preflight(db,tree,{k:v for k,v in expected.items() if k!='approval'},True)
                assert expanded==['reject']*2 and relaxed==['allow']*2
            cases.append(dict(id=p+'-'+tag,kind=kind,transfer=transfer,source=code,sha256=sha256(code.encode()).hexdigest(),
              expected='allow' if kind=='valid' else 'reject',native='allow',
              basic=simple,expanded=expanded,unrolled=unrolled,exploratory=relaxed))
    def counts(items):
        def total(extract):
            c=Counter(map(extract,items))
            return [c[k] for k in ['allow','reject','outside']]
        return dict(n=len(items),native=total(lambda x:x['native']),
            basic=total(lambda x:x['basic'][0]),expanded=total(lambda x:x['expanded'][0]),
            unrolled=total(lambda x:x['unrolled'][0]))
    later=[r for r in cases if r['transfer']]
    cases=[r for r in cases if not r['transfer']]
    data={k:counts([r for r in cases if r['expected']==k]) for k in ['allow','reject']}
    assert len(cases)==44 and len(later)==4
    assert all(r['unrolled']==[r['expected']]*2 for r in cases)
    assert all(r['unrolled']==['outside']*2 for r in later)
    return dict(cases=cases,aggregate=data,transfer=later,pairs=['Python','SQLite'],
        static=['allow','reject','outside'])


if __name__=='__main__':
    with closing(sqlite3.connect(':memory:')) as db:
        output=json.dumps(run(db),sort_keys=True,indent=2)
    saved=(ROOT/'results.json').read_bytes().replace(b'\r\n',b'\n')
    if saved!=(output+'\n').encode('utf-8'):
        raise SystemExit('results.json differs from the computed output')
    print(output)
