import json

P = '/mnt/openclaw/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/mnt/openclaw/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
acc = d['account']
clean = acc['snapshots']

html = open(H).read()
idx = html.find('📜 历史净值')
seg_start = html.find('<tbody>', idx)
seg_end = html.find('</tbody>', seg_start) + len('</tbody>')
rows = []
for s in reversed(clean[-40:]):
    pct = s.get('return_pct', s.get('total_pnl_pct', 0))
    cls = 'text-green-400' if pct >= 0 else 'text-red-400'
    note = (s.get('note') or '').replace('<', '&lt;')
    rows.append(
        '<tr class="border-t border-gray-700 hover:bg-gray-700/50">'
        f'<td class="py-3 px-4 text-gray-300">{s["date"]}</td>'
        f'<td class="py-3 px-4">${s["total_value"]:,.2f}</td>'
        f'<td class="py-3 px-4 {cls}">{"+" if pct>=0 else ""}{pct:.2f}%</td>'
        f'<td class="py-2 px-4 text-gray-400 text-xs">{note}</td></tr>'
    )
new_tbody = '<tbody>\n' + '\n'.join(rows) + '\n                    </tbody>'
html = html[:seg_start] + new_tbody + html[seg_end:]
open(H, 'w').write(html)

# verify chart arrays match snapshots tail
import re
m = re.search(r'const\s+chartData\s*=\s*(\[.*?\])', html, flags=re.S)
arr = json.loads(m.group(1))
print('chart last 3:', arr[-3:], 'snap last 3:', [round(s['total_value'],2) for s in clean[-3:]])
print('history first row date:', clean[-1]['date'], 'rows:', len(rows))
