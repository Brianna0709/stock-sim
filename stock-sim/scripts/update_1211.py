import json, os

BASE = '/mnt/openclaw/.openclaw/workspace/stock-sim'
if not os.path.exists(BASE + '/data/portfolio.json'):
    BASE = '/root/.openclaw/workspace/stock-sim'
P = BASE + '/data/portfolio.json'
with open(P) as f:
    d = json.load(f)

if 'snapshots' not in d or not d.get('snapshots'):
    seed = None
    for cand in ['data/portfolio.json.bak_1208', 'data/portfolio.json.bak_1126']:
        p2 = BASE + '/' + cand
        if os.path.exists(p2):
            s = json.load(open(p2))
            if s.get('snapshots'):
                seed = s
                break
    if seed is None:
        raise SystemExit('no seed snapshot file found')
    d = seed
    print('seeded from backup')

acc = d['account']
pos = d['positions']

# 12/10 (Thu) closing prices
prices = {'QQQ': 631.18, 'NVDA': 124.98, 'MSFT': 444.72}
chg = {'QQQ': -3.02, 'NVDA': -5.47, 'MSFT': -3.56}

prev_mv = 0.0
mv_total = 0.0
for t, p in prices.items():
    q = pos[t]
    prev_mv += q['market_value']
    q['prev_price'] = q['cur_price']
    q['cur_price'] = p
    q['market_value'] = round(q['shares'] * p, 2)
    q['pnl'] = round(q['market_value'] - q['cost_basis'], 2)
    q['pnl_pct'] = round(q['pnl'] / q['cost_basis'] * 100, 2)
    q['unrealized_pnl'] = q['pnl']
    q['unrealized_pnl_pct'] = q['pnl_pct']
    q['today_chg_pct'] = chg[t]
    mv_total += q['market_value']

prev_mv = round(prev_mv, 2)
mv_total = round(mv_total, 2)
cash = acc['cash']
total_value = round(cash + mv_total, 2)
total_pnl = round(total_value - 100000, 2)
total_pnl_pct = round(total_pnl / 100000 * 100, 3)
daily_pnl = round(mv_total - prev_mv, 2)

acc['market_value'] = mv_total
acc['invested'] = mv_total
acc['total_value'] = total_value
acc['total_unrealized_pnl'] = total_pnl
acc['total_pnl'] = total_pnl
acc['total_pnl_pct'] = total_pnl_pct
acc['return_pct'] = total_pnl_pct
acc['daily_pnl'] = daily_pnl
acc['last_update'] = '2026-12-10'

note = ("收盘复盘(12/10周四)：道指49148.59(-3.13% 跌1586点) 标普500 7046.57(-2.91%) 纳指23334.34(-3.03%) | "
        "NVDA $124.98(-5.47% 逼近年内新低，几乎回吐黄仁勋回归CEO后全部涨幅) | "
        "MSFT $444.72(-3.56%) | QQQ $631.18(-3.02% 估) | "
        "CPI同比3.7%/环比-0.1%符合预期但未能救市；杀跌三因：①加息落地后鹰派点阵图余波→杀高估值AI；"
        "②AI融资链裂痕(英伟达支持的Nscale因融资问题暂停为Anthropic建大型数据中心)引发AI资本开支闭环担忧；"
        "③10Y美债收益率跌破5%仍高企+美元指数升至105.74(2025年4月来新高)，风险资产全面去杠杆；"
        "费半-4.69%，英特尔-7.42%/AMD-6.94%/高通-5.60%；博通财报创历史新高(AI半导体收入+245%)逆势+1.99%；"
        "金银暴跌(现货金-3.69%报3691/COMEX银-4.81%)；金龙指数-0.20%；蔚来+7.36%/小鹏+7.15%")

snap = {
    'date': '2026-12-10',
    'total_value': total_value,
    'cash': cash,
    'market_value': mv_total,
    'invested': mv_total,
    'daily_pnl': daily_pnl,
    'total_pnl': total_pnl,
    'total_pnl_pct': total_pnl_pct,
    'return_pct': total_pnl_pct,
    'note': note,
}
if not any(s.get('date') == '2026-12-10' for s in d['snapshots']):
    d['snapshots'].append(snap)
if 'snapshots' not in acc or not acc.get('snapshots'):
    acc['snapshots'] = d['snapshots']
elif not any(s.get('date') == '2026-12-10' for s in acc['snapshots']):
    acc['snapshots'].append(snap)

d['account'] = acc
d['meta'].setdefault('currency', 'USD')
d['meta'].setdefault('initial_capital', 100000)

acc['market_context'] = {
    'date': '2026-12-10',
    'sp500': 7046.57, 'sp500_change_pct': -2.91,
    'nasdaq': 23334.34, 'nasdaq_change_pct': -3.03,
    'dow': 49148.59, 'dow_change_pct': -3.13,
    'sox_change_pct': -4.69,
    'note': ('12/10(周四)全线重挫：道指-3.13%跌1586点、标普-2.91%、纳指-3.03%；11月CPI 3.7%符合预期未能救市；'
             'AI融资担忧发酵(Nscale因融资暂停为Anthropic建数据中心)，费半-4.69%，英伟达-5.46%逼近年内新低；'
             '金银暴跌(现货金-3.69%)；美元指数105.74创2025年4月来新高；博通逆势+1.99%')
}

with open(P, 'w') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print('prev_mv', prev_mv, 'mv_total', mv_total)
print('total_value', total_value, 'daily_pnl', daily_pnl, 'total_pnl', total_pnl, 'pct', total_pnl_pct)
for t in prices:
    print(t, pos[t]['cur_price'], pos[t]['market_value'], pos[t]['pnl_pct'], pos[t]['cost_price'])
