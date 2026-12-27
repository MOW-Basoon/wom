"""What if the editing source sends a replacement, not a new snapshot?"""
from collections import Counter, defaultdict
from panel import ROWS, KEYS, GOALS, assess

ORDER = (0,1,None)


def sorted_pair(a,b):
    return tuple(sorted((a,b), key=ORDER.index))


def aggregate(row):
    # Counts and the blank-ID row in each wave. The order of A and B is lost.
    return (*sorted_pair(*row[:2]), row[2], *sorted_pair(*row[3:5]), row[5])


def replace_one(summary, before, after):
    pair = list(summary[:2])
    pair.remove(before)
    pair.append(after)
    return (*sorted_pair(*pair), *summary[2:])


def experiment(tables):
    # Change only the earlier A. Every replacement differs from its old value.
    # A named edit with a new value is always known. Compare the same edits
    # with either a trusted old value or one extra bit on the prior record.
    counts = Counter()
    groups = defaultdict(list)
    for row in ROWS:
        summary = aggregate(row)
        bit = int(row[0] != summary[0])
        assert summary[bit] == row[0]
        assert tables[row] == tables[summary]
        for after in ORDER:
            if after == row[0]:
                continue
            updated = (after,) + row[1:]
            actual = aggregate(updated)
            from_old = replace_one(summary, row[0], after)
            from_bit = replace_one(summary, summary[bit], after)
            assert from_old == from_bit == actual
            assert tables[updated] == tables[actual]
            groups[summary, after].append(actual)
            counts['edits'] += 1
    for (summary, after), group in groups.items():
        # Distinguish records in ambiguous groups from a classifier's mistakes.
        unique = set(group)
        counts['ambiguous_edits'] += len(group) if len(unique)>1 else 0
        for goal in GOALS:
            for k in KEYS:
                possible = {assess(tables[r],goal,[k]) for r in unique}
                if len(possible)>1:
                    counts[goal] += len(group)
                    if after is None:
                        counts['withdraw_'+goal] += len(group)
    # Swapping 0 and 1 loses the assignment but retains all prior outputs.
    x, y = (0,1,0,0,1,0), (1,0,0,0,1,0)
    assert aggregate(x)==aggregate(y) and tables[x] == tables[y]
    key = (0,1,1)
    after = [(None,) + r[1:] for r in (x,y)]
    signs = [assess(tables[r], 'sign', [key]) for r in after]
    assert signs == ['refuted','open']
    assert [counts[k] for k in ('edits','ambiguous_edits',*GOALS)] == [
        1458,486,1232,832,3888,1056,2592]
    assert counts['withdraw_sign'] == 616
    print('replacement only / indistinguishable edits, by goal over 11664', dict(counts))
    print('withdraw earlier A in 010 or 100 -> 010, distinct, yes codes 1',signs)
    return counts
