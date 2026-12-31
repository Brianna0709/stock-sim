import json

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d = json.load(open(P))
acc = d['account']

# 2026-12-31 收盘价（来源：智通财经/财联社/汤森路透）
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
cost_basis_total = sum(x['cost_basis'] for x in d['positions'].values())

acc['market_value'] = mv_total
acc['invested'] = mv_total
acc['total_value'] = total
acc['total_unrealized_pnl'] = round(total - acc['cash'] - cost_basis_total, 2)
acc['total_pnl'] = round(total - 100000, 2)
acc['total_pnl_pct'] = round((total - 100000) / 1000, 2)
acc['return_pct'] = acc['total_pnl_pct']
acc['daily_pnl'] = round(total - previous_total, 2)
acc['last_update'] = '2026-12-31'

acc['market_context'] = {
    "date": "2026-12-31",
    "sp500": 7265.61, "sp500_change_pct": -0.90,
    "nasdaq": 24493.17, "nasdaq_change_pct": -0.96,
    "dow": 49520.78, "dow_change_pct": -0.88,
    "sox_change_pct": -1.6,
    "note": ("12/31(周四)2026封关日四连跌：道指49520.78(-0.88%) 标普500 7265.61(-0.90%) 纳指24493.17(-0.96%)｜"
             "NVDA $134.89(-1.30%) MSFT $457.09(-1.10%) QQQ $665.28(-0.65%)｜"
             "特朗普考虑对伊朗新一轮大规模军事打击→WTI+5.6%报80.7、布油+6.9%报90.17，10年美债升至10月14日来最高，"
             "利率期货押注上半年可能加息三次；AI资本开支回报疑虑未消，费半Q4跌约27%；"
             "特斯拉+0.6%、SpaceX+0.9%逆势；全年：标普+6.1%(连续第4年收红) 纳指+5.3% 道指+3% 罗素2000+5.4%，"
             "七巨头指数全年-2.3%(NVDA -26.4%垫底、苹果+25.5%领跑)，能源ETF全年+40.3%，比特币-44.5%")
}

snap = {
    "date": "2026-12-31", "total_value": total, "cash": acc['cash'],
    "market_value": mv_total, "invested": mv_total,
    "daily_pnl": acc['daily_pnl'], "total_pnl": acc['total_pnl'],
    "total_pnl_pct": acc['total_pnl_pct'], "return_pct": acc['return_pct'],
    "note": ("收盘复盘(12/31周四·2026封关日)：道指49520.78(-0.88%) 标普500 7265.61(-0.90%) 纳指24493.17(-0.96%)｜"
             "NVDA $134.89(-1.30%) | MSFT $457.09(-1.10%) | QQQ $665.28(-0.65%)｜"
             "特朗普考虑打击伊朗→油价飙6-7%、10年美债升至10月来最高，四连跌收官；全年标普+6.1%/纳指+5.3%/道指+3%，"
             "七巨头-2.3%、NVDA全年-26.4%、能源ETF+40.3%")
}
for i, s in enumerate(acc['snapshots']):
    if s.get('date') == '2026-12-31':
        acc['snapshots'][i] = snap
        break
else:
    acc['snapshots'].append(snap)
d['snapshots'] = acc['snapshots']

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=2)
print('total_value', total, 'daily_pnl', acc['daily_pnl'], 'mv', mv_total,
      'prev_total', previous_total, 'ret%', acc['total_pnl_pct'])
for k, v in d['positions'].items():
    print(k, v['cur_price'], v['today_chg_pct'], v['unrealized_pnl'], v['unrealized_pnl_pct'], v['market_value'])
