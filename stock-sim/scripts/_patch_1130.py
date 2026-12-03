import re
p = '/mnt/openclaw/.openclaw/workspace/stock-sim/scripts/build_standalone.py'
s = open(p).read()
old_prev = """    'QQQ':  {'price': '625.90', 'mv': '16,266.14', 'pnl': '1,266.16', 'pct': '+8.44%', 'chg': '+0.00%'},
    'NVDA': {'price': '149.30', 'mv': '12,841.17', 'pnl': '-2,158.83', 'pct': '-14.39%', 'chg': '+0.00%'},
    'MSFT': {'price': '496.13', 'mv': '26,805.51', 'pnl': '6,805.52', 'pct': '+34.03%', 'chg': '+0.00%'},"""
new_prev = """    'QQQ':  {'price': '634.86', 'mv': '16,499.00', 'pnl': '1,499.02', 'pct': '+9.99%', 'chg': '+1.43%'},
    'NVDA': {'price': '151.35', 'mv': '13,017.49', 'pnl': '-1,982.51', 'pct': '-13.22%', 'chg': '+1.37%'},
    'MSFT': {'price': '490.42', 'mv': '26,497.00', 'pnl': '6,497.01', 'pct': '+32.49%', 'chg': '-1.15%'},"""
assert old_prev in s
s = s.replace(old_prev, new_prev)

NEW = ("📰 11/30收盘：纳指+1.45%、标普+0.65%、道指+0.10%；费半+2.74%，存储/光通信全线大涨；"
       "谷歌+7.35%领涨七巨头，特斯拉+3.43%(传特斯拉与SpaceX全股票合并)，微软-1.15%失守500；"
       "NVDA+1.37%但11月累跌超25%；本周五11月非农(预期+8.5万)、12/9 FOMC为最大变量")
s = re.sub(r"NEWSNOTE='[^\n]*'", "NEWSNOTE='" + NEW + "'", s, count=1)
assert NEW in s
open(p, 'w').write(s)
print('patched ok')
