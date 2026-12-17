import json, os

BASE = '/mnt/openclaw/.openclaw/workspace/stock-sim'
if not os.path.exists(BASE + '/data/portfolio.json'):
    BASE = '/root/.openclaw/workspace/stock-sim'
P = BASE + '/data/portfolio.json'
with open(P) as f:
    d = json.load(f)

acc = d['account']
pos = d['positions']

# 12/9 (Wed) closing prices
prices = {'QQQ': 650.88, 'NVDA': 132.21, 'MSFT': 461.14}
chg = {'QQQ': 0.18, 'NVDA': 1.81, 'MSFT': -3.30}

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
acc['last_update'] = '2026-12-09'

note = ("收盘复盘(12/9周三)：道指50735.17(-0.01%) 标普500 7258.07(+0.01%) 纳指24063.38(+0.16%) | "
        "NVDA $132.21(+1.81% 10-Q按期补交+存储链爆发带动 盘中一度跌1%后直线拉升) | "
        "MSFT $461.14(-3.30% 加息落地+杀估值 微软/特斯拉同跌超4%) | "
        "QQQ $650.88(+0.18%) | 美联储年内第二次加息25bp至4.00%-4.25%，点阵图预示2027年再加息两次，鹰派超预期；"
        "三大指数盘中最大跌1.4%-1.5%、道指一度跌近600点，尾盘V型反转基本收平；"
        "费半+3.1%，美光+11%/SK海力士+4.7%存储链领涨；10Y美债收益率反降10bp至4.92%，2Y升至4.84%曲线走平；"
        "金价V型反转收涨超2%，比特币破5万美元；金龙指数+0.69%(爱奇艺+16.9%)")

snap = {
    'date': '2026-12-09',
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
acc['snapshots'].append(snap)
d['snapshots'].append(snap)

acc['market_context'] = {
    'date': '2026-12-09',
    'sp500': 7258.07, 'sp500_change_pct': 0.01,
    'nasdaq': 24063.38, 'nasdaq_change_pct': 0.16,
    'dow': 50735.17, 'dow_change_pct': -0.01,
    'sox_change_pct': 3.1,
    'note': ('12/9(周三)收盘：美联储加息25bp并释放2027年再加息两次的鹰派信号，三大指数盘中最大跌1.4%-1.5%、道指一度跌近600点，'
             '尾盘V型反转基本收平(标普+0.01%/纳指+0.16%/道指-0.01%)；费半+3.1%，美光+11%、SK海力士+4.7%存储链领涨，'
             'NVDA +1.81%(10-Q按期补交)；微软/特斯拉跌超4%杀估值；10Y美债反降10bp至4.92%、2Y升至4.84%曲线走平；金价收涨超2%')
}

with open(P, 'w') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print('total_value', total_value)
print('mv_total', mv_total)
print('daily_pnl', daily_pnl)
print('total_pnl', total_pnl)
for t in prices:
    print(t, pos[t]['cur_price'], pos[t]['market_value'], pos[t]['pnl_pct'])
