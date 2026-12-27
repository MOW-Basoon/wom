"""Synthetic nominations. Python 3.12 or later, standard library only."""
from itertools import product


def outcomes(c_reply, policy):
    """A and D name B. B names nobody. None denotes a missing reply."""
    if policy not in ("open", "fill", "fixed"):
        raise ValueError(policy)
    if c_reply not in (None, "-", "A", "B", "D"):
        raise ValueError(c_reply)
    choices = "-ABD" if c_reply is None else c_reply
    if policy == "fixed" or (policy == "fill" and c_reply is None):
        choices = [c for c in choices if c == "-"]
    return {c: ("B-" + c + "B").count("B") for c in choices}


def verdict(values):
    return {frozenset(): "conflict", frozenset({True}): "yes",
            frozenset({False}): "no", frozenset({True, False}): "open"}[frozenset(values)]


def two(c_reply, policy):
    return verdict(n == 2 for n in outcomes(c_reply, policy).values())


def total_rule(total):
    rows = product("-BCD", "-ACD", "-ABD", "-ABC")
    valid = [r for r in rows if 4 - r.count("-") == total]
    return verdict(r.count("B") == 2 for r in valid)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this example")
    cases = [(None, "fill"), (None, "open"), ("B", "fill"), ("B", "fixed")]
    decisions = [two(*case) for case in cases]
    assert decisions == ["yes", "open", "no", "conflict"]
    print("two =", *decisions)
    examples = outcomes(None, "open")
    assert examples == {"-": 2, "A": 2, "B": 3, "D": 2}
    print("C =", *(f"{c}:{n}" for c, n in examples.items()))
    # A different question. With two votes each, A and B tie.
    row = "BAAB"
    assert row.count("B") == row.count("A") == 2
    print("tie =", row, "A=2 B=2")
    # Separate data. Only the total number of nominations is known.
    answers = [total_rule(n) for n in range(3)]
    assert answers == ["no", "no", "open"]
    print("total =", *(f"{n}:{v}" for n, v in enumerate(answers)))


if __name__ == "__main__":
    main()
