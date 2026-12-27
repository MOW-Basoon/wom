"""A stronger ordinary-library control. Keep the eight conditional outputs.

The cache key covers both link hypotheses. A one-branch shortcut is allowed
only with an explicit scope. Rechecking a report, asking someone for a field
and computing the underlying survey function are different operations.
"""
from dataclasses import dataclass
from functools import lru_cache

from panel import KEYS, project, tallies
from questions import ask, labels


def retain(old, event):
    return {j: v for j, v in old.items() if j not in event.replaced + event.absent}


def combine(goal, items):
    """Summarize the union without reading observations again."""
    if goal == 'set':
        return frozenset().union(*items)
    distinct = set(items)
    if len(distinct) == 1:
        return items[0]
    return 'open' if goal.endswith('sign') else 'unresolved'


@lru_cache(maxsize=1024)
def drop_axes(goal, out, absent):
    if not absent:
        return out
    keep = set(range(3)).difference(absent)
    return tuple(combine(goal, [v for k, v in zip(KEYS, out)
                                 if all(k[j] == key[j] for j in keep)]) for key in KEYS)


@dataclass(frozen=True)
class Stored:
    row: tuple
    goal: str
    outputs: tuple
    known: tuple

    def update(self, event, lookup, compute):
        if self.goal.startswith('no_') and not event.active:
            return 'withdrawn', (), 'retired', None
        have = retain(dict(self.known), event)
        earlier = project(self.row, None)
        now = project(event.row, None)
        if earlier == now:
            out, action, base = self.outputs, 'reuse_table', event.row
        elif 0 in have and project(self.row, have[0]) == project(event.row, have[0]):
            # Safe for the retained link only. Keep the original row with the
            # original table. In a later step, compare against THAT row.
            out, action, base = self.outputs, 'reuse_branch', self.row
        else:
            out, action, base = compute(event.row, self.goal), 'rebuild', event.row
        effective = drop_axes(self.goal, out, event.absent)
        response, known, path = ask(effective, have, lookup, event.absent)
        return response, path, action, Stored(base, self.goal, out, tuple(known.items()))


@lru_cache(maxsize=256)
def model(row, goal):
    return labels(tallies(row), goal)


def open_record(row, goal, key):
    out = model(row, goal)
    response, known, path = ask(out, {}, key.__getitem__)
    return Stored(row, goal, out, tuple(known.items())), response, path
