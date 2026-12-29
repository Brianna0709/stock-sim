import json

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
with open(P) as f:
    p = json.load(f)

prices = {"QQQ": 674.72, "NVDA": 140.11, "MSFT": 461.84}
prev = {"QQQ": 675.57, "NVDA": 140.18, "MSFT": 464.59}

mv_total = 0.0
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
    "last_update": "2026-12-29", "total_pnl": pnl,
    "total_pnl_pct": pct, "return_pct": pct,
})

note = ("收盘复盘(12/29周二)：道指50455.94(-0.05%) 标普500 7393.40(-0.34%) 纳指24936.33(-0.61%) 费半9634.80(-1.94%) | "
        "NVDA $140.11(-1.23%) | MSFT $461.84(-0.41%) | QQQ $674.72(-0.58%) | "
        "三大指数二连跌、科技股领跌，10年期美债收益率升破5.056%(+2bp)压制成长股估值；费半-1.94%领跌，美光/英特尔各跌超2%，"
        "谷歌因圣诞节期间Gemini两款模型代码被窃跌近1%；金龙指数-3.78%(MAAS-40%)；成交清淡、元旦假期前观望；"
        "市场等待美联储12月会议纪要")
snap = {
    "date": "2026-12-29", "total_value": total, "cash": cash,
    "market_value": mv_total, "invested": mv_total, "daily_pnl": daily,
    "total_pnl": pnl, "total_pnl_pct": pct, "return_pct": pct, "note": note,
}
p['account']['snapshots'].append(snap)
p['snapshots'].append(snap)

p['account']['market_context'] = {
    "date": "2026-12-29", "sp500": 7393.40, "sp500_change_pct": -0.34,
    "nasdaq": 24936.33, "nasdaq_change_pct": -0.61,
    "dow": 50455.94, "dow_change_pct": -0.05,
    "sox_change_pct": -1.94,
    "note": ("12/29(周二)美股二连跌：道指50455.94(-0.05%) 标普500 7393.40(-0.34%) 纳指24936.33(-0.61%) 费半9634.80(-1.94%)｜"
             "NVDA $140.11(-1.23%) MSFT $461.84(-0.41%) QQQ $674.72(-0.58%)｜10年期美债收益率升破5.056%创阶段新高，长端利率上行杀成长股估值；"
             "谷歌圣诞节期间两款Gemini模型代码被窃、股价再跌近1%；美光英特尔跌超2%、费半领跌；纳指盘中低点24882尾盘修复；"
             "纳斯达克中国金龙指数-3.78%(MAAS-40.19%、B站-5.37%)；年末成交清淡，元旦假期前资金观望；等待美联储12月会议纪要"),
}

with open(P, 'w') as f:
    json.dump(p, f, ensure_ascii=False, indent=2)

print("Total: $%.2f | MV: $%.2f | Daily: %+.2f | Cum: %+.2f (%+.2f%%)" % (total, mv_total, daily, pnl, pct))
for t, pos in p['positions'].items():
    print("%s: $%s | MV $%.2f | PnL %+.2f%% | today %+.2f%%" % (t, pos['cur_price'], pos['market_value'], pos['unrealized_pnl_pct'], pos['today_chg_pct']))
