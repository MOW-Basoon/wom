"""Can four cases replace eight? Only given algebra and explicit conditions."""
from collections import Counter
from fractions import Fraction
from panel import ROWS, summarize


def run(tables):
    counts = Counter()
    # For each link and earlier code retain only the case with late code 0.
    # The other four are determined by complementing both codes together.
    for row in ROWS:
        for link in (0,1):
            n = 2 + link
            observed = (n-row[:n].count(None), n-row[3:3+n].count(None))
            offset = Fraction(observed[1]-observed[0], n)
            for early in (0,1):
                actual, baseline = tables[row][link, early, 0]
                other, scenario = tables[row][link, 1-early, 1]
                assert other == {-x for x in actual}
                assert scenario == {offset-x for x in baseline}
                counts['derived'] += 1
                counts['simple_negation_wrong'] += scenario != {-x for x in baseline}
                opposite = {'up':'refuted', 'refuted':'up', 'open':'open'}
                counts['opposite_sign_wrong'] += (
                    opposite[summarize(actual,'sign')] != summarize(other,'sign'))
    a, b = (0,0,0,0,0,0), (1,0,0,0,0,0)
    assert [summarize(tables[r][0,1,1][0],'sign') for r in (a,b)] == ['refuted']*2
    assert [summarize(tables[r][0,0,0][0],'sign') for r in (a,b)] == ['refuted','up']
    assert counts == Counter(derived=2916, simple_negation_wrong=1832, opposite_sign_wrong=1356)
    print('complement both codes, four derived entries / row', dict(counts))
    return counts
