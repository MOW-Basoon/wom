"""Can an earlier conclusion survive even though its cited example changed?"""
from collections import Counter
from contextlib import closing
from hashlib import sha256
from itertools import product
from pathlib import Path
import json, sqlite3

if not __debug__: raise SystemExit("assertions needed")
ROOT = Path(__file__).resolve().parent
PREV = ROOT.parent / 'study-69'
PEOPLE = 'ABCD'
TAGS = ('A','B','C','D','zero-C')
BASE = ('B-?B','B-?B','B-BB')
RULES = ('two','top')
DOM = [tuple(x for x in '-ABCD' if x != p) for p in PEOPLE]
WORLDS = [''.join(xs) for xs in product(*DOM)]


def inputs():
    return json.loads((ROOT.parent/'results.json').read_bytes())['69']


def answers(worlds, q):
    def truth(w):
        if q == 'two': return w.count('B') == 2
        assert q == 'top'
        return all(w.count('B') > w.count(p) for p in 'ACD')
    return sum(1 << v for v in {truth(w) for w in worlds})


def matching(row, z, mask=31):
    terms = [(i, x) for i, x in enumerate(row) if mask & (1 << i) and x != '?']
    if z and mask & 16: terms.append((2,'-'))
    return [w for w in WORLDS if all(w[i] == x for i,x in terms)]


def originals(previous):
    # Reconstruct the 73 prior valid reports. Only examples that match the old facts.
    rows = []
    with closing(sqlite3.connect(':memory:')) as sql:
        sql.executescript((PREV/'conditions.sql').read_text(encoding='utf8'))
        for old in previous['rows']:
            v, q = old['version'], old['question']
            sql.execute('DELETE FROM config')
            sql.execute('DELETE FROM trials')
            sql.execute('INSERT INTO config VALUES (?,?)',(v,int(q=='top')))
            live = matching(BASE[v],v==0)
            answer = answers(live,q)
            assert old['status'] == ('','no','yes','open')[answer]
            examples = [[w[2] for w in live if answers([w],q)==a] or [None] for a in (1,2)]
            records = [(m,n,p) for m in range(32 if v==0 else 16) for n,p in product(*examples)]
            sql.executemany('INSERT INTO trials VALUES(?,?,?,?)',[(i,*r) for i,r in enumerate(records)])
            valid = [(m,n,p) for m,n,p in records if answers(matching(BASE[v],v==0,m),q)==answer]
            valid_sql = [records[i] for i,s,e in sql.execute('SELECT * FROM verdict ORDER BY id') if s and e]
            assert valid == valid_sql and len(valid) == old['counts']['valid']
            rows.extend((v,q,*r) for r in valid)
    assert len(rows) == len(set(rows)) == previous['counts']['valid'] == 73
    return rows


def targets():
    for c,z in [('?',True),('?',False),*((x,False) for x in DOM[2])]:
        base = 'B-' + c + 'B'
        yield base, z
        for i in (0,1,3):
            for x in ('?',*DOM[i]):
                if x != base[i]:
                    yield base[:i]+x+base[i+1:], z


def reuse(old, new):
    # The caller fixes the question, domain, prior validation and source version.
    # Here nonemptiness follows directly from independent, legal field values.
    v,q,m,n,p = old
    row,z = new
    if len(row)!=4 or any(x not in ('?',*xs) for x,xs in zip(row,DOM)):
        raise ValueError('invalid response')
    if z and row[2] != '?': raise ValueError('not a missing response')
    before = BASE[v] + ('-' if v==0 else '?')
    after = row + ('-' if z else '?')
    forced = row[:2] + ('-' if z else row[2]) + row[3]
    selected = [i for i in range(5) if m & (1<<i)]
    names = all(i<4 or z for i in selected)
    raw_matches = all(before[i]==after[i] for i in selected)
    entailed = all(before[i]=='?' or forced[2 if i==4 else i]==before[i] for i in selected)
    examples = all(all(x=='?' or x==y for x,y in zip(forced,'B-'+c+'B')) for c in (n,p) if c is not None)
    assert not raw_matches or (entailed and names)
    return (names,entailed,raw_matches,examples,entailed and examples,
            examples if n is not None and p is not None else entailed)


def controls():
    # One changed condition at a time, beyond the 78-record target frame.
    old = (1,'top',11,None,'-')
    assert answers(matching(BASE[1],False,11),'top')==2
    assert reuse(old,('B-?B',False))[-1]
    assert answers(matching('B-?B',False),'two')==3
    assert answers(matching('B-BB',True),'top')==0
    try: reuse(old,('B-BB',True))
    except ValueError as e: assert str(e)=='not a missing response'
    else: raise AssertionError('contradiction passed')
    return {'different_predicate':{'old_top':2,'new_two':3,'scope':'different question'},
            'inconsistent':{'worlds':0,'scope':'rejected by input guard'}}


def coverage(old, prior, cases, db):
    # One cell per old question-stage / new input, not per earlier alternative.
    canonical = set()
    for r in prior['rows']:
        m = sum(1 << TAGS.index(x) for x in r['canonical_support'])
        given = {t[1]:ex['C'] for t,ex in r['canonical_examples']}
        canonical.add(old.index((r['version'],r['question'],m,given.get(False),given.get(True))))
    assert len(canonical)==6
    cells = {}
    for i,k,previous,now,*flags in cases:
        key = old[i][:2]+(k,)
        result = cells.setdefault(key,[int(previous==now),0,0])
        assert result[0]==int(previous==now)
        if i in canonical: result[1]=flags[-1]
        result[2] |= flags[-1]
    assert len(cells)==6*78
    db.execute('CREATE TABLE canonical(i INTEGER PRIMARY KEY)')
    db.executemany('INSERT INTO canonical VALUES(?)',[(i,) for i in canonical])
    result = db.execute("""SELECT v,q,k, MAX(CASE WHEN c.i IS NOT NULL THEN status_only ELSE 0 END),
                    MAX(status_only) FROM check_old JOIN old USING(i) LEFT JOIN canonical c USING(i)
                    GROUP BY v,q,k ORDER BY v,q,k""").fetchall()
    assert result==[(*key,*cells[key][1:]) for key in sorted(cells)]
    assert all(s>=a>=b for s,b,a in cells.values())
    same,one,any_old = map(sum,zip(*cells.values()))
    return dict(total=len(cells),same=same,one=one,any_old=any_old,gain=any_old-one,
                still_needs_check=same-any_old)


def run():
    prior = inputs()
    old = originals(prior)
    new = list(targets())
    assert len(new)==len(set(new))==78
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((ROOT/'reuse.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO old VALUES(?,?,?,?,?,?)',[(i,*x) for i,x in enumerate(old)])
        db.executemany('INSERT INTO target VALUES(?,?,?,?,?,?)',[(i,*r,z) for i,(r,z) in enumerate(new)])
        sql = db.execute('SELECT * FROM check_old ORDER BY i,k').fetchall()
        oracle = db.execute('SELECT * FROM recompute ORDER BY k').fetchall()
    check = []
    for k,(row,z) in enumerate(new):
        worlds = matching(row,z)
        assert worlds
        check.append((k,len(worlds),*(answers(worlds,q) for q in RULES)))
    assert check==oracle
    by = {str(v)+'-'+q:Counter() for v,q in product(range(3),RULES)}
    total, examples = Counter(), {}
    cases = []
    for i,past in enumerate(old):
        v,q,m,n,p = past
        previous = (n is not None) + 2*(p is not None)
        for k,target in enumerate(new):
            flags = reuse(past,target)
            key = str(v)+'-'+q
            assert sql[len(cases)] == (i,k,*flags)
            names,ent,raw,wit,both,fast = flags
            now = check[k][2+RULES.index(q)]
            same = now == previous
            assert not both or fast
            assert not fast or same
            tests = dict(all=1,same=same,selected_raw_and_examples=raw and wit,
                bound_and_examples=both,status_only=fast,
                needs_fresh_example=fast and not wit,needs_new_support=fast and not ent,
                no_shortcut_but_same=same and not fast,
                names_only_error=names and not same,
                bound_only_error=ent and not same,examples_only_error=wit and not same,
                same_input=target==(BASE[v],v==0))
            assert int(fast and not both)==int(fast and not wit)+int(fast and not ent)
            total.update(tests)
            by[key].update(tests)
            cases.append([i,k,previous,now,*map(int,flags)])
            for tag in ('names_only_error','bound_only_error','examples_only_error',
                        'needs_fresh_example','needs_new_support','no_shortcut_but_same'):
                if tests[tag] and tag not in examples:
                    examples[tag]=dict(source_version=v,question=q,support=[x for j,x in enumerate(TAGS) if m&(1<<j)],
                        neg=n,pos=p,new=target,prior=previous,current=now)
    assert len(cases)==len(sql)==len(old)*len(new)
    assert len(examples)==6 and total['same_input']==73
    assert total['status_only']+total['no_shortcut_but_same']==total['same']
    assert total['bound_and_examples']+total['needs_fresh_example']+total['needs_new_support']==total['status_only']
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((ROOT/'reuse.sql').read_text(encoding='utf8'))
        db.executemany('INSERT INTO old VALUES(?,?,?,?,?,?)',[(i,*x) for i,x in enumerate(old)])
        db.executemany('INSERT INTO target VALUES(?,?,?,?,?,?)',[(i,*r,z) for i,(r,z) in enumerate(new)])
        grouped = coverage(old,prior,cases,db)
    from rebind import replay
    repaired = replay(old,new,cases)
    assert repaired['fresh_valid']==total['status_only']
    return dict(rebound=repaired,grouped=grouped,sources=len(old),targets=len(new),totals=total,groups=by,counterexamples=examples,
        controls=controls(),row_pin=sha256(json.dumps(cases,separators=(',',':')).encode()).hexdigest())


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2,ensure_ascii=False))
