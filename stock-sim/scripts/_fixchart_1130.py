import json, re

P = '/mnt/openclaw/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/mnt/openclaw/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
clean = d['account']['snapshots']
html = open(H).read()

labels = json.dumps([s['date'] for s in clean])
values = json.dumps([round(s['total_value'], 2) for s in clean])

lines = html.split('\n')
n = 0
for i, ln in enumerate(lines):
    if ln.strip().startswith('labels: ['):
        indent = ln[:len(ln) - len(ln.lstrip())]
        lines[i] = f'{indent}labels: {labels},'
        n += 1
    elif ln.strip().startswith('data: ['):
        indent = ln[:len(ln) - len(ln.lstrip())]
        lines[i] = f'{indent}data: {values},'
        n += 1
html = '\n'.join(lines)
open(H, 'w').write(html)
print('replaced lines:', n, 'points:', len(clean), 'last:', clean[-1]['date'], clean[-1]['total_value'])
