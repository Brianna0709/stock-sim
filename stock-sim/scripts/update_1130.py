import json, collections

path = '/mnt/openclaw/.openclaw/workspace/stock-sim/data/portfolio.json'
with open(path) as f:
    data = json.load(f, object_pairs_hook=collections.OrderedDict)

# 2026-11-30 收盘价：NVDA +1.37% / QQQ 估算 +1.43%(纳指100) / MSFT -1.15%
# 基准：11/27收盘 标普7297.49(-0.25%→实际11/27为前一交易日)、纳指24129.50
# 11/30 收盘：道指50823.73(+0.10%) 标普7344.73(+0.65%) 纳指24479.21(+1.45%)
closes = {
    'NVDA': (151.35, 1.37),
    'MSFT': (490.42, -1.15),
    'QQQ':  (634.86, 1.43),
}

market_value = 0.0
for tkr, pos in data['positions'].items():
    price, chg = closes[tkr]
    pos['prev_price'] = pos['cur_price']
    pos['cur_price'] = price
    pos['market_value'] = round(pos['shares'] * price, 2)
    pos['pnl'] = round(pos['market_value'] - pos['cost_basis'], 2)
    pos['pnl_pct'] = round(pos['pnl'] / pos['cost_basis'] * 100, 2)
    pos['unrealized_pnl'] = pos['pnl']
    pos['unrealized_pnl_pct'] = pos['pnl_pct']
    pos['today_chg_pct'] = chg
    market_value += pos['market_value']

market_value = round(market_value + sum(
    p['market_value'] for t, p in data['positions'].items() if t not in closes), 2)
cash = data['account']['cash']
total_value = round(cash + market_value, 2)
prev_total = data['account']['total_value']
total_pnl = round(total_value - 100000, 2)
pnl_pct = round(total_pnl / 1000, 2) / 10

acc = data['account']
acc['total_value'] = total_value
acc['invested'] = market_value
acc['market_value'] = market_value
acc['total_unrealized_pnl'] = total_pnl
acc['daily_pnl'] = round(total_value - prev_total, 2)
acc['last_update'] = '2026-11-30'
acc['total_pnl'] = total_pnl
acc['total_pnl_pct'] = pnl_pct
acc['return_pct'] = pnl_pct
acc['market_context'] = {
    'sp500': 7344.73, 'sp500_change_pct': 0.65,
    'nasdaq': 24479.21, 'nasdaq_change_pct': 1.45,
    'dow': 50823.73, 'dow_change_pct': 0.10,
    'note': '2026-11-30收盘：纳指+1.45%/标普+0.65%/道指+0.10%；11月纳指-3.77%、标普-3.11%、道指-1.83%'
}

note = ("收盘复盘(11/30周一)：道指50823.73(+0.10%) 标普500 7344.73(+0.65%) 纳指24479.21(+1.45%) | "
        "NVDA $151.35(+1.37%) | MSFT $490.42(-1.15%) | QQQ $634.86(+1.43% 按纳指100估算) | "
        "科技重回主线：费半+2.74%，存储芯片狂欢(希捷+10.58%/西部数据+10.11%/美光+6.73%)、光通信普涨(Coherent+8.42%/Lumentum+7.02%)；"
        "谷歌+7.35%领涨七巨头、特斯拉+3.43%(传特斯拉与SpaceX全股票合并+CLSA上调目标价至520美元)、苹果-1.27%、微软-1.15%失守500；"
        "NVDA盘前因扩大出口管制合规计划(Fleet Intelligence+新设首席合规官)一度-1%，盘中逆转收涨1.37%，但11月累跌超25%创2022年4月来最大单月跌幅；"
        "Anthropic+15.86%创IPO以来最高收盘；中概金龙-1.49%(小鹏-4.2%/B站-5%)；WTI 82.40(-0.82%)、金3639.6；11月非农(预期+8.5万)本周五公布、12/9 FOMC为最大变量")

snap = collections.OrderedDict([
    ('date', '2026-11-30'),
    ('total_value', total_value),
    ('cash', cash),
    ('market_value', market_value),
    ('invested', market_value),
    ('daily_pnl', acc['daily_pnl']),
    ('total_pnl', total_pnl),
    ('total_pnl_pct', pnl_pct),
    ('return_pct', pnl_pct),
    ('note', note),
])
acc['snapshots'].append(snap)
acc['snapshots'] = acc['snapshots'][-400:]

with open(path, 'w') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('total_value', total_value, 'mv', market_value, 'daily', acc['daily_pnl'], 'pnl_pct', pnl_pct)
for s in ['QQQ', 'NVDA', 'MSFT']:
    p = data['positions'][s]
    print(f"  {s}: ${p['cur_price']} ({p['today_chg_pct']:+.2f}%) mv=${p['market_value']:,.2f} pnl={p['unrealized_pnl_pct']:+.2f}%")
