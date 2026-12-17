import json

path = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
p = json.load(open(path))

prices = {'QQQ': 642.39, 'NVDA': 128.28, 'MSFT': 441.50}
prev = {'QQQ': 646.35, 'NVDA': 126.72, 'MSFT': 443.50}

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
p['account']['last_update'] = '2026-12-14'

note = (
    "收盘复盘(12/14周一)：道指48499.55(-1.01% 跌494点) 标普500 6984.58(-1.15% 失守7000) 纳指23308.75(-1.18%) 费半-3%+ | "
    "NVDA $128.28(+1.23% 盘中创年内收盘新低) | MSFT $441.50(-0.45%) | QQQ $642.39(-0.61%) | "
    "标准倒V反转：纳指盘中最高+1.4%后尾盘跳水，日内反转超2.5个百分点；"
    "三大利空：①AI数据中心融资风险(Nscale因融资暂停为Anthropic建数据中心、英伟达10-Q首提AI基建融资风险)；"
    "②金融系统网络攻击担忧(摩根大通-3%/美银/富国-2%)；③美联储加息预期压制；"
    "美银将NVDA目标价从280下调至180；Meta-4.03%、微软-2.66%(Azure多区域服务中断)、苹果-1.77%；"
    "存储逆势强(希捷/西数+3%)；特斯拉+3.84%；盘后甲骨文财报超预期大涨6%"
)

snap = {
    "date": "2026-12-14",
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
    "date": "2026-12-14",
    "sp500": 6984.58,
    "sp500_change_pct": -1.15,
    "nasdaq": 23308.75,
    "nasdaq_change_pct": -1.18,
    "dow": 48499.55,
    "dow_change_pct": -1.01,
    "sox_change_pct": -3.0,
    "note": "12/14(周一)倒V反转：纳指盘中+1.4%尾盘跳水收-1.18%；标普失守7000关口，12月累跌4.4%；金融股(网络攻击担忧)+科技股(AI融资风险)双杀；盘后甲骨文财报超预期+6%",
}

json.dump(p, open(path, 'w'), ensure_ascii=False, indent=2)
print('total', total, 'daily', p['account']['daily_pnl'], 'pct', p['account']['total_pnl_pct'])
for t, pos in p['positions'].items():
    print(t, pos['cur_price'], pos['market_value'], pos['unrealized_pnl'], pos['unrealized_pnl_pct'], pos['today_chg_pct'])
