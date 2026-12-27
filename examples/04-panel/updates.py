"""One-edit trials. The evaluator knows the current key. Planners can only ask."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache

from panel import GOALS, KEYS, NAMES, ROWS, project, tallies
from questions import BITS, ask, cube, labels
from library import Stored, model, retain
from priority import follow


@dataclass(frozen=True)
class Notice:
    row: tuple
    replaced: tuple
    absent: tuple
    active: bool


@dataclass(frozen=True)
class Change:
    kind: str
    row: tuple
    replaced: tuple = ()
    absent: tuple = ()
    active: bool = True

    def notice(self):
        # The recipient cannot tell a corrected value from an unchanged reissue.
        return Notice(self.row, self.replaced, self.absent, self.active)


def edits(row):
    # Up to three single-cell edits per row. Fill a blank or correct a known bit,
    # and separately withdraw an existing late response from B.
    for j, who, fill in ((0, 'A', 0), (5, 'U', 1)):
        new = fill if row[j] is None else 1-row[j]
        kind = 'fill_' if row[j] is None else 'correct_'
        yield Change(kind + who, row[:j] + (new,) + row[j+1:])
    if row[4] is not None:
        yield Change('retract_B', row[:4] + (None,) + row[5:])
    if row[0] != row[1]:
        yield Change('transpose_AB', (row[1], row[0]) + row[2:])
    for j, name in enumerate(NAMES):
        yield Change('revise_'+name, row, (j,))
    yield Change('reissue_late', row, (2,))
    yield Change('lose_link', row, absent=(0,))
    yield Change('lose_late', row, absent=(2,))
    yield Change('withdraw_no', row, active=False)
    yield Change('rename', row)


def truth_after(event, key):
    # Hidden from the recipient. A new version need not have a different value.
    if event.kind.startswith('revise_'):
        j, = event.replaced
        return key[:j] + (1-key[j],) + key[j+1:]
    return key



def unchanged(row, event, goal, old, report, saved):
    """Three increasingly specific tests for not rebuilding the result.

    The certificate contains eight past outputs from the model, not the actual
    unknown key. A signed-off premise can disappear. Do not consult the new
    outcome or a freshly computed set of new labels when deciding to reuse.
    """
    if goal.startswith('no_') and not event.active:
        return False, False, False
    have = retain(old, event)
    unaffected = len(have) == len(old)
    raw_ok = row == event.row and unaffected
    same_basis = project(row, have.get(0)) == project(event.row, have.get(0))
    by_counts = unaffected and same_basis
    proof = same_basis and all(saved[i] == report for i in BITS[cube(have)])
    assert not raw_ok or by_counts
    assert not by_counts or proof
    return raw_ok, by_counts, proof


def execute(row, event, goal, saved, old, prior, request, rebuild):
    """Return the new result, field requests and whether the model was rebuilt."""
    if goal.startswith('no_') and not event.active:
        return 'withdrawn', (), False
    if unchanged(row, event, goal, old, prior, saved)[2]:
        return prior, (), False
    out = rebuild(event.row, goal, event.absent)
    report, _, asked = ask(out, retain(old, event), request, event.absent)
    return report, asked, True


def rebuild_table(row, goal, absent):
    return labels(tallies(row), goal, absent)


def run(reference):
    # Tables from SQL are used only by the scorer. Reusing a deterministic
    # evaluation within this test harness is not counted as a policy saving.
    rebuild = lru_cache(maxsize=256)(rebuild_table)
    total = Counter()
    by_event, by_goal = defaultdict(Counter), defaultdict(Counter)
    for row in ROWS:
        current = tallies(row)
        changes = tuple(edits(row))
        for goal in GOALS:
            initial = labels(current, goal)
            starts = [ask(initial, {}, k.__getitem__) for k in KEYS]
            for trial in changes:
                event = trial.notice()
                retired = goal.startswith('no_') and not event.active
                out = labels(reference[event.row], goal, event.absent, event.active)
                metrics = Counter()
                for key, (prior, old, first) in zip(KEYS, starts, strict=True):
                    new = truth_after(trial, key)
                    target = out[KEYS.index(new)]
                    # Fresh and per-field plans both use all valid possibilities.
                    fresh, _, asked = ask(out, {}, new.__getitem__, event.absent)
                    have = retain(old, event)
                    cached, _, again = ask(out, have, new.__getitem__, event.absent)
                    got, path, recalculated = execute(
                        row, event, goal, initial, old, prior, new.__getitem__, rebuild)
                    assert got == target == fresh == cached
                    assert again == path and not set(path).intersection(have)
                    alt, ordered = follow(out, have, new.__getitem__, event.absent)
                    assert alt == target
                    replay = [j for j in asked if j not in have]
                    metrics['replay'] += len(replay)
                    metrics['prefer_fresh'] += len(ordered)
                    metrics['longer'] += len(path) > len(asked)
                    metrics['longer_than_replay'] += len(path) > len(replay)
                    metrics['alt_longer'] += len(ordered) > len(asked)
                    metrics['alt_longer_than_replay'] += len(ordered) > len(replay)
                    for j in path:
                        metrics[('renew_' if j in first else 'first_') + NAMES[j]] += 1
                    raw_ok, counts_ok, proof_ok = unchanged(row, event, goal, old, prior, initial)
                    assert recalculated == (not proof_ok and not retired)
                    # Negative control. Keep obsolete disclosures after an explicit
                    # correction. Once a source disappears, using it is prohibited.
                    stale, _, old_queries = ask(out, old, new.__getitem__, event.absent)
                    valid = retain(old, event) | {j: new[j] for j in old_queries}
                    unsupported = any(out[i] != stale for i in BITS[cube(valid)])
                    assert not (target != stale and not unsupported)
                    store = Stored(row, goal, initial, tuple(old.items()))
                    library_result, queries, action, _ = store.update(event, new.__getitem__, model)
                    assert (library_result, queries) == (target, path)
                    if action != 'retired':
                        metrics[action] += 1
                    metrics['unsupported'] += unsupported
                    metrics['unsupported_equal'] += unsupported and stale == target
                    metrics['model_equal'] += action == 'rebuild' and target == prior
                    metrics['trials'] += 1
                    metrics['retired'] += retired
                    metrics['all_fields'] += 0 if retired else 3-len(event.absent)
                    metrics['fresh'] += len(asked)
                    metrics['fresh_valid_repeat'] += len(set(asked).intersection(have))
                    metrics['with_history'] += len(path)
                    metrics['renewed'] += len(set(path).intersection(first))
                    metrics['newly_needed'] += len(set(path).difference(first))
                    metrics['raw_skip'] += raw_ok
                    metrics['count_skip'] += counts_ok
                    metrics['proof_skip'] += proof_ok
                    metrics['rebuilt'] += recalculated
                    metrics['rebuilt_equal'] += recalculated and target == prior
                    metrics['changed'] += target != prior
                    metrics['stale_missed'] += target != stale
                    metrics['blind_reuse_missed'] += target != prior and not retired
                by_event[trial.kind].update(metrics)
                by_goal[goal].update(metrics)
                total.update(metrics)
    assert total['trials'] == total['retired'] + total['proof_skip'] + total['rebuilt']
    assert total['rebuilt'] == total['changed'] - total['retired'] + total['rebuilt_equal']
    assert total['with_history'] == total['renewed'] + total['newly_needed']
    assert total['trials'] == total['retired'] + total['reuse_table'] + total['reuse_branch'] + total['rebuild']
    assert [total[k] for k in ('trials','retired','fresh','fresh_valid_repeat','with_history',
             'renewed','newly_needed','proof_skip','rebuilt','changed','stale_missed',
             'reuse_table','reuse_branch','rebuild','model_equal','unsupported_equal')] == [
             330480,11664,458520,351792,100220,56944,43276,163268,155548,109170,40280,
             241056,8560,69200,36918,16816]
    assert [total[k] for k in ('replay','prefer_fresh','longer','longer_than_replay',
            'alt_longer','alt_longer_than_replay')] == [106728,100276,114,206,0,0]
    assert [total['renew_'+n] for n in NAMES] == [15428,13964,27552]
    assert [total['first_'+n] for n in NAMES] == [10980,16252,16044]
    print('all single edits', dict(total))
    cols = ('trials','retired','fresh','fresh_valid_repeat','with_history','renewed',
            'newly_needed','raw_skip','count_skip','proof_skip','rebuilt','rebuilt_equal',
            'changed','stale_missed','blind_reuse_missed',
            'reuse_table','reuse_branch','rebuild','model_equal','unsupported','unsupported_equal')
    print('columns', *cols)
    for k, c in list(by_goal.items()) + sorted(by_event.items()):
        print(k, *(c[j] for j in cols))
    return total, by_event, by_goal
