import json

with open('/root/.openclaw/workspace/stock-sim/data/portfolio.json') as f:
    p = json.load(f)

prices = {"QQQ": 680.84, "NVDA": 141.83, "MSFT": 466.63}
prev = {"QQQ": 677.23, "NVDA": 140.81, "MSFT": 460.21}

mv_total = 0
for t, pos in p['positions'].items():
    cp = prices[t]
    pos['prev_price'] = prev[t]
    pos['cur_price'] = cp
    pos['market_value'] = round(pos['shares'] * cp, 2)
    pos['unrealized_pnl'] = round(pos['market_value'] - pos['cost_basis'], 2)
    pos['unrealized_pnl_pct'] = round(pos['unrealized_pnl'] / pos['cost_basis'] * 100, 2)
    pos['pnl'] = pos['unrealized_pnl']
    pos['pnl_pct'] = pos['unrealized_pnl_pct']
    pos['today_chg_pct'] = round((cp / prev[t] - 1) * 100, 2)
    mv_total += pos['market_value']

mv_total = round(mv_total, 2)
cash = p['account']['cash']
total = round(cash + mv_total, 2)
pnl = round(total - 100000, 2)
pct = round(pnl / 100000 * 100, 2)
prev_total = p['account']['total_value']
daily = round(total - prev_total, 2)

p['account'].update({
    "total_value": total, "invested": mv_total, "market_value": mv_total,
    "total_unrealized_pnl": pnl, "daily_pnl": daily,
    "last_update": "2026-12-24", "total_pnl": pnl,
    "total_pnl_pct": pct, "return_pct": pct,
})

snap = {
    "date": "2026-12-24",
    "total_value": total, "cash": cash, "market_value": mv_total,
    "invested": mv_total, "daily_pnl": daily,
    "total_pnl": pnl, "total_pnl_pct": pct, "return_pct": pct,
    "note": "收盘复盘(12/24周四 平安夜半日市)：道指50539.15(+0.86%) 标普500 7430.93(+0.71%) 纳指25187.15(+0.63%) 费半9743.25(-0.90%) | NVDA $141.83(+0.72%) | MSFT $466.63(+1.40%) | QQQ $680.84(+0.53%) | 中美贸易休战延长六个月至2027/7/10提振情绪，11大板块全线上涨、通信服务领涨；芯片股分歧：特朗普称将签AI芯片出口收紧法案，AMD-1.34%、美光-1.41%、SMH-0.67%，仅NVDA守住涨幅；成交清淡(104亿股vs均量186亿)、VIX降至14.8；圣诞老人行情窗口第一天，12/25休市、12/28复市；本周道指+1.95%/标普+1.78%/纳指+1.2%"
}
p['account']['snapshots'].append(snap)
if 'snapshots' in p:
    p['snapshots'].append(snap)

p['account']['market_context'] = {
    "date": "2026-12-24", "sp500": 7430.93, "sp500_change_pct": 0.71,
    "nasdaq": 25187.15, "nasdaq_change_pct": 0.63,
    "dow": 50539.15, "dow_change_pct": 0.86,
    "sox_change_pct": -0.90,
    "note": "12/24平安夜半日市(美东13:00收)：中美贸易休战再延六个月至2027年7月10日，大型科技股领涨(微软+1.4%、谷歌+1.2%、苹果+0.95%、NVDA+0.7%)；11大板块全红，通信服务领涨；芯片股分化，特朗普称将签署收紧AI芯片出口法案，AMD-1.34%、美光-1.41%、博通小跌，费半-0.90%；成交清淡104亿股(20日均186亿)、VIX 14.8；圣诞老人行情窗口第一天，12/25圣诞休市，12/28复市；周涨幅：道指+1.95%、标普+1.78%、纳指+1.2%"
}

with open('/root/.openclaw/workspace/stock-sim/data/portfolio.json', 'w') as f:
    json.dump(p, f, ensure_ascii=False, indent=2)

print("Total: $%.2f | MV: $%.2f | Daily: %+.2f | Cum: %+.2f (%+.2f%%)" % (total, mv_total, daily, pnl, pct))
for t, pos in p['positions'].items():
    print("%s: $%s | MV $%.2f | PnL %+.2f%% | today %+.2f%%" % (t, pos['cur_price'], pos['market_value'], pos['unrealized_pnl_pct'], pos['today_chg_pct']))
