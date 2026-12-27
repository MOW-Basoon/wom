"""An ordinary library can share information across the five outputs.

This supplement counts reports, not separate goal evaluations. All notices
contain the current observation rows. No partial patch is treated as a snapshot.
"""
from collections import Counter, defaultdict
from itertools import combinations
from functools import lru_cache

if not __debug__:
    raise RuntimeError('enable assertions')
from compare import reference
from panel import KEYS, ROWS, GOALS, summarize
from questions import labels, ask, BITS, cube
from library import retain
from updates import edits, truth_after


def profile(t, absent=(), active=True):
    tables = tuple(labels(t, g, absent, active) for g in GOALS)
    all_five = tuple(zip(*tables))
    short, sets = [], []
    for i, key in enumerate(KEYS):
        sign, point, possible, no_sign, no_point = all_five[i]
        assert (sign,point) == (summarize(possible,'sign'),summarize(possible,'point'))
        # Reference calculation with the missing metadata axes eliminated.
        if active:
            fixed = {j:v for j,v in enumerate(key) if j not in absent}
            no_pool = frozenset().union(*(t[KEYS[j]][1] for j in BITS[cube(fixed)]))
            assert (no_sign,no_point) == (summarize(no_pool,'sign'), summarize(no_pool,'point'))
        else:
            no_pool = 'withdrawn'
            assert no_sign == no_point == no_pool
        short.append((possible,no_point))
        sets.append((possible,no_pool))
    return tables, all_five, tuple(short), tuple(sets)


def sequential(tables, initial, key, absent):
    known = initial.copy()
    result, path = [], []
    for out in tables:
        value, known, asked = ask(out, known, key.__getitem__, absent)
        result.append(value)
        path.extend(asked)
    assert len(path)==len(set(path))
    return tuple(result), known, tuple(path)


def one_value(out, group):
    return len({out[i] for i in group})==1


def experiment():
    oracle = reference()
    @lru_cache(maxsize=256)
    def profiles(row, missing=(), active=True):
        return profile(oracle[row], missing, active)

    c, by_edit = Counter(), defaultdict(Counter)
    example = {}
    for row in ROWS:
        baseline, joint, short, _ = profiles(row)
        start = []
        assert all(one_value(joint,[i,j]) == one_value(short,[i,j])
                   for i in range(8) for j in range(i))
        for i, key in enumerate(KEYS):
            answer, issued, first = ask(joint,{},key.__getitem__)
            _, issued_series, sequence = sequential(baseline,{},key,())
            assert answer == joint[i]
            c['start_bundle'] += len(first)
            c['start_sequential'] += len(sequence)
            c['start_separate'] += sum(len(ask(t, {}, key.__getitem__)[2]) for t in baseline)
            start.append((issued, issued_series))
        for trial in edits(row):
            e = trial.notice()
            tables, combined, short, sets = profiles(e.row,e.absent,e.active)
            for key,(issued, issued_series) in zip(KEYS,start):
                new = truth_after(trial,key)
                prior = retain(issued,e)
                gold = combined[KEYS.index(new)]
                got, known, asked = ask(combined,prior,new.__getitem__,e.absent)
                reset, _, fresh = ask(combined,{},new.__getitem__,e.absent)
                series, _, path = sequential(tables,retain(issued_series,e),new,e.absent)
                same, _, same_path = sequential(tables,prior,new,e.absent)
                assert got == reset == series == same == gold
                # If only the summarized goals are resolved, does this justify all five?
                _, small, queries = ask(short,prior,new.__getitem__,e.absent)
                _, big, big_path = ask(sets,prior,new.__getitem__,e.absent)
                assert one_value(combined,BITS[cube(big)])
                inadequate = not one_value(combined,BITS[cube(small)])
                # Stronger test: even seeing the short output alone for all possibilities
                # and all prior evidence may not identify the five-answer vector.
                compatible = BITS[cube(prior)]
                indist = [i for i in compatible if short[i] == short[KEYS.index(new)]]
                ambiguous = not one_value(combined,indist)
                if ambiguous:
                    example.setdefault('ambiguous', (e.row,trial.kind,prior,
                        [(KEYS[k],combined[k]) for k in indist]))
                if inadequate:
                    example.setdefault('unsafe', (e.row,trial.kind,prior,queries,asked))
                assert not inadequate or ambiguous
                old,_,_ = ask(combined,{j:v for j,v in issued.items() if j not in e.absent},
                              new.__getitem__,e.absent)
                m = Counter(reports=1, fresh=len(fresh), shared=len(path),
                            shared_same_start=len(same_path), joint=len(asked),
                            version_ignored=int(old!=gold),
                            wrong_goals=sum(a!=b for a,b in zip(old,gold)),
                            again=len(set(asked).intersection(issued)),
                            first=len(set(asked).difference(issued)),
                            longer=int(len(asked)>len(same_path)),
                            shorter=int(len(asked)<len(same_path)),
                            short_questions=len(queries), unsafe=int(inadequate),
                            ambiguous=int(ambiguous), both_sets=len(big_path))
                c.update(m)
                by_edit[trial.kind].update(m)
    assert [c[k] for k in ('reports','start_bundle','start_sequential','start_separate','fresh',
            'shared','shared_same_start','joint','again','first','version_ignored','wrong_goals',
            'longer','shorter','unsafe','ambiguous')] == [
            66096,13992,13992,45816,150808,26140,26140,26140,18064,8076,13928,40280,0,0,0,0]
    print('whole report',dict(c))
    fields=('reports','fresh','shared','shared_same_start','joint','again','first',
            'version_ignored','wrong_goals','unsafe','ambiguous','both_sets')
    print('fields',*fields)
    for event in sorted(by_edit):
        print(event,*(by_edit[event][k] for k in fields))
    print('counterexamples',example)
    return oracle


def minimum(oracle):
    # The saved fields come from the five report outputs. The raw observations
    # and the source availability mask are retained. This is not a bit bound.
    constraints, witnesses = set(), {}
    for n in range(4):
        for absent in combinations(range(3),n):
            for row in ROWS:
                full = profile(oracle[row],absent)[1]
                for i,j in combinations(range(8),2):
                    diff = sum((a!=b)<<k for k,(a,b) in enumerate(zip(full[i],full[j])))
                    if diff:
                        constraints.add(diff)
                        witnesses.setdefault(diff,(absent,row,KEYS[i],KEYS[j]))
        # A retained subset must intersect every pairwise difference mask.
        enough = [k for k in range(32) if all(k&m for m in constraints)]
        minimal = [k for k in enough if not any(p != k and k&p == p for p in enough)]
        assert minimal == [[4],[20],[28],[28]][n]
        print('up to',n,'lost / minimal retention',*(g for j,g in enumerate(GOALS) if minimal[0]>>j&1))
    for k in (4,16,8):
        print('only this output differs',GOALS[k.bit_length()-1],witnesses[k])
    # A matched counterexample under single and double withdrawal.
    raw = (0,0,0,None,None,0)
    for absent in ((),(0,),(0,1)):
        out = profile(oracle[raw],absent)[1]
        for idx in (0,1):
            s,v,p,ns,nv = out[idx]
            print('000 -> ??0, missing',absent,'late yes',idx, s,v,tuple(sorted(p)),ns,nv)


def dual(oracle):
    for absent in ((0,), (0,1), (0,2), (1,2)):
        costs, misses = Counter(), Counter()
        for row in ROWS:
            initial = profile(oracle[row])[1]
            _, full, pair, both_sets = profile(oracle[row],absent)
            for k in KEYS:
                _, prior, _ = ask(initial,{},k.__getitem__)
                retained = {j:v for j,v in prior.items() if j not in absent}
                views = (full, pair, tuple(x[2] for x in full), both_sets)
                for mode, out in zip(('full','pair','set','both_sets'), views):
                    _, have, path = ask(out,retained,k.__getitem__,absent)
                    costs[mode] += len(path)
                    misses[mode] += not one_value(full,BITS[cube(have)])
        assert misses['full'] == misses['both_sets'] == 0
        assert (misses['pair'],misses['set'],costs['full'],costs['both_sets']) == {
            (0,):(0,48,2160,2160), (0,1):(112,120,1080,1080),
            (0,2):(16,24,984,1080), (1,2):(0,0,16,16)}[absent]
        print('lost',absent,'checks',dict(costs),'unsupported',dict(misses))


if __name__=='__main__':
    tables = experiment()
    minimum(tables)
    dual(tables)
    print('report OK')
