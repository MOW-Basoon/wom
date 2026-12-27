"""Separate scoring pass for field requests and evidence loss. No external data."""
from collections import Counter
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError('assertions required')
from panel import GOALS, KEYS, ROWS, values
from questions import ask, labels
from library import drop_axes
from priority import follow
from updates import edits, truth_after

FIELDS = ('link', 'early_yes', 'late_yes')


def separate(row, goal, fixed):
    # Count observed affirmative, negative and unknown replies independently.
    # Score by attainable numerators, scaled to sixths, with no call to assess().
    numbers = set()
    for s, e, l in KEYS:
        if any((s,e,l)[j] != v for j,v in fixed.items()):
            continue
        n = s+2
        yes = [0,0]
        unknown = [0,0]
        for i, code in enumerate((e,l)):
            for k in range(n):
                raw = row[i*3+k]
                if raw is None:
                    unknown[i] += int(not goal.startswith('no_'))
                else:
                    yes[i] += int(code == raw)
        numbers.update((yes[1]+u-yes[0]-v)*(6//n)
                       for u in range(unknown[1]+1) for v in range(unknown[0]+1))
    if goal == 'set':
        return frozenset(Fraction(d,6) for d in numbers)
    if 'point' in goal:
        return 'unresolved' if len(numbers)>1 else Fraction(next(iter(numbers)),6)
    return {frozenset([True]):'up',frozenset([False]):'refuted',
            frozenset([True,False]):'open'}[frozenset(d>0 for d in numbers)]


def check_loss(row, goal, table):
    outcomes = labels(table,goal)
    for fixed_values in product((-1,0,1),repeat=3):
        known = {j:v for j,v in enumerate(fixed_values) if v != -1}
        lost = tuple(j for j,v in enumerate(fixed_values) if v == -1)
        collapsed = drop_axes(goal,outcomes,lost)
        assert separate(row,goal,known) == collapsed[KEYS.index(tuple(max(0,x) for x in fixed_values))]
    return 27


def count():
    c = Counter()
    examples = {}
    for row in ROWS:
        table = {p:values(row,p) for p in KEYS}
        changes = tuple(edits(row))
        for goal in GOALS:
            c['partial_states'] += check_loss(row,goal,table)
            old_out = labels(table,goal)
            starts = [ask(old_out, {}, key.__getitem__) for key in KEYS]
            for trial in changes:
                event = trial.notice()
                if not event.active and goal.startswith('no_'):
                    continue
                now = {p:values(event.row,p) for p in KEYS} if row!=event.row else table
                out = labels(now,goal,event.absent)
                for key, (_, previous, _) in zip(KEYS,starts,strict=True):
                    current = truth_after(trial,key)
                    valid = {j:v for j,v in previous.items() if j not in event.replaced+event.absent}
                    fresh, _, path = ask(out,{},current.__getitem__,event.absent)
                    actual, _, saved = ask(out,valid,current.__getitem__,event.absent)
                    alternate, priority = follow(out, valid, current.__getitem__, event.absent)
                    assert actual == fresh == alternate
                    # An independent upper bound on the number of fields needed:
                    # follow the fresh tree, skipping its already known nodes.
                    replay = tuple(j for j in path if j not in valid)
                    summary = 'more' if len(saved)>len(path) else 'less' if len(saved)<len(path) else 'same'
                    c[summary] += 1
                    c['active'] += 1
                    c['fresh'] += len(path)
                    c['replay'] += len(replay)
                    c['planned'] += len(saved)
                    c['longer_than_replay'] += len(saved)>len(replay)
                    c['preserve_order_total'] += len(priority)
                    c['preserve_order_more'] += len(priority)>len(path)
                    c['preserve_order_more_than_replay'] += len(priority)>len(replay)
                    c['shorter_than_original'] += len(priority)<len(saved)
                    c['longer_than_original'] += len(priority)>len(saved)
                    for j in priority:
                        why = 'again' if j in previous else 'new'
                        c['priority_'+why+'_'+FIELDS[j]] += 1
                    for j in saved:
                        why = 'recheck' if j in previous else 'first'
                        c[why+'_'+FIELDS[j]] += 1
                    if len(saved)>len(path) or len(saved)>len(replay):
                        examples.setdefault(summary,(goal, row, trial.kind, key, previous, path, replay, saved))
    assert c['partial_states'] == 729*5*27
    assert (c['active'],c['fresh'],c['planned']) == (318816,458520,100220)
    assert tuple(c[k] for k in ('same','less','more','longer_than_replay','preserve_order_total',
        'preserve_order_more','preserve_order_more_than_replay')) == (104494,214208,114,206,100276,0,0)
    assert [c['recheck_'+k] for k in FIELDS] == [15428,13964,27552]
    print('separate score by metadata availability and by field',dict(c))
    print('individual counterexamples',examples)


if __name__=='__main__':
    count()
