"""04. Give both receivers raw documents and compare each with the test labels."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sqlite3
import subprocess

here = Path(__file__).resolve().parent

# Four questions; all eligibility and item-level meaning are supplied, not inferred.
tasks=(('both','drop','paired'),('each','drop','gap'),
       ('roster','free','interval'),('roster','zero','scenario'))
shared=('measure','unit','window','roster','order','pre','post_a','post_b')
specific=('frame','missing','claim')
fields=shared+specific+('batch',)
db_keys=('item','den_unit','period','id_family','time_dir','early_y','late_a','late_b',
         'people','na','target','export_tag')
js_keys=('question','baseUnit','lookback','idSpace','direction','yes0','yes1A','yes1B',
         'target','unknowns','kind','note')
def registry(rev,codes,task):
    return dict(zip(fields,('seek','person','30d','panel-'+rev,'later-earlier',
                            *codes,*task,'original'),strict=True))

def cases():
    for rev,codes,t in product(('a','b'),product(('0','1'),repeat=3),range(len(tasks))):
        good=registry(rev,codes,tasks[t])
        # Valid controls include a display name change, optional tag omitted,
        # equivalent duration in this registry and a changed key order.
        yield 'good',True,good,good.copy()
        yield 'rename',True,good,dict(good,batch='display')
        yield 'no_tag',True,good,{k:v for k,v in good.items() if k!='batch'}
        yield 'same_window',True,good,dict(good,window='P30D')
        yield 'order_only',True,good,dict(reversed(list(good.items())))
        alternatives=['give','event','90d','panel-'+('a' if rev=='b' else 'b'),
                      'earlier-later',*('1' if v=='0' else '0' for v in codes),
                      'each' if t!=1 else 'both','free' if t!=2 else 'zero','cause']
        for k,new in zip(shared+specific,alternatives,strict=True):
            assert good[k]!=new
            yield 'omit',False,good,{i:v for i,v in good.items() if i!=k}
            yield 'alter',False,good,{**good,k:new}
        # Coherent for another claim, not for the registered question.
        yield 'other_question',False,good,registry(rev,codes,tasks[(t+1)%len(tasks)])


def render(row, names):
    lookup = dict(zip(fields, names, strict=True))
    return json.dumps({lookup[k]: v for k, v in row.items()}, separators=(',', ':'))


def extra_cases(text, names):
    # Inject directly into the wire text. A dict could destroy a repeated key.
    def add(pair):
        return text[:-1] + ',' + pair + '}'

    def both_sides(sample, reason):
        for a, b in ((sample, text), (text, sample), (sample, sample)):
            yield a, b, reason

    for addition in ('"window_days":90', '"lookback_days":"90"', '"caption":"title"',
                     r'"\u0077indow_days":"90"', '"other":null'):
        yield from both_sides(add(addition), 'unknown-key')
    for name in names:
        key = json.dumps(name)
        escaped = r'"\u%04x%s"' % (ord(name[0]), name[1:])
        regular = key + ':'
        alternative = escaped + ':'
        yield text, text.replace(regular, alternative), 'ok'
        # Test identical values as well as conflicting ones, with both orders.
        value = text.split(regular, 1)[1].split(',', 1)[0].rstrip('}')
        for token in (key, escaped):
            for second in ('"90d"', value):
                pair = token + ':' + second
                for sample in ('{' + pair + ',' + text[1:], add(pair)):
                    yield from both_sides(sample, 'duplicate-key')
    for invalid in (text + 'x', text[:-1] + ',}', '[]', text + '\0',
                    add('"more":[]'), add('"more":{"window":"30d"}')):
        yield from both_sides(invalid, 'invalid')
    yield from both_sides(text.replace('"30d"', 'null'), 'value-type')
    yield from both_sides(text.replace('"30d"', '30'), 'value-type')
    yield from both_sides(text.replace('"30d"', '"90d","rogue":"x"'), 'unknown-key')
    yield from both_sides(text.replace('"' + names[2] + '":"30d",', ''), 'missing-field')


def run_layout(db, sql, layout, names):
    rows, expected = [], []
    wrong_reference, controls = [], []
    for label, valid, reg, row in cases():
        a, b = render(reg, names), render(row, names)
        rows.append([layout, a, b])
        expected.append([int(label != 'omit'), int(valid), int(label in ('good', 'order_only')),
                         'ok' if valid else 'missing-field' if label == 'omit' else 'mismatch'])
        if label == 'alter':
            wrong_reference.append(b)
        if label == 'good':
            controls.append(a)
    assert (len(rows), len(wrong_reference), len(controls)) == (1792, 704, 64)
    for b in wrong_reference:
        rows.append([layout, b, b])
        expected.append([1, 1, 1, 'ok'])
    extras = Counter()
    for text in controls:
        for a, b, why in extra_cases(text, names):
            rows.append([layout, a, b])
            expected.append([1, 1, 1, why] if why == 'ok' else [0, 0, 0, why])
            extras[why] += 1
    result = subprocess.run(['node', str(here/'receiver.mjs')], input=json.dumps(rows),
                            capture_output=True, text=True, encoding='utf-8', check=True)
    responses = json.loads(result.stdout)
    counts = [[0] * 4 for _ in range(3)]
    for i, ((fmt, a, b), wanted, js) in enumerate(zip(rows, expected, responses, strict=True)):
        got = list(db.execute(sql, dict(layout=fmt, registry=a, incoming=b)).fetchone())
        assert got == js == wanted, (i, fmt, a, b, got, js, wanted)
        if i < 1792:
            for j, passed in enumerate(got[:3]):
                # Accepted, correctly blocked, false acceptance, false rejection.
                counts[j][{(1,1):0, (0,0):1, (0,1):2, (1,0):3}[wanted[1], passed]] += 1
    assert counts == [[320,704,768,0], [320,1472,0,0], [128,1472,0,192]]
    assert extras['duplicate-key'] == 64 * 12 * 2 * 2 * 2 * 3
    print(layout, 'SQL + JS / 1792', counts, 'copied errors', len(wrong_reference), dict(extras))
    return responses[:1792]


def maintenance():
    for layout in ('shared', 'native'):
        for copies in (8, 2, 1):
            def build(version):
                slots, outputs = {}, []
                for tool, task in product(('db', 'js'), range(4)):
                    names = fields if layout == 'shared' else db_keys if tool == 'db' else js_keys
                    for k, name in zip(shared + specific, names[:-1], strict=True):
                        address = (tool if copies > 1 else None,
                                   task if copies == 8 or k in specific else None, k)
                        value = (k, version if k == 'post_b' else 0)
                        slots[address] = value
                        outputs.append((tool, task, name, slots[address]))
                return slots, outputs
            before, first = build(0)
            after, last = build(1)
            metrics = (len(before), sum(before[k] != after[k] for k in after),
                       len(first), sum(a != b for a, b in zip(first, last, strict=True)))
            assert metrics == {8:(88,8), 2:(40,2), 1:(20,1)}[copies] + (88,8)
            print(layout, 'stored, edited, sent, changed', metrics)


def run():
    db = sqlite3.connect(':memory:')
    try:
        db.execute('PRAGMA temp_store=MEMORY')
        sql = (here/'receiver.sql').read_text(encoding='utf-8')
        results = [run_layout(db, sql, fmt, names)
                   for fmt, names in [('shared', fields), ('js', js_keys), ('db', db_keys)]]
        assert results[0] == results[1] == results[2]
    finally:
        db.close()
    maintenance()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    run()
