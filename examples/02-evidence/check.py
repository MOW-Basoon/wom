"""Three synthetic examples. Run with Python 3.12, no external packages."""
import csv
from io import StringIO
from itertools import product


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def ballots():
    # C either returned an empty list or did not respond. Two other people named B.
    data = StringIO(newline="")
    csv.writer(data).writerows([["no", None], ["yes", ""]])
    data.seek(0)
    rows = list(csv.reader(data))
    check([cell for flag, cell in rows], ["", ""])
    possible = []
    for flag, cell in rows:
        choices = ("", "A", "B", "D") if flag == "no" else (cell,)
        possible.append({2 + int(name == "B") for name in choices})
    check(possible, [{2, 3}, {2}])
    print("1  no_reply={2,3}  explicit_none={2}")


def joint():
    # Four people, no self-nominations, at most one choice each, exactly two votes.
    people = "ABCD"
    options = ["-" + people.replace(p, "") for p in people]
    results = []
    for row in product(*options):
        if row.count("-") != 2:
            continue
        leader = row.count("B") > max(row.count(p) for p in "ACD")
        mutual = row[1] == "C" and row[2] == "B"
        results.append((leader, mutual))
    counts = (len(results), sum(a for a, b in results), sum(b for a, b in results),
              sum(a and b for a, b in results))
    check(counts, (54, 3, 1, 0))
    print("2  total=%d  B_alone=%d  BC_mutual=%d  both=%d" % counts)


def coding():
    # First wave: one yes among five people. Second wave: two different forms.
    a, b = (0, 1), (0, 0, 1)
    net = {(ca, cb): a.count(ca) + b.count(cb) - 1
           for ca, cb in product((0, 1), repeat=2)}
    check(net, {(0, 0): 2, (1, 0): 2, (0, 1): 1, (1, 1): 1})
    check(all(delta > 0 for delta in net.values()), True)
    changes = sorted({100 * delta // 5 for delta in net.values()})
    check(changes, [20, 40])
    print("3  increased=yes  change_pp={+20,+40}  exact_needs=B")


if __name__ == "__main__":
    ballots()
    joint()
    coding()
