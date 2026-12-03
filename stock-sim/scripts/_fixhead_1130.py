import json, re

P = '/mnt/openclaw/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/mnt/openclaw/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
acc = d['account']
clean = acc['snapshots']

html = open(H).read()

# --- header summary block fixed values
html = html.replace('$105,912.85', f"${acc['total_value']:,.2f}")
html = html.replace('$5,912.85', f"${acc['total_unrealized_pnl']:,.2f}")
html = re.sub(r'>\+5\.91%<', f">{acc['total_pnl_pct']:+.2f}%<", html)
html = re.sub(r'>\+0\.00%<(?=[^<]{0,10})', f">{acc['daily_pnl']:+,.2f}<", html, count=1)
html = html.replace('$55,912.82', f"${acc['invested']:,.2f}")

# --- history table: first 12 rows = latest dates, then append remaining
idx = html.find('📜 历史净值')
seg_start = html.find('<tbody>', idx)
seg_end = html.find('</tbody>', seg_start) + len('</tbody>')
seg = html[seg_start:seg_end]
rows = re.findall(r'<tr class="border-t.*?</tr>', seg, flags=re.S)
print('existing rows:', len(rows))
if rows:
    cut = 12
    new_rows = []
    for s in reversed(clean[-cut:]):
        pct = s.get('return_pct', s.get('total_pnl_pct', 0))
        cls = 'text-green-400' if pct >= 0 else 'text-red-400'
        note = (s.get('note') or '').replace('<', '&lt;')
        new_rows.append(
            '<tr class="border-t border-gray-700 hover:bg-gray-700/50">'
            f'<td class="py-3 px-4 text-gray-300">{s["date"]}</td>'
            f'<td class="py-3 px-4">${s["total_value"]:,.2f}</td>'
            f'<td class="py-3 px-4 {cls}">{"+" if pct>=0 else ""}{pct:.2f}%</td>'
            f'<td class="py-2 px-4 text-gray-400 text-xs">{note}</td></tr>'
        )
    rest = rows[cut:]
    seg_new = '<tbody>\n' + '\n'.join(new_rows + rest) + '\n                    </tbody>'
    html = html[:seg_start] + seg_new + html[seg_end:]
    open(H, 'w').write(html)
    print('rewrote history, first new date:', clean[-1]['date'])
