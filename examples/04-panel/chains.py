"""Can a branch saved after an edit be reused after the link changes?"""
from collections import Counter, defaultdict
from dataclasses import replace
from fractions import Fraction

from panel import GOALS, KEYS, ROWS, assess
from questions import ask, labels
from updates import Change, truth_after
from library import open_record, model, retain


def trace(row):
    return ''.join('?' if x is None else str(x) for x in row)


def two_steps(tables):
    counts = defaultdict(Counter)
    examples = {}
    # Corrections or newly recovered answers in the later unidentified record.
    # In the second step either the link decision changes or its source vanishes.
    for row in ROWS:
        changed = row[:5] + (int(row[5] != 1),)
        first = Change('late_cell', changed)
        for goal in GOALS:
            start = [open_record(row, goal, key) for key in KEYS]
            for second in (Change('revise_link', changed, (0,)),
                           Change('lose_link', changed, absent=(0,))):
                official = labels(tables[changed], goal, second.absent)
                for key, (receipt, previous, _) in zip(KEYS, start, strict=True):
                    now, _, action, refreshed = receipt.update(first.notice(), key.__getitem__, model)
                    assert now == assess(tables[changed], goal, [key])
                    new = truth_after(second, key)
                    answer, path, final_action, _ = refreshed.update(second.notice(), new.__getitem__, model)
                    fresh, _, asked = ask(official, retain(dict(refreshed.known), second.notice()),
                                          new.__getitem__, second.absent)
                    assert answer == fresh == official[KEYS.index(new)] and asked == path
                    c = counts[second.kind]
                    c['trials'] += 1
                    if action != 'reuse_branch':
                        continue
                    assert now == previous and final_action == 'rebuild'
                    c['restricted'] += 1
                    # Wrong shortcut: record the old eight outputs as valid on
                    # the new row even though only one link branch was checked.
                    overstated = replace(refreshed, row=changed)
                    stale, _, _, _ = overstated.update(second.notice(), new.__getitem__, model)
                    c['wrong'] += stale != answer
                    c[goal] += stale != answer
                    if stale != answer and goal=='sign':
                        examples.setdefault(second.kind,
                            (trace(row), trace(changed), key, previous, stale, answer))
    assert [(c['trials'],c['restricted'],c['wrong'],c['sign']) for c in counts.values()] == [
        (29160,8560,6838,852), (29160,8560,4598,504)]
    for event, c in counts.items():
        print('two-step', event, dict(c), 'example', examples[event])
    return counts


def examples(tables):
    def pair(text):
        row = tuple(None if v == '?' else int(v) for v in text)
        return tuple(tables[row][j,1,1][0] for j in (0,1))
    a, b = pair('000010'), pair('001010')
    assert a == ({Fraction(1,2)}, {Fraction(1,3)})
    assert b == ({Fraction(1,2)}, {Fraction(0)})
    assert pair('00001?') == ({Fraction(1,2)}, {Fraction(1,3), Fraction(2,3)})
    assert pair('0010?0') == ({0, Fraction(1,2)}, {Fraction(-1,3), 0})
    # No edits cannot flip the answer. These rows differ in one observed cell.
    assert sum(x!=y for x,y in zip('000010','001010')) == 1
    print('one correction: 000 -> 010, then 001 -> 010', a, b)
    # One link, one wave under revision. The actual earlier raw 0 means yes.
    row = (0,0,0,0,0,None)
    assert assess(tables[row], 'no_point', [(1,0,0)]) == Fraction(-1,3)
    assert assess(tables[row], 'no_point', [(1,0,0)], False) == 'withdrawn'
    assert assess(tables[row], 'set', [(1,0,0)]) == {Fraction(-1,3), Fraction(0)}
    print('raw 0 means yes / missing treated as no: -1/3, withdrawn, set {-1/3, 0}')


def scope():
    # A change that preserves both marginal totals may alter transitions.
    # Compare all complete two-person panels under a transposition of wave 1.
    from itertools import product
    c = Counter()
    witness = None
    for x, y, a, b in product((0,1), repeat=4):
        if x == y:
            continue
        c['inputs'] += 1
        up = int(x < a) + int(y < b)
        swapped = int(y < a) + int(x < b)
        if up != swapped:
            c['individual_changes'] += 1
            witness = witness or ((x,y),(y,x),(a,b),up,swapped)
    assert (c['inputs'],c['individual_changes']) == (8,4)
    print('unpaired counts cannot answer new individual-transition goal', dict(c), witness)
