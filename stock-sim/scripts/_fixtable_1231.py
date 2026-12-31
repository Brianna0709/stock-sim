import json

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/root/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
h = open(H).read()

rows = []
for sym in ['QQQ', 'NVDA', 'MSFT']:
    p = d['positions'][sym]
    upnl = p['unrealized_pnl_pct']
    chg = p['today_chg_pct']
    c1 = 'text-green-400' if upnl >= 0 else 'text-red-400'
    c2 = 'text-green-400' if chg >= 0 else 'text-red-400'
    c0 = 'text-green-400' if p['unrealized_pnl'] >= 0 else 'text-red-400'
    rows.append(
        '<tr class="border-t border-gray-700 hover:bg-gray-700/50">'
        f'<td class="py-3 px-4 font-bold {c0}">{sym}</td>'
        f'<td class="py-3 px-4">${p["cost_price"]:,.2f}</td>'
        f'<td class="py-3 px-4">${p["cur_price"]:,.2f}</td>'
        f'<td class="py-3 px-4">{p["shares"]}</td>'
        f'<td class="py-3 px-4">${p["market_value"]:,.2f}</td>'
        f'<td class="py-3 px-4 {c1}">{"+" if upnl>=0 else ""}{upnl:.2f}%</td>'
        f'<td class="py-3 px-4 {c2}">{"+" if chg>=0 else ""}{chg:.2f}%</td>'
        '</tr>'
    )
new_tbody = '<tbody>\n' + '\n'.join(rows) + '\n</tbody>'

idx = h.find('当前持仓')
s = h.find('<tbody>', idx)
e = h.find('</tbody>', s) + len('</tbody>')
h = h[:s] + new_tbody + h[e:]
open(H, 'w').write(h)
print('positions table updated')
