import json

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d = json.load(open(P))
acc = d['account']

# 2027-01-01 美股休市（元旦），价格沿用 2026-12-31 收盘
prices = {'QQQ': 665.28, 'NVDA': 134.89, 'MSFT': 457.09}
prev = {'QQQ': 668.65, 'NVDA': 136.67, 'MSFT': 462.17}
chg = {'QQQ': -0.65, 'NVDA': -1.30, 'MSFT': -1.10}

mv_total = 0.0
for k, v in d['positions'].items():
    v['prev_price'] = prev[k]
    v['cur_price'] = prices[k]
    v['today_chg_pct'] = chg[k]
    v['market_value'] = round(v['shares'] * prices[k], 2)
    v['unrealized_pnl'] = round(v['market_value'] - v['cost_basis'], 2)
    v['unrealized_pnl_pct'] = round(v['unrealized_pnl'] / v['cost_basis'] * 100, 2)
    v['pnl'] = v['unrealized_pnl']
    v['pnl_pct'] = v['unrealized_pnl_pct']
    mv_total += v['market_value']
mv_total = round(mv_total, 2)

previous_total = acc['total_value']
total = round(acc['cash'] + mv_total, 2)
cost_total = sum(x['cost_basis'] for x in d['positions'].values())

acc['market_value'] = mv_total
acc['invested'] = mv_total
acc['total_value'] = total
acc['total_unrealized_pnl'] = round(total - acc['cash'] - cost_total, 2)
acc['total_pnl'] = round(total - 100000, 2)
acc['total_pnl_pct'] = round((total - 100000) / 1000, 2)
acc['return_pct'] = acc['total_pnl_pct']
acc['daily_pnl'] = 0.0
acc['last_update'] = '2027-01-01'

note = ("收盘复盘(2027/01/01周五·元旦全市场休市)：美股、港股、A股均休市，纽约证交所元旦后 1月4日(周一)复市；"
        "价格沿用 12/31 收盘：道指49520.78(-0.88%) 标普500 7265.61(-0.90%) 纳指24493.17(-0.96%) | "
        "NVDA $134.89 | MSFT $457.09 | QQQ $665.28 | 账户无变动")
snap = {
    "date": "2027-01-01", "total_value": total, "cash": acc['cash'],
    "market_value": mv_total, "invested": mv_total,
    "daily_pnl": 0.0, "total_pnl": acc['total_pnl'],
    "total_pnl_pct": acc['total_pnl_pct'], "return_pct": acc['return_pct'],
    "note": note,
}
snaps = acc['snapshots']
for i, s in enumerate(snaps):
    if s.get('date') == '2027-01-01':
        snaps[i] = snap
        break
else:
    snaps.append(snap)
d['snapshots'] = snaps

acc['market_context'] = {
    "date": "2027-01-01",
    "sp500": 7265.61, "sp500_change_pct": -0.90,
    "nasdaq": 24493.17, "nasdaq_change_pct": -0.96,
    "dow": 49520.78, "dow_change_pct": -0.88,
    "sox_change_pct": -1.6,
    "note": ("🎉 2027/01/01(周五)元旦，纽约证交所休市一天，1月4日(周一)恢复交易；"
             "数据沿用 12/31 收盘：道指49520.78(-0.88%) 标普500 7265.61(-0.90%) 纳指24493.17(-0.96%) 费半约-1.6%｜"
             "NVDA $134.89(-1.30%) MSFT $457.09(-1.10%) QQQ $665.28(-0.65%)｜"
             "2026 封关成绩：标普+6.1%(连续第4年收红) 纳指+5.3% 道指+3%，七巨头-2.3%(NVDA -26.4%垫底/苹果+25.5%领跑)，"
             "能源ETF+40.3%、费半全年约+31%、比特币-44.5%｜节后关注：1/5 ISM、1/6 FOMC纪要余波与12月非农、Q4财报季1/13摩根大通开跑")
}

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('total', total, 'daily', acc['daily_pnl'], 'mv', mv_total, 'prev_total', previous_total, 'ret%', acc['total_pnl_pct'])
for k, v in d['positions'].items():
    print(k, v['cur_price'], v['today_chg_pct'], v['unrealized_pnl'], v['unrealized_pnl_pct'], v['market_value'])
