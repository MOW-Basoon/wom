"""04. Compare ordered evidence, full result and sign after a correction."""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product

questions = ('paired', 'waves', 'bounds', 'zero')


@lru_cache(maxsize=1024)
def evaluate(rows, codes, allow_zero, question):
    enabled = question != 'zero' or allow_zero
    slots, before, after = [], [], []
    for eligible, x, y, form in rows:
        paired = x is not None and y is not None
        answered = x is not None or y is not None
        if (not enabled or not eligible or (question == 'paired' and not paired)
                or (question == 'waves' and not answered)):
            slots.append(None)
            continue
        left = None if x is None else (x, 0, codes[0])
        right = None if y is None else (y, form, codes[form])
        slots.append((left, right))
        before.append(None if left is None else int(x == codes[0]))
        after.append(None if right is None else int(y == codes[form]))

    def rates(column):
        if question in ('paired', 'waves'):
            column = [v for v in column if v is not None]
        if not column:
            return []
        defaults = (0, 1) if question == 'bounds' else (0,)
        return [Fraction(sum(v if v is not None else d for v in column), len(column))
                for d in defaults]

    changes = [b - a for a in rates(before) for b in rates(after)]
    if changes:
        lo, hi = min(changes), max(changes)
        answer = ('yes' if lo > 0 else 'no' if hi <= 0 else 'open', lo, hi)
    else:
        answer = ('undefined' if enabled else 'withdrawn', None, None)
    return (enabled, tuple(slots)), answer


def replace(values, j, new):
    return values[:j] + (new,) + values[j+1:]


def edits(rows, codes, switch):
    for i, row in enumerate(rows):
        for j, domain in enumerate(((0, 1), (None, 0, 1), (None, 0, 1), (1, 2))):
            for v in domain:
                if v != row[j]:
                    yield replace(rows, i, replace(row, j, v)), codes, switch, i, None
    for k in range(3):
        yield rows, replace(codes, k, 1-codes[k]), switch, None, k
    yield rows, codes, not switch, None, None
    yield rows, codes, switch, None, None  # Display label only.


def revisions(initial):
    total = proof = value = verdict = missed = wrong = 0
    for raw in product((None, 0, 1), repeat=4):
        for e, f, a, b, active in product((0, 1), repeat=5):
            rows = ((e, raw[0], raw[1], 1), (f, raw[2], raw[3], 2))
            codes = (initial, a, b)
            for new, key, switch, row, code in edits(rows, codes, active):
                for q in questions:
                    old, x = evaluate(rows, codes, active, q)
                    now, y = evaluate(new, key, switch, q)
                    # Follow the previous contributors only. A newly eligible row can be missed.
                    selected = old[0] != now[0] or any(
                        slot is not None and (j == row or any(
                            v is not None and v[1] == code for v in slot))
                        for j, slot in enumerate(old[1]))
                    total += 1
                    proof += old != now
                    value += x != y
                    verdict += x[0] != y[0]
                    missed += not selected and old != now
                    wrong += not selected and x[0] != y[0]
                    assert x == y or old != now
    result = total, proof, value, verdict, missed, wrong
    assert result == (176256, 65680, 52984, 34024, 10800, 6552)
    print('initial code / tests, evidence, result, verdict, missed evidence & verdict', initial, result)


def delivery(latest):
    # Four revisions. Only permutations of subsets of the first three
    # can arrive. Version 4 supersedes version 1 for the first person's response.
    def report(pre, code, switch, q):
        rows = ((1,pre,0,1), (1,None,0,1), (1,0,1,1), (1,1,None,2), (1,1,None,2))
        return evaluate(rows, (code,1,1), switch, q)

    streams = released = stale = wrong = 0
    for size in range(4):
        for packets in permutations((1, 2, 3), size):
            streams += 1
            for q in questions:
                required = {3} if q == 'zero' else {latest, 2}
                if not required.issubset(packets):
                    continue
                got, x = report(0 if 1 in packets else None, int(2 not in packets), 3 not in packets, q)
                gold, y = report(1, 0, False, q)
                released += 1
                stale += got != gold
                wrong += x[0] != y[0]
    assert streams == 16
    return released, stale, wrong


def run():
    # On form 1 a raw 0 means yes. Only after decoding is an absent post
    # response imputed as no. There are no respondents at wave 2.
    missing = ((1, 0, None, 1),)
    assert evaluate(missing, (0, 0, 0), True, 'zero')[1] == ('no', -1, -1)
    assert evaluate(missing, (0, 0, 0), True, 'waves')[1][0] == 'undefined'
    varying = ((1, 0, 1, 1), (1, None, 0, 2))
    assert evaluate(varying, (1, 1, 1), True, 'waves')[1] == ('yes', Fraction(1,2), Fraction(1,2))
    assert evaluate(varying, (1, 1, 1), True, 'paired')[1] == ('yes', 1, 1)
    for initial in (1, 0):
        revisions(initial)
    old, new = delivery(1), delivery(4)
    assert old == (35, 24, 8) and new == (11, 0, 0)
    print('16 streams, released / stale evidence / wrong verdict, stale vs current index', old, new)
    for n, m, expected in ((2,3,0), (3,3,8), (2,2,6), (2,4,6)):
        hidden = 2 * sum(a + m - b == n - a + b for a, b in product(range(n+1), range(m+1)))
        assert hidden == expected
        print('forms, swaps with unchanged total', n, m, hidden, 'of', 2*(n+1)*(m+1))
