import json, re

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
H = '/root/.openclaw/workspace/stock-sim/standalone.html'

d = json.load(open(P))
pos = d['positions']
acc = d['account']
html = open(H).read()

# --- positions table rows: rebuild the 3 rows by ticker anchor
rows_cfg = [
    ('QQQ', '纳指100ETF'),
    ('NVDA', '英伟达'),
    ('MSFT', '微软'),
]

# Parse table rows in the positions tbody
m = re.search(r'(<tbody>)(.*?)(</tbody>)', html, re.S)
tbody = m.group(2)
trs = re.findall(r'<tr.*?</tr>', tbody, re.S)

def fmt_money(v):
    return f"${v:,.2f}"

new_trs = []
for tr in trs:
    matched = None
    for t, kw in rows_cfg:
        if kw in tr or f'>{t}<' in tr:
            matched = t
    if matched is None:
        new_trs.append(tr)
        continue
    p = pos[matched]
    cells = re.findall(r'<td.*?</td>', tr, re.S)
    if len(cells) < 7:
        new_trs.append(tr)
        continue
    up = p['unrealized_pnl'] >= 0
    day_up = p['today_chg_pct'] >= 0
    def setcell(c, inner, cls=None):
        if cls:
            c = re.sub(r'text-(?:green|red)-400', cls, c)
        return re.sub(r'(<td[^>]*>)(.*?)(</td>)', lambda mm: mm.group(1) + inner + mm.group(3), c, flags=re.S)
    cls_pnl = 'text-green-400' if up else 'text-red-400'
    cls_day = 'text-green-400' if day_up else 'text-red-400'
    cells[2] = setcell(cells[2], fmt_money(p['cur_price']))
    cells[4] = setcell(cells[4], fmt_money(p['market_value']))
    cells[5] = setcell(cells[5], ('+' if up else '') + f"{p['unrealized_pnl_pct']:.2f}%", cls_pnl)
    cells[6] = setcell(cells[6], ('+' if day_up else '') + f"{p['today_chg_pct']:.2f}%", cls_day)
    # rebuild tr preserving non-td content
    rebuilt = tr
    for old, new in zip(re.findall(r'<td.*?</td>', tr, re.S), cells):
        rebuilt = rebuilt.replace(old, new, 1)
    new_trs.append(rebuilt)

new_tbody = ''.join(new_trs)
html = html[:m.start(2)] + new_tbody + html[m.end(2):]

# --- daily pnl sign/color & text
html = re.sub(r'(<div class="text-sm text-gray-400">当日盈亏</div>\s*<div class="text-2xl font-bold )text-(?:red|green)-400(">)\$?[-+]?[\d,\.]+',
              lambda mm: f"{mm.group(1)}{'text-green-400' if acc['daily_pnl']>=0 else 'text-red-400'}{mm.group(2)}" + (('+' if acc['daily_pnl']>=0 else '-') + f"${abs(acc['daily_pnl']):,.2f}"), html)

# --- news line
NEWS = ('📰 12/2收盘：道指+0.63%七连涨创新高，标普-0.04%、纳指-0.45%；资金从科技轮动至医疗/金融价值股，'
        '费半-2.59%，英伟达-3%(国会听证承压)、谷歌-2.78%，存储股集体回调；微软+0.23%逆势收红；'
        'ADP就业+7.6万不及预期；VIX约24；周五11月非农、12/8-9 FOMC为最大变量')
html = re.sub(r'📰 (?:(?!</div>).)*', NEWS, html, count=1)

open(H, 'w').write(html)
print("rows fixed")
