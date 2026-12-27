"""Ask only about the link and coding rules. Raw nonresponses remain unobserved."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations

from panel import GOALS, KEYS, NAMES, ROWS, assess

# Keys are in lexicographic order. A bit mask is a subset of the eight keys.
ALL = 255
ONES = tuple(sum(1 << i for i, key in enumerate(KEYS) if key[j]) for j in range(3))
BITS = tuple(tuple(i for i in range(8) if mask >> i & 1) for mask in range(256))


def cube(known):
    mask = ALL
    for j, value in known.items():
        mask &= ONES[j] if value else ALL ^ ONES[j]
    assert mask
    return mask


def labels(table, goal, absent=(), active=True):
    """What could a fully informed recipient of the available evidence report?

    If a field has been withdrawn, combine possibilities before computing
    the goal. A withdrawn scenario has no numerical answer.
    """
    if not absent:
        return tuple(assess(table, goal, (k,), active) for k in KEYS)
    groups = {}
    result = []
    for key in KEYS:
        subset = cube({j: v for j, v in enumerate(key) if j not in absent})
        if subset not in groups:
            groups[subset] = assess(table, goal, [KEYS[i] for i in BITS[subset]], active)
        result.append(groups[subset])
    return tuple(result)


@lru_cache(maxsize=4096)
def plan(out, mask):
    """Minimize total individual queries over compatible keys, breaking ties by field."""
    indexes = BITS[mask]
    if all(out[i] == out[indexes[0]] for i in indexes):
        return 0, None
    candidates = []
    for j, ones in enumerate(ONES):
        left, right = mask & ~ones, mask & ones
        if left and right:
            expense = len(indexes) + plan(out, left)[0] + plan(out, right)[0]
            candidates.append((expense, j))
    return min(candidates)


def ask(out, available, lookup, absent=()):
    """Only lookup can return a previously unknown fact. The planner sees no key."""
    known = {j: v for j, v in available.items() if j not in absent}
    path = []
    while True:
        mask = cube(known)
        _, j = plan(out, mask)
        if j is None:
            return out[BITS[mask][0]], known, tuple(path)
        assert j not in known and j not in absent
        path.append(j)
        known[j] = lookup(j)


def fixed(out, query):
    """Independent test of whether every group of identical observations agrees."""
    groups = {}
    for key, v in zip(KEYS, out, strict=True):
        signature = tuple(key[j] for j in query)
        if v != groups.setdefault(signature, v):
            return False
    return True


def minimum_batch(out):
    return next(items for n in range(4) for items in combinations(range(3), n) if fixed(out, items))


def enumerate_trees(out):
    # All possible first queries. A different order is allowed in each branch.
    # At most two fields remain in each branch, so permutations suffice there.
    def cost(keys, order):
        if len({out[KEYS.index(k)] for k in keys}) == 1:
            return 0
        return len(keys) + sum(cost([k for k in keys if k[order[0]] == x], order[1:])
                               for x in (0,1))
    if len(set(out)) == 1:
        return 0
    return 8 + min(sum(min(cost([k for k in KEYS if k[j] == x], order)
                           for order in permutations([v for v in range(3) if v != j]))
                       for x in (0,1)) for j in range(3))


def run(tables):
    reports = {}
    for goal in GOALS:
        c = Counter()
        strata = [Counter(), Counter()]
        for row in ROWS:
            out = labels(tables[row], goal)
            optimal, _ = plan(out, ALL)
            assert optimal == enumerate_trees(out)
            batch = minimum_batch(out)
            assert optimal <= 8*len(batch)
            c['all'] += 24
            c['batch'] += 8*len(batch)
            c['adaptive'] += optimal
            cost = 0
            for i, key in enumerate(KEYS):
                answer, _, path = ask(out, {}, key.__getitem__)
                assert answer == out[i]
                assert set(path) <= set(batch)
                cost += len(path)
                c['no_checks'] += not path
                c['not_identified'] += answer in ('open','unresolved')
                group = strata[int(None in row)]
                group['n'] += 1
                group['checks'] += len(path)
                group['unresolved'] += answer in ('open', 'unresolved')
                for j in path:
                    c[NAMES[j]] += 1
            assert cost == optimal
        expected = {'sign':(13536,8880,784,8096,3096),
                    'point':(2784,2192,1232,960,5000),
                    'set':(16168,13992,1232,12760,0),
                    'no_sign':(11072,7424,784,6640,0),
                    'no_point':(16096,13328,1232,12096,0)}
        assert [g['n'] for g in strata] == [512,5320]
        assert (c['batch'], c['adaptive'], strata[0]['checks'], strata[1]['checks'],
                c['not_identified']) == expected[goal]
        print('complete, incomplete', goal, *(dict(g) for g in strata))
        print('metadata per 5832,', goal, dict(c))
        reports[goal] = c
    return reports
