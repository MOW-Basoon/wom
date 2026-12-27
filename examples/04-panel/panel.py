"""Two waves, two confirmed links and a pair of blank identifiers.

A raw None is a nonresponse. A missing identifier is a different issue.
In row order A, B, blank, A, B, blank, the first three replies precede
the last three. The key is (same person, earlier yes code, later yes code).
Only a binary item with independently completable missing values is covered.
"""
from fractions import Fraction
from itertools import product

KEYS = tuple(product((0, 1), repeat=3))
NAMES = ('link', 'early_yes', 'late_yes')
GOALS = ('sign', 'point', 'set', 'no_sign', 'no_point')
ROWS = tuple(product((0, 1, None), repeat=6))


def values(row, key):
    """All attainable differences, and the conditional 'missing means no' value."""
    same, early, late = key
    n = 2 + same
    observed = row[:n] + row[3:3+n]
    yes = (early,)*n + (late,)*n
    choices = [(0, 1) if x is None else (int(x == code),)
               for x, code in zip(observed, yes, strict=True)]
    def change(bits):
        return Fraction(sum(bits[n:]) - sum(bits[:n]), n)
    possible = frozenset(change(bits) for bits in product(*choices))
    assumed = change(tuple(v[0] for v in choices))
    return possible, frozenset((assumed,))


def summarize(possible, goal):
    if goal.endswith('sign'):
        return 'up' if min(possible) > 0 else 'refuted' if max(possible) <= 0 else 'open'
    if goal.endswith('point'):
        return next(iter(possible)) if len(possible) == 1 else 'unresolved'
    assert goal == 'set'
    return possible


def assess(table, goal, compatible, active=True):
    """Merge possibilities before classifying, including after a source is withdrawn."""
    scenario = goal.startswith('no_')
    if scenario and not active:
        return 'withdrawn'
    pool = frozenset().union(*(table[k][int(scenario)] for k in compatible))
    assert pool
    return summarize(pool, goal)


def tallies(row):
    """A separate calculation retaining counts, not completed response vectors."""
    result = {}
    for same, early, late in KEYS:
        n = 2 + same
        before, after = row[:n], row[3:3+n]
        d = after.count(late) - before.count(early)
        lo, hi = d - before.count(None), d + after.count(None)
        result[same, early, late] = (
            frozenset(Fraction(v, n) for v in range(lo, hi+1)),
            frozenset((Fraction(d, n),)))
    return result


def project(row, known_link):
    """Counts are sufficient for these proportions, not for individual transitions."""
    def split(wave):
        core = wave[:2]
        if known_link == 0:
            return core.count(0), core.count(1)
        if known_link == 1:
            return wave.count(0), wave.count(1)
        return core.count(0), core.count(1), wave[2]
    return split(row[:3]), split(row[3:])
