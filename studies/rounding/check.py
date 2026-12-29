"""What evidence supports a comparison after a rounding premise is withdrawn?"""
import argparse
from collections import Counter
from contextlib import closing
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import sqlite3
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from ports import compare_columns, run_native

QUERIES = (113, 114, 136, 137)
COUNTS = range(201)
MASKS = range(16)
FLAGS = (0, 1)
# A pair is encoded as 201 * P + T, with 0 <= P,T <= 200.
CLAIMS = (("lead", None), ("witness", 201 * 113 + 137))


def programs():
    """Fixed display rules. The recipient is not told which generated a reply."""
    rules = {
        "higher": lambda n: (n + 1) // 2,
        "lower": lambda n: n // 2,
        "even": lambda n: round(n / 2),
        "Python-divide": lambda n: round(n / 200 * 100),
        "SQLite-divide": lambda n: math.floor(n / 200 * 100 + 0.5),
    }
    table = {name: tuple(fn(n) for n in COUNTS) for name, fn in rules.items()}
    assert len(set(table.values())) == 5
    for row in table.values():
        assert list(row) == sorted(row) and all(abs(2*v - n) <= 1 for n, v in enumerate(row))
    return table


def positions(mask):
    return tuple(n for j, n in enumerate(QUERIES) if mask & (8 >> j))


def disclose(row, mask):
    return tuple((n, row[n]) for n in positions(mask))


def decide(replies, near):
    """Test all count pairs compatible with these replies, not just the five generators."""
    def possible(target):
        for n in COUNTS:
            if near and abs(n - 2*target) > 1:
                continue
            if all(y <= target if x < n else y >= target if x > n else y == target
                   for x, y in replies.items()):
                yield n

    feasible = counterexample = False
    for p, t in product(possible(56), possible(69)):
        if t <= max(p, 200-p) or t-p < 12:
            continue
        feasible = True
        if t-12 <= max(p+12, 188-p):
            counterexample = True
            if replies.get(p) == 56 and replies.get(t) == 69:
                return "witness", 201*p + t
    assert feasible, "Fixed records must admit a completion"
    return ("hold" if counterexample else "lead"), None


def python_records(table):
    states = {(name, mask, near): decide(dict(disclose(row, mask)), near)
              for (name, row), mask, near in product(table.items(), MASKS, FLAGS)}
    records = {}
    for (name, mask, near), claim in states.items():
        support = cited = None
        if claim[0] != "hold":
            valid = (s for s in MASKS if s & mask == s and states[name, s, near] == claim)
            support = min(valid, key=lambda s: (len(positions(s)), positions(s)))
            cited = int(states[name, support, 0] != claim)
        records[name, mask, near] = (*claim, support, cited)
    return records


def sqlite_records(db, table):
    db.executescript("""
        CREATE TABLE stage(g, m, near, cost, PRIMARY KEY(g,m,near));
        CREATE TABLE seen(g, m, x, y, PRIMARY KEY(g,m,x));
    """)
    for name, row in table.items():
        for mask in MASKS:
            replies = disclose(row, mask)
            db.executemany("INSERT INTO stage VALUES(?,?,?,?)",
                           [(name, mask, near, len(replies)) for near in FLAGS])
            db.executemany("INSERT INTO seen VALUES(?,?,?,?)",
                           [(name, mask, x, y) for x, y in replies])
    db.executescript((ROOT / "bounds.sql").read_text("utf-8"))
    db.execute("CREATE TABLE checked AS SELECT * FROM verdict")
    rows = list(db.execute((ROOT / "support.sql").read_text("utf-8")))
    assert len(rows) == len({r[:3] for r in rows}) == 160
    return {r[:3]: r[3:] for r in rows}


def proposals(db, table, states):
    """A true conclusion alone does not validate the submitted citations."""
    choices = product(table, MASKS, MASKS, FLAGS, FLAGS, CLAIMS)
    rows, accepted, same_answer = [], set(), set()
    for i, (g, received, cited, active, used, claim) in enumerate(choices):
        rows.append((i, g, received, cited, active, used, *claim))
        if states[g, received, active][:2] == claim:
            same_answer.add(i)
        if cited & received == cited and used <= active and states[g, cited, used][:2] == claim:
            accepted.add(i)
    db.execute("CREATE TABLE offered(i PRIMARY KEY,g,m,s,n,c,answer,pair)")
    db.executemany("INSERT INTO offered VALUES(?,?,?,?,?,?,?,?)", rows)
    verified = db.execute("""
        SELECT x.i FROM offered x JOIN checked v
        ON v.g=x.g AND v.m=x.s AND v.near=x.c
        AND v.answer=x.answer AND v.pair IS x.pair
        WHERE (x.m | x.s)=x.m AND x.n>=x.c
    """)
    assert accepted == {i for i, in verified} and accepted <= same_answer
    return dict(proposed=len(rows), valid=len(accepted),
                right_answer_invalid_support=len(same_answer - accepted),
                acceptance_digest=digest(sorted(accepted)))


def digest(data):
    return sha256(json.dumps(data, separators=(",", ":"), sort_keys=True).encode()).hexdigest()


def transitions(table, states):
    counts = {k: Counter() for k in ("initial", "withdraw", "reply", "restore")}
    unique = {k: {} for k in counts}
    paths = []

    def observe(event, key, label):
        counts[event][label] += 1
        assert unique[event].setdefault(key, label) == label

    for g, row in table.items():
        for m in MASKS:
            replies = disclose(row, m)
            start, off = states[g, m, 1], states[g, m, 0]
            observe("initial", replies, start[0])
            assert off[0] in ("hold", start[0])
            if start[0] == "hold":
                label = "already_held"
            elif off[0] == "hold":
                label = "lost"
            else:
                label = "new_support" if start[3] else "intact"
            observe("withdraw", replies, label)
            for bit in (0, 1, 2, 4, 8):
                if m & bit:
                    continue
                end = m | bit
                new = disclose(row, end)
                current, restored = states[g, end, 0], states[g, end, 1]
                if bit:
                    assert off[0] == "hold" or off[0] == current[0]
                    status = ("already_determined" if off[0] != "hold" else
                              "still_held" if current[0] == "hold" else "resolved_by_reply")
                    observe("reply", (replies, new), status)
                assert current[0] == "hold" or current[0] == restored[0]
                status = ("already_determined" if current[0] != "hold" else
                          "still_held" if restored[0] == "hold" else "resolved_by_premise")
                observe("restore", new, status)
                paths.append([g, m, bit, start, off, current, restored])
    assert states["higher", 8, 1] == ("lead", None, 8, 1)
    assert states["higher", 8, 0][0] == "hold"
    assert states["higher", 10, 0] == ("lead", None, 10, 0)
    assert states["SQLite-divide", 9, 0][:2] == CLAIMS[1]
    return dict(occurrences=counts, distinct={k: Counter(d.values()) for k, d in unique.items()},
                histories=len(paths), history_digest=digest(paths))


def compute(native=False):
    table = programs()
    records = python_records(table)
    with closing(sqlite3.connect(":memory:")) as db:
        assert sqlite_records(db, table) == records
        proofs = proposals(db, table, records)
    return dict(evidence=transitions(table, records), support=proofs,
                arithmetic=compare_columns(tuple(table.values()), run_native() if native else None))


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--native", action="store_true", help="also require Rscript and julia on PATH")
    out = json.dumps(compute(args.parse_args().native), indent=2, sort_keys=True) + "\n"
    if (ROOT / "results.json").read_text("utf-8") != out:
        raise SystemExit("results.json differs from the computation")
    print(out, end="")
