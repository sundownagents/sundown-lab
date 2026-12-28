"""Validate a local copy. No model calls or third-party libraries."""
import hashlib,json,re
from collections import Counter
from pathlib import Path

base=Path(__file__).resolve().parent
def require(ok,message):
    if not ok:raise ValueError(message)
names={'atlas','delta','lyra','pico','prism','spark'}
paths={f'agents/{name}/v001.json' for name in names}
seen=set()
results=Counter()
runs={}
for line in (base/'SHA256SUMS').read_text().splitlines():
    digest,name=line.split('  ')
    require(name in paths,'Unexpected path or duplicate')
    paths.remove(name)
    raw=(base/name).read_bytes()
    require(hashlib.sha256(raw).hexdigest()==digest,'Digest changed')
    points=Counter()
    for row in json.loads(raw):
        require(set(row)=={'case','expected','answers','run','track','route'},'Unexpected columns')
        require(row['case'] not in seen,'Duplicate prompt')
        seen.add(row['case'])
        answers=row['answers']
        require(set(answers)-{'calculation'}=={'alone','bought','practice','revision'},'Invalid arms')
        expected=row['expected']
        for value in [expected,*answers.values()]:
            require(re.fullmatch(r'(?:[-+]?\d{1,6}(?:,\d{1,5})?|pooled|mean|none|both|neither|paid|file|quality|cost)',value),'Unexpected answer')
        selected={'self':'practice','parked':'alone'}.get(row['route'],row['route'])
        run=runs.setdefault(row['run'],(name,row['track'],selected,[]))
        require(run[:3]==(name,row['track'],selected),'Selection changed mid-test')
        run[3].append(row['case'])
        points.update({k:int(v==expected) for k,v in answers.items()})
        points.update(n=1,selected=int(answers[selected]==expected),lost=int(answers['alone']==expected!=answers[selected]))
    print(name.split('/')[1],points['alone'],points['selected'],'of',points['n'])
    results.update(points)
require(not paths and len(runs)==13 and all(len(v[3])==8 for v in runs.values()),'Missing tracks')
require([results[x] for x in ('n','alone','practice','bought','revision','selected','lost')]==[104,52,52,46,58,78,0],'Unexpected totals')
print('Verified saved answers. 104 unique cases, 52 unaided, 78 after selection.')
