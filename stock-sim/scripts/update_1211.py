import json

path = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
p = json.load(open(path))

prices = {'QQQ': 646.35, 'NVDA': 126.72, 'MSFT': 443.50}
prev = {'QQQ': 631.18, 'NVDA': 124.98, 'MSFT': 444.72}

mv_total = 0
for t, pos in p['positions'].items():
    cur = prices[t]
    mv = round(pos['shares'] * cur, 2)
    pos['prev_price'] = prev[t]
    pos['cur_price'] = cur
    pos['market_value'] = mv
    pos['unrealized_pnl'] = round(mv - pos['cost_basis'], 2)
    pos['pnl'] = pos['unrealized_pnl']
    pos['unrealized_pnl_pct'] = round(pos['unrealized_pnl'] / pos['cost_basis'] * 100, 2)
    pos['pnl_pct'] = pos['unrealized_pnl_pct']
    pos['today_chg_pct'] = round((cur - prev[t]) / prev[t] * 100, 2)
    mv_total += mv

cash = p['account']['cash']
total = round(cash + mv_total, 2)
prev_total = p['account']['total_value']

p['account']['market_value'] = round(mv_total, 2)
p['account']['invested'] = round(mv_total, 2)
p['account']['total_value'] = total
p['account']['daily_pnl'] = round(total - prev_total, 2)
p['account']['total_unrealized_pnl'] = round(total - 100000, 2)
p['account']['total_pnl'] = p['account']['total_unrealized_pnl']
p['account']['total_pnl_pct'] = round((total / 100000 - 1) * 100, 3)
p['account']['return_pct'] = p['account']['total_pnl_pct']
p['account']['last_update'] = '2026-12-11'

note = (
    "收盘复盘(12/11周五)：道指48993.88(-0.31%) 标普500 7066.17(+0.28%) 纳指23587.96(+1.09%) 费半+4.24% | "
    "NVDA $126.72(+1.39%) | MSFT $443.50(-0.27%) | QQQ $646.35(按纳指100约+1.2%估算) | "
    "英伟达盘中最低123.88创年内新低后翻红；博通第四财季AI半导体营收223亿(+245%)且下季指引260亿盘后强劲，"
    "美光+7.10%、博通+7.11%领涨芯片股；Meta+5%+、Anthropic+4%、SpaceX/奈飞+3%；甲骨文财报营收160.6亿不及预期暴跌近11%压制科技估值；"
    "标普能源指数-4.9%创2025年4月以来最大跌幅(WTI 81.38)，拖累道指收跌；本周累跌：道指-3.48%/标普-3.16%/纳指-2.48%；"
    "FOMC已降息25bp至3.5%-3.75%并暗示放缓；戴尔-9%(两日-15%)、游戏驿站-17%；现货黄金上涨、白银创历史新高"
)

snap = {
    "date": "2026-12-11",
    "total_value": total,
    "cash": cash,
    "market_value": round(mv_total, 2),
    "invested": round(mv_total, 2),
    "daily_pnl": p['account']['daily_pnl'],
    "total_pnl": p['account']['total_pnl'],
    "total_pnl_pct": p['account']['total_pnl_pct'],
    "return_pct": p['account']['total_pnl_pct'],
    "note": note,
}
p['account']['snapshots'].append(snap)
p['snapshots'] = p['account']['snapshots']
p['account']['market_context'] = {
    "date": "2026-12-11",
    "sp500": 7066.17,
    "sp500_change_pct": 0.28,
    "nasdaq": 23587.96,
    "nasdaq_change_pct": 1.09,
    "dow": 48993.88,
    "dow_change_pct": -0.31,
    "sox_change_pct": 4.24,
    "note": "12/11(周五)风格大轮动：纳指+1.09%领涨、费半+4.24%强反弹；道指-0.31%受能源板块-4.9%拖累；甲骨文财报不及预期暴跌11%压制科技估值；本周三大指数全线累跌",
}

json.dump(p, open(path, 'w'), ensure_ascii=False, indent=2)
print('total', total, 'daily', p['account']['daily_pnl'], 'pct', p['account']['total_pnl_pct'])
for t, pos in p['positions'].items():
    print(t, pos['cur_price'], pos['market_value'], pos['unrealized_pnl'], pos['unrealized_pnl_pct'], pos['today_chg_pct'])
