"""05. Enumerate whole networks, then ask which summaries lose an answer."""
from collections import defaultdict
from itertools import combinations, product


def scores(world):
    ballots = ''.join(world)
    counts = tuple(ballots.count(p) for p in 'ABCDE'[:len(world)])
    two = counts[1] == 2
    top = counts[1] > max(counts[:1] + counts[2:])
    bc = 'C' in world[1] and 'B' in world[2]
    ad = 'D' in world[0] and 'A' in world[3]
    return counts, (two, top, bc, two and top, top and bc, ad)


def enumerate_cases(n, limit):
    people = 'ABCDE'[:n]
    choices = [tuple(''.join(v) or '-' for k in range(limit+1)
                     for v in combinations(people.replace(p, ''), k)) for p in people]
    states, groups = {}, [{}, {}]
    valid = links = bad_two = bad_bc = 0
    for obs in product(*(menu + ('?',) for menu in choices)):
        family = defaultdict(list)
        menus = [menu if x == '?' else (x,) for x, menu in zip(obs, choices)]
        for world in product(*menus):
            pair = scores(world)
            family['free'].append(pair)
            family[len(''.join(world).replace('-', ''))].append(pair)
            if all(x != '?' or y == '-' for x, y in zip(obs, world)):
                family['zero'].append(pair)
        for mode, items in family.items():
            valid += 1
            links += len(items)
            values, outcomes = zip(*items)
            flags = tuple(frozenset(col) for col in zip(*outcomes))
            bounds = tuple((min(col), max(col)) for col in zip(*values))
            possible = [True in f for f in flags]
            bad_two += possible[0] and possible[1] and not possible[3]
            bad_bc += possible[1] and possible[2] and not possible[4]
            if n == 4 and limit == 1 and obs == ('?',)*4 and mode == 2:
                witness = len(items), *(sum(row[j] for row in outcomes) for j in (1, 2, 4))
                assert witness == (54, 3, 1, 0)
                print('total 2 / networks, top, mutual, both', witness)
            if n == 4 and limit == 2 and obs == ('?',)*4 and mode == 6:
                assert len(items) == 594 and possible[0] and possible[1] and not possible[3]
            if n == 4 and all(len(x) == 1 for x in obs) and mode in ('free','zero',0,1,2,3,4):
                states[obs, mode] = flags
            if limit == 1:
                missing = tuple(x == '?' for x in obs)
                for by, suffix in zip(groups, (None, bounds)):
                    signature = mode, missing, flags[:3], suffix
                    bucket = by.setdefault(signature, [0, set(), set(), set()])
                    bucket[0] += 1
                    for target, answer in zip(bucket[1:], flags[3:]):
                        target.add(answer)
            if n == 5 and mode == 'free' and ''.join(obs) in ('?A??A', '?-??-'):
                assert flags[:3] == ({True,False}, {True,False}, {False})
                assert possible[3] == (obs[1] == '-')
                print('same three verdicts', ''.join(obs), 'two and top possible', possible[3])
    total = (len(choices[0])+1)**n * (n*limit+3)
    print('n, cap, cases, feasible, links, false possibilities', n, limit, total, valid, links, bad_two, bad_bc)
    if n == 4:
        assert (total, valid, links, bad_two, bad_bc) == {
            1:(4375,2375,8817,0,32), 2:(45056,16384,80928,643,161)}[limit]
    else:
        assert (total, valid, links, bad_two, bad_bc) == (62208, 29808, 207776, 168, 274)
    if limit == 1:
        ambiguous = [[sum(b[0] for b in by.values() if len(b[j]) > 1)
                      for j in (1,2,3)] for by in groups]
        assert ambiguous == {4:[[0,62,1576],[0,0,337]],
                             5:[[2100,633,24281],[0,0,6622]]}[n]
        print('indistinguishable inputs, without / with count ranges', ambiguous)
    return states


def signature(obs, mode):
    def named(i, person):
        return '?' if obs[i] == '?' else obs[i] == person
    missing = tuple(i for i, x in enumerate(obs) if x == '?')
    counts = tuple(obs.count(p) for p in 'ABCD')
    return (tuple(named(i, 'B') for i in (0,2,3)), (counts, missing),
            (named(1, 'C'), named(2, 'B')), (named(0, 'D'), named(3, 'A')),
            (missing, sum(counts)), mode)


def transitions(states):
    signatures = {key: signature(*key) for key in states}
    domains = [('?', '-', *'ABCD'.replace(p, '')) for p in 'ABCD']
    domains.append(('free','zero',0,1,2,3,4))
    pairs = 0
    selected = [0]*6
    for (obs, mode), before in states.items():
        x = signatures[obs, mode]
        source = obs + (mode,)
        for i, domain in enumerate(domains):
            for v in domain:
                new = source[:i] + (v,) + source[i+1:]
                key = (new[:4], new[4])
                if new == source or key not in states:
                    continue
                pairs += 1
                y = signatures[key]
                inbound, rank, bc, ad, pool, rule = [a != b for a, b in zip(x, y)]
                coupled = pool and (isinstance(mode, int) or isinstance(new[4], int))
                for j, local in enumerate((inbound, rank, bc, inbound or rank, rank or bc, ad)):
                    check = local or rule or coupled
                    selected[j] += check
                    assert check or before[j] == states[key][j]
    assert pairs == 40050 and selected == [28150,40050,23850,40050,40050,23850]
    print('feasible edits and selected checks', pairs, selected)


def run():
    one = enumerate_cases(4, 1)
    two = enumerate_cases(4, 2)
    assert one.keys() <= two.keys()
    changed = sum(v != two[k] for k, v in one.items())
    change = len(one), changed, len(two)-len(one), 4375-len(two)
    assert change == (2375, 0, 200, 1800)
    print('same inputs / feasible before, changed, newly feasible, conflict', change)
    transitions(one)
    enumerate_cases(5, 1)
    x, y = scores('-DA-'), scores('D--A')
    assert x[0] == y[0] and x[1][:5] == y[1][:5] and x[1][5] != y[1][5]
    print('same counts, different A-D reciprocity', x, y)
