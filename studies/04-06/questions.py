"""06. Ask only for codes that can still affect the requested answers."""
from functools import cache
from itertools import product, permutations, combinations
import csv
import io
import json

codes = tuple(product((0, 1), repeat=2))
counts = tuple(product(range(6), range(3), range(4)))
unknown = (-1, -1)


def answers(data, key):
    old, a, b = data
    x = a if key[0] else 2-a
    y = b if key[1] else 3-b
    # The fourth entry is the integer numerator. Divide by the fixed 5 for a proportion.
    return x+y > old, x+y >= 3, 3*x > 2*y, x+y-old


@cache
def domain(known):
    return tuple(p for p in codes if all(k == -1 or k == v for k, v in zip(known, p)))


def replace(pair, j, value):
    return pair[:j] + (value,) + pair[j+1:]


@cache
def possible(data, known, goals):
    return frozenset(tuple(answers(data, p)[i] for i in goals) for p in domain(known))


@cache
def policy(data, known, goals, tie=0):
    if len(possible(data, known, goals)) == 1:
        return 0, None
    # Sum the cost over all compatible assignments, each counted once.
    options = []
    for j, current in enumerate(known):
        if current == -1:
            cost = len(domain(known)) + sum(policy(data, replace(known, j, v), goals, tie)[0]
                                            for v in (0, 1))
            options.append((cost, j != tie, j))
    cost, _, first = min(options)
    return cost, first


def direct(data, known, goals):
    # Independent count using individual code strings and both possible first checks.
    i, a, b = data
    matrix = {}
    for p in domain(known):
        x = ('1'*a + '0'*(2-a)).count(str(p[0]))
        y = ('1'*b + '0'*(3-b)).count(str(p[1]))
        response = (x+y > i, (x+y)/5 > 0.5, x/2 > y/3, x+y-i)
        matrix[p] = tuple(response[g] for g in goals)
    assert set(matrix.values()) == possible(data, known, goals)
    if len(set(matrix.values())) == 1:
        return 0
    costs = []
    for j, slot in enumerate(known):
        if slot == -1:
            cost = len(matrix)
            for v in (0, 1):
                group = [y for p, y in matrix.items() if p[j] == v]
                if len(set(group)) > 1:
                    cost += len(group)
            costs.append(cost)
    return min(costs)


def sequential(data, key, order, tie):
    known = unknown
    for i in order:
        while True:
            _, j = policy(data, known, (i,), tie)
            if j is None:
                break
            known = replace(known, j, key[j])
        assert possible(data, known, (i,)) == {(answers(data, key)[i],)}
    return sum(v != -1 for v in known)


def panel():
    expected = {(0,1):(336,(336,368),(336,352)), (0,2):(352,(368,376),(368,384)),
                (1,2):(336,(336,384),(336,336)), (0,1,2):(368,(368,400),(368,384))}
    tested = different = 0
    sensitive = [0, 0]
    for n in range(1, 5):
        for goals in combinations(range(4), n):
            joint = 0
            for data in counts:
                for known in product((-1, 0, 1), repeat=2):
                    a, first = policy(data, known, goals, 0)
                    b, other = policy(data, known, goals, 1)
                    assert a == b == direct(data, known, goals)
                    different += first != other
                    tested += 1
                    if known == unknown:
                        joint += a
            ranges = []
            for tie in (0, 1):
                sums = [sum(sequential(d, p, order, tie) for d in counts for p in codes)
                        for order in permutations(goals)]
                ranges.append((min(sums), max(sums)))
                assert min(sums) >= joint
                sensitive[tie] += min(sums) != max(sums)
            if goals in expected:
                assert (joint, *ranges) == expected[goals]
            else:
                assert ranges == [(joint, joint)] * 2
            print('goals, joint, sequential A / B', goals, joint, *ranges)
    assert (tested, different, sensitive) == (9720, 444, [4, 3])
    print('states, different first checks, order-sensitive sets', tested, different, sensitive)


def transfer(record, layout):
    if layout == 'json':
        return json.loads(json.dumps(record))
    buf = io.StringIO(newline='')
    csv.writer(buf).writerows((k, 'Y' if v else 'N') for k, v in record.items())
    buf.seek(0)
    return {k: int(v == 'Y') for k, v in csv.reader(buf)}


def replay(data, key, event, scope, layout):
    memory, trace = {}, []
    totals = [0, 0, 0]
    for stage, change in enumerate(('same', event)):
        if stage:
            memory = {} if scope in ('question','tool') else transfer(memory, layout)
        if change == 'data':
            data = replace(data, 1, (data[1]+1) % 3)
        key = (key[0] ^ (change in ('flip_a','both','silent')), key[1] ^ (change in ('flip_b','both')))
        ids = ['A', 'B']
        if scope == 'version':
            if change in ('reissue','flip_a','both'):
                ids[0] += '2'
            if change in ('flip_b','both'):
                ids[1] += '2'
        if scope == 'label' and change == 'rename':
            ids[0] += '2'
        if scope == 'package' and change not in ('same','silent'):
            memory = {}
        for i in range(4):
            if scope == 'question':
                memory.clear()
            asked = []
            while True:
                known = tuple(memory.get(k, -1) for k in ids)
                _, j = policy(data, known, (i,))
                if j is None:
                    break
                asked.append(j)
                totals[stage] += 1
                memory[ids[j]] = key[j]
            (value,), = possible(data, known, (i,))
            totals[2] += value != answers(data, key)[i]
            trace.append((value, tuple(asked)))
    return totals, trace


def handoff():
    # Second-stage checks, then wrong answers, by package / label / form version.
    expected = {'same':(0,0,0,0,0,0), 'rename':(480,192,0,0,0,0),
                'data':(480,96,96,0,0,0), 'reissue':(480,0,192,0,0,0),
                'flip_a':(480,0,192,0,496,0), 'flip_b':(480,0,288,0,720,0),
                'both':(480,0,480,0,928,0), 'silent':(0,0,0,496,496,496)}
    for event, target in expected.items():
        results = []
        for scope in ('question','tool','package','label','version'):
            rows = []
            for d, p in product(counts, codes):
                raw = replay(d, p, event, scope, 'csv')
                assert raw == replay(d, p, event, scope, 'json')
                rows.append(raw[0])
            results.append(tuple(map(sum, zip(*rows))))
        assert results[:2] == [(1312,1312,0), (480,480,0)]
        assert all(r[0] == 480 for r in results[2:])
        if event == 'same':
            checks = tuple(sum(results[j][:2]) for j in (0, 1, 4))
            assert checks == (2624, 960, 480)
            print('two stages / per question, per tool, same version', checks)
        metrics = tuple(r[i] for i in (1, 2) for r in results[2:])
        assert metrics == target, (event, metrics)
        print('event, checks and errors / package, label, version', event, metrics)


def run():
    panel()
    handoff()
    x, y = (answers((0,0,0), p) for p in ((0,1), (1,1)))
    assert x == (True, False, True, 2) and y == (False, False, False, 0)
    assert (x[3]/5, y[3]/5) == (0.4, 0.0)
    print('unchanged counts, undisclosed correction', x, y)
