"""Same edits, different information from the source. Count supplied fields too."""
from collections import Counter
from panel import GOALS, KEYS, ROWS
from questions import labels, ask
from updates import edits, truth_after
from library import retain


def run(tables):
    total = Counter()
    for row in ROWS:
        events = [e for e in edits(row) if e.replaced]
        assert len(events)==4
        assert events[2].notice() == events[3].notice()
        for goal in GOALS:
            out = labels(tables[row], goal)
            for key in KEYS:
                _, saved, _ = ask(out, {}, key.__getitem__)
                for trial in events:
                    event, new = trial.notice(), truth_after(trial, key)
                    j, = event.replaced
                    before = retain(saved, event)
                    def test(start):
                        result, _, path = ask(out, start, new.__getitem__)
                        assert result == out[KEYS.index(new)]
                        return len(path)
                    # New version marker alone. No promise of a flip.
                    normal = test(before)
                    # The issuer explicitly certifies the transformation
                    # relative to the old version, not the underlying bit.
                    certified = before.copy()
                    if j in saved:
                        certified[j] = saved[j] ^ int(trial.kind.startswith('revise_'))
                    mapped = test(certified)
                    # The issuer sends the new value in every trial, even if unneeded.
                    embedded = test(before | {j:new[j]})
                    # Assuming every new version flips the bit is an unsafe shortcut.
                    guess = before.copy()
                    if j in saved:
                        guess[j] = 1 - saved[j]
                    bad, _, _ = ask(out, guess, new.__getitem__)
                    total['trials'] += 1
                    total['version_checks'] += normal
                    total['map_checks'] += mapped
                    total['maps_sent'] += 1
                    total['value_checks'] += embedded
                    total['values_sent'] += 1
                    total['more_checks_for_map'] += mapped > normal
                    total['more_checks_for_value'] += embedded > normal
                    total['false_flip_wrong'] += bad != out[KEYS.index(new)]
    assert tuple(total[k] for k in ('trials','version_checks','map_checks','value_checks',
                                     'false_flip_wrong')) == (116640,70112,13072,13072,13632)
    print('information in the notice', dict(total))
    return total
