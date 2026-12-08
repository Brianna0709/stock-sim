import json, datetime

P = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
with open(P) as f:
    d = json.load(f)

acc = d['account']
pos = d['positions']

# 12/8 (Tue) closing prices
prices = {'QQQ': 649.73, 'NVDA': 129.86, 'MSFT': 476.88}
chg = {'QQQ': 0.86, 'NVDA': -0.77, 'MSFT': 3.99}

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
acc['last_update'] = '2026-12-08'

note = ("收盘复盘(12/8周二)：道指50738.80(+0.63%) 标普500 7257.08(+0.48%) 纳指24026.11(+0.84%) | "
        "MSFT $476.88(+3.99% 成交额第5 总裁推动AI安全立法+Tigress目标价上调至710+机构增持) | "
        "NVDA $129.86(-0.77% 五连跌 周三10-Q补交截止+黄仁勋周四国会闭门听证+股东诉讼) | "
        "QQQ $649.73(+0.86%) | 风格切换明显：企业软件/IT设备领涨(思科+7.95%/IBM+6.31%/CrowdStrike+4.8%)，"
        "费半-0.69%(美光-1.91% 伯恩斯坦下调存储目标价称NAND 6个月内见顶)；"
        "SpaceX盘中+5.4%后盘后7.98亿股解禁(约1022亿美元)；FOMC第二日，市场定价加息25bp概率约95%，决议北京时间12/10凌晨3点")

snap = {
    'date': '2026-12-08',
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
    'date': '2026-12-08',
    'sp500': 7257.08, 'sp500_change_pct': 0.48,
    'nasdaq': 24026.11, 'nasdaq_change_pct': 0.84,
    'dow': 50738.80, 'dow_change_pct': 0.63,
    'sox_change_pct': -0.69,
    'note': ('12/8(周二)收盘：两连跌后企稳反弹，纳指领涨+0.84%；软件/IT设备成新主线(思科+7.95%/IBM+6.31%/CrowdStrike+4.8%)，'
             '微软+3.99%领涨大盘股；半导体未能跟涨(费半-0.69%，英伟达五连跌)；'
             'FOMC第二日，市场定价加息25bp概率约95%，决议北京时间12/10 03:00')
}

with open(P, 'w') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print('total_value', total_value, 'mv', mv_total, 'daily', daily_pnl, 'pnl', total_pnl, total_pnl_pct)
for t in prices:
    print(t, pos[t]['cur_price'], pos[t]['market_value'], pos[t]['pnl_pct'])
