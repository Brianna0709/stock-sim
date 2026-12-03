import json, re

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/root/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
snaps = d['account']['snapshots']
seen, clean = set(), []
for s in snaps:
    if s['date'] in seen:
        continue
    seen.add(s['date'])
    clean.append(s)
clean.sort(key=lambda s: s['date'])

labels = json.dumps([s['date'] for s in clean])
values = json.dumps([round(s['total_value'], 2) for s in clean])

html = open(H).read()
html, n1 = re.subn(r'(\n\s*labels: )\[.*?\](,\n)', lambda m: m.group(1) + labels + m.group(2), html, count=1, flags=re.S)
html, n2 = re.subn(r"(data: \[)\d+(?:\.\d+)?(?:, [\d\.]+)*\]", lambda m: m.group(1) + values[1:-1] + ']', html, count=1)
open(H, 'w').write(html)
print('labels replaced', n1, 'data replaced', n2, 'points', len(clean))
print('last label', clean[-1]['date'], clean[-1]['total_value'])
