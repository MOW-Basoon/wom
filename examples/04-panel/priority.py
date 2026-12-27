"""Prefer the original order on equal-cost choices. No access to future replies."""
from questions import ALL, BITS, ONES, cube, plan


def choose(out, known):
    mask = cube(known)
    optimum, default = plan(out, mask)
    if default is None:
        return default
    # Follow the original tree only through fields whose answers are valid now.
    start = ALL
    while True:
        _, j = plan(out, start)
        assert j is not None
        if j not in known:
            break
        start &= ONES[j] if known[j] else ~ONES[j]
    left, right = mask & ~ONES[j], mask & ONES[j]
    assert left and right
    cost = len(BITS[mask]) + plan(out, left)[0] + plan(out, right)[0]
    assert cost >= optimum
    return j if cost == optimum else default


def follow(out, available, lookup, absent):
    known = dict(available)
    path = []
    while True:
        j = choose(out,known)
        if j is None:
            return out[BITS[cube(known)][0]], tuple(path)
        assert j not in known and j not in absent
        known[j] = lookup(j)
        path.append(j)

def compare(out, have, absent, key):
    from questions import ask
    a, _, fresh = ask(out, {}, key.__getitem__, absent)
    b, _, original = ask(out, have, key.__getitem__, absent)
    c, ordered = follow(out, have, key.__getitem__, absent)
    assert a == b == c
    replay = tuple(j for j in fresh if j not in have)
    return (len(fresh), len(replay), len(original), len(ordered),
            int(len(original) > len(fresh)), int(len(original) > len(replay)),
            int(len(ordered) > len(fresh)), int(len(ordered) > len(replay)))


def sensitivity(tables):
    from collections import Counter, defaultdict
    from panel import KEYS, GOALS, ROWS
    from questions import ask, labels
    from updates import edits, truth_after
    from library import retain

    counts = defaultdict(Counter)
    for row in ROWS:
        events = [x for x in edits(row) if x.replaced]
        for goal in GOALS:
            out = labels(tables[row],goal)
            for key in KEYS:
                _, old, _ = ask(out, {}, key.__getitem__)
                for event in events:
                    have = retain(old, event.notice())
                    k = truth_after(event,key)
                    c = compare(out, have, (), k)
                    counts[event.kind].update(dict(enumerate(c)))
                    if event.replaced != (2,):
                        # Control: add an unchanged reissue for the other fields,
                        # balancing the test grid for each changeable field.
                        kind = event.kind.replace('revise_', 'reissue_')
                        d = compare(out, have, (), key)
                        counts[kind].update(dict(enumerate(d)))
    grand = Counter()
    for name, totals in sorted(counts.items()):
        print('priority change', name, *(totals[i] for i in range(8)))
        grand.update(totals)
    assert [grand[i] for i in range(8)] == [274896,104752,99616,99616,0,104,0,0]
    assert counts['revise_early_yes'][3] - counts['revise_early_yes'][2] == 56
    assert counts['reissue_early_yes'][3] - counts['reissue_early_yes'][2] == -56
    # A one-cell counterexample in the original grid.
    row, new, key = (0,0,0,0,0,1), (1,0,0,0,0,1), (0,0,1)
    _, earlier, _ = ask(labels(tables[row],'sign'), {}, key.__getitem__)
    result = labels(tables[new], 'sign')
    assert earlier == {1:0}
    assert ask(result, {}, key.__getitem__)[2] == (2,)
    assert ask(result, earlier, key.__getitem__)[2] == (0,2)
    assert follow(result, earlier, key.__getitem__, ())[1] == (2,)
    print('balanced version notices', *(grand[i] for i in range(8)))
    return counts
