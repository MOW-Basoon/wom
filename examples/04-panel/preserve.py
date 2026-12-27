"""Cross the carrier with what is retained. This measures logical conditional
outputs needed by a fixed planner, not instructions, seconds or storage bytes.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json

from library import drop_axes, retain
from panel import GOALS, KEYS, ROWS, assess, project, values
from questions import BITS, ask, cube, labels
from updates import edits, truth_after


def payload(value):
    if isinstance(value, frozenset):
        return sorted(int(v*6) for v in value)
    if isinstance(value, Fraction):
        return int(value*6)
    return value


def unpack(value):
    if type(value) is list:
        return frozenset(Fraction(v,6) for v in value)
    if type(value) is int:
        return Fraction(value,6)
    return value


def transfer(row, goal, facts, first, out, keep):
    # Positional, self-generated test packets only. Units are sixths.
    known = tuple(sorted(facts.items()))
    actual = out if keep == 'table' else (first,)
    matching = sum(1 << i for i, result in enumerate(out) if result == first)
    valid = {'proof': cube(facts), 'match': matching, 'table': 255}[keep]
    native = (row, goal, known, actual, valid)
    packet = json.dumps([row, goal, known, list(map(payload, actual)), valid], separators=(',',':'))
    data, claim, pairs, encoded, mask = json.loads(packet)
    shared = (tuple(data), claim, tuple(map(tuple,pairs)), tuple(map(unpack,encoded)), mask)
    assert native == shared
    return native, shared


def reduce_key(row, link):
    return project(row, link)


def recalculate(row, goal, index):
    # Enumerate missing replies for one conditional output only.
    key = KEYS[index]
    return assess({key:values(row,key)}, goal, [key])


def select(packet, event, query, compute):
    row, goal, known, prior, scope = packet
    if goal.startswith('no_') and not event.active:
        return 'withdrawn', (), 0, 0
    have = retain(dict(known), event)
    needed = BITS[cube(have)]
    same = [reduce_key(row, j) == reduce_key(event.row, j) for j in (0,1)]
    # A scalar proves one answer only within the region certified at issue time.
    use = 0
    out = [None]*8
    for i in needed:
        if scope >> i & 1 and same[KEYS[i][0]]:
            out[i] = prior[i] if len(prior)==8 else prior[0]
        else:
            out[i] = compute(event.row, goal, i)
            use += 1
    # Incompatible slots are never queried. Fill them outside the feasible
    # cube only to keep the planner's fixed tuple interface.
    for i, v in enumerate(out):
        if v is None:
            out[i] = out[needed[0]]
    out = drop_axes(goal, tuple(out), event.absent)
    decision, _, requests = ask(out, have, query, event.absent)
    return decision, requests, use, len(needed)


def compare(tables):
    c = Counter()
    # Memoization below only speeds up replicated trials. Count each logical
    # request to compute a conditional output even if it hits this harness cache.
    compute = lru_cache(maxsize=512)(recalculate)
    for row in ROWS:
        events = tuple(edits(row))
        for goal in GOALS:
            initial = labels(tables[row], goal)
            for key in KEYS:
                report, known, _ = ask(initial, {}, key.__getitem__)
                versions = [transfer(row, goal, known, report, initial, full) for full in ('proof','match','table')]
                for trial in events:
                    event = trial.notice()
                    new = truth_after(trial, key)
                    if not event.active and goal.startswith('no_'):
                        continue
                    c['active'] += 1
                    # Independent expected result from the SQL table of possibilities.
                    candidates = [p for p in KEYS if all(p[j]==new[j] or j in event.absent
                                                         for j in range(3))]
                    target = assess(tables[event.row], goal, candidates)
                    outcomes = []
                    for native, wire in versions:
                        a = select(native, event, new.__getitem__, compute)
                        b = select(wire, event, new.__getitem__, compute)
                        assert a == b and a[0] == target
                        outcomes.append(a)
                    brief, match, full = outcomes
                    assert brief[:2] == match[:2] == full[:2] and brief[3] == match[3] == full[3]
                    assert full[2] <= match[2] <= brief[2] <= full[3]
                    c['needed'] += full[3]
                    c['checks'] += len(full[1])
                    c['one_output'] += brief[2]
                    c['match_mask'] += match[2]
                    c['match_rebuild'] += match[2] > 0
                    c['eight_outputs'] += full[2]
                    c['one_rebuild'] += brief[2] > 0
                    c['eight_rebuild'] += full[2] > 0
                    c['strict_gain'] += full[2] < brief[2]
    assert tuple(c[k] for k in ('active','needed','checks','one_output','match_mask','eight_outputs',
                                'one_rebuild','match_rebuild','eight_rebuild','strict_gain')) == (
        318816,1297728,100220,384692,361488,218148,160104,155548,69200,90904)
    print('carrier x retained outputs',dict(c))
    return c
