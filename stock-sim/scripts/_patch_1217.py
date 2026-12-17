import re
p='/root/.openclaw/workspace/stock-sim/scripts/build_standalone.py'
s=open(p).read()
old_start=s.find("NEWSNOTE='")
old_end=s.find("\n",old_start)
new="NEWSNOTE='📰 12/17收盘：纳指24420.18(+4.14%)、标普500 7196.60(+3.19%)、道指48973.79(+2.21%)，连续第二日暴力反弹、三大指数年内收益转正；费半+8.6%(两日涨幅2002年来最大)，NVDA +11.75%报137.77(市值+3520亿)、AMD+11%、英特尔+9%、谷歌+5%、微软+4%；触发：Anthropic拟举债170亿美元买英伟达芯片(5000亿合作首单)、美监管批准甲骨文/OpenAI数据中心供气管道、“大空头”Burry平仓看跌期权转多、四巫日空头回补；标普11大板块全线上涨(科技+5.50%/通信+3.81%)；微软Copilot付费席位3800万增速仅15%创最低；QQQ盘后-0.5%、金龙指数+0.34%'"
s=s[:old_start]+new+s[old_end:]
prev_old="""    'QQQ':  {'price': '634.86', 'mv': '16,499.00', 'pnl': '1,499.02', 'pct': '+9.99%', 'chg': '+1.43%'},
    'NVDA': {'price': '151.35', 'mv': '13,017.49', 'pnl': '-1,982.51', 'pct': '-13.22%', 'chg': '+1.37%'},
    'MSFT': {'price': '490.42', 'mv': '26,497.00', 'pnl': '6,497.01', 'pct': '+32.49%', 'chg': '-1.15%'},"""
prev_new="""    'QQQ':  {'price': '657.33', 'mv': '17,082.95', 'pnl': '2,082.97', 'pct': '+13.89%', 'chg': '+2.04%'},
    'NVDA': {'price': '123.28', 'mv': '10,603.21', 'pnl': '-4,396.79', 'pct': '-29.31%', 'chg': '+3.41%'},
    'MSFT': {'price': '422.29', 'mv': '22,815.99', 'pnl': '2,816.00', 'pct': '+14.08%', 'chg': '+0.00%'},"""
assert prev_old in s, 'prev block not found'
s=s.replace(prev_old,prev_new)
open(p,'w').write(s)
print('patched')
