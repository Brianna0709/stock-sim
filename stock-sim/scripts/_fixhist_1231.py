import json

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/root/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
snaps = d['account']['snapshots']
seen = {}
for s in snaps:
    seen[s['date']] = s
clean = [seen[k] for k in sorted(seen)]

new_labels = json.dumps([s['date'] for s in clean]) + ',\n'
new_values = json.dumps([round(s['total_value'], 2) for s in clean]) + ',\n'

h = open(H).read()
i = h.find('labels: [')
j = h.find('],', i)
h = h[:i] + 'labels: ' + new_labels + h[j + 3:]

k = h.find('data: [', i)
j2 = h.find('],', k)
h = h[:k] + 'data: ' + new_values + h[j2 + 3:]

open(H, 'w').write(h)

h2 = open(H).read()
i = h2.find('labels: [')
seg = h2[i + 8:h2.find('],', i) + 1]
labs = json.loads(seg)
k = h2.find('data: [', i)
seg2 = h2[k + 6:h2.find('],', k) + 1]
vals = json.loads(seg2)
print('labels', len(labs), labs[-2:])
print('data', len(vals), vals[-2:])
