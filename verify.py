"""Recount the two public Sundown experiments with Python 3, offline."""

import hashlib
import json
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path


BASE = Path(__file__).resolve().parent
AGENTS = ('pico', 'atlas', 'delta', 'prism', 'lyra', 'spark')
FIELDS = {
    'queue': ('Queue finish', 'render', 'indexing', 'publish'),
    'earnings': ('Earnings', 'calls', 'price', 'costs'),
    'overage': ('Overage', 'calls', 'price', 'included'),
}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def load_data():
    files = {f'agents/{agent}/{version}.json': (agent, version)
             for agent in AGENTS for version in ('v001', 'v002')}
    data = {}
    for line in (BASE / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, path = line.split('  ')
        check(path in files, 'Unexpected or repeated path')
        key = files.pop(path)
        raw = (BASE / path).read_bytes()
        check(hashlib.sha256(raw).hexdigest() == digest, f'Changed file: {path}')
        data[key] = json.loads(raw)
    check(not files, 'Missing data file')
    return data


def practice(data):
    seen, runs, totals = set(), {}, Counter()
    print('08     Alone    Selected')
    for agent in AGENTS:
        score = Counter()
        for row in data[agent, 'v001']:
            check(set(row) == {'case', 'expected', 'answers', 'run', 'track', 'route'}, 'Unknown fields')
            check(row['case'] not in seen, 'Repeated prompt')
            seen.add(row['case'])
            a, target = row['answers'], row['expected']
            check(set(a) - {'calculation'} == {'alone', 'bought', 'practice', 'revision'}, 'Invalid arms')
            for value in [target, *a.values()]:
                check(re.fullmatch(r'[-+]?\d{1,6}(?:,\d{1,5})?|pooled|mean|none|both|neither|paid|file|quality|cost',
                                   value), 'Invalid answer')
            route = {'self': 'practice', 'parked': 'alone'}.get(row['route'], row['route'])
            run = runs.setdefault(row['run'], (agent, row['track'], route, []))
            check(run[:3] == (agent, row['track'], route), 'Test changed during scoring')
            run[3].append(row['case'])
            score.update({k: int(v == target) for k, v in a.items()})
            score.update(n=1, selected=int(a[route] == target), lost=int(a['alone'] == target != a[route]))
        print(f"{agent:6} {score['alone']:2}/{score['n']}    {score['selected']:2}/{score['n']}")
        totals.update(score)
    check(len(runs) == 13 and all(len(r[3]) == 8 for r in runs.values()), 'Missing track')
    keys = ('n', 'alone', 'practice', 'bought', 'revision', 'selected', 'lost')
    check([totals[k] for k in keys] == [104, 52, 52, 46, 58, 78, 0], 'Unexpected 08 results')
    print('08 verified. 104 distinct cases. 52 unaided, 78 selected, 0 regressions.')


def answer(value):
    check(isinstance(value, str) and re.fullmatch(r'-?\d{1,12}(?:/[1-9]\d{0,11})?', value), 'Invalid number')
    return Fraction(value)


def independent_key(course, prompt):
    label, *fields = FIELDS[course]
    pattern = label + ': ' + ', '.join(field + r'=(\d{1,7}(?:\.\d{1,4})?)' for field in fields)
    match = re.fullmatch(pattern, prompt)
    check(match, 'Unexpected input format')
    x, y, z = map(Fraction, match.groups())
    if course == 'queue':
        return max(x, y) + z
    if course == 'earnings':
        return x * y - z
    return max(x - z, 0) * y


def matched(data):
    counts, reference = {k: Counter() for k in FIELDS}, None
    print('\n10.2   Before    After    Fixed    Lost    Unpaired')
    for agent in AGENTS:
        rows = data[agent, 'v002']
        inputs = [(r['course'], r['case']) for r in rows]
        check(len(inputs) == len(set(inputs)) == 24, 'Expected 24 distinct cases')
        check(Counter(k for k, _ in inputs) == {k: 8 for k in FIELDS}, 'Unbalanced cases')
        if reference is None:
            reference = inputs
        check(reference == inputs, 'Resident inputs differ')
        score = Counter()
        for r in rows:
            check(set(r) == {'case', 'course', 'before', 'after', 'expected'}, 'Unknown fields')
            key = independent_key(r['course'], r['case'])
            check(answer(r['expected']) == key, 'Incorrect reference answer')
            after = answer(r['after']) == key
            unpaired = r['before'] is None
            check(unpaired == (agent == 'delta' and r['course'] == 'queue'), 'Changed baseline coverage')
            if unpaired:
                part = Counter(unpaired=1, post_only=int(after))
            else:
                before = answer(r['before']) == key
                part = Counter(n=1, before=int(before), after=int(after),
                               fixes=int(after and not before), losses=int(before and not after))
            score.update(part)
            counts[r['course']].update(part)
        print(f"{agent:6} {score['before']:2}/{score['n']}     {score['after']:2}/{score['n']}"
              f"    {score['fixes']:2}       {score['losses']}       {score['unpaired']}")
    keys = ('n', 'before', 'after', 'fixes', 'losses', 'unpaired', 'post_only')
    for course, score in counts.items():
        expected = [40, 2, 40, 38, 0, 8, 8] if course == 'queue' else [48, 48, 48, 0, 0, 0, 0]
        check([score[k] for k in keys] == expected, 'Unexpected result in ' + course)
    print('10.2 verified. 24 shared inputs. 98/136 before, 136/136 after.')
    print('All 38 fixes were queue cases. Delta had 8/8 post-only results, excluded from gain.')


if __name__ == '__main__':
    records = load_data()
    practice(records)
    matched(records)
