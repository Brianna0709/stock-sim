import re
h = open('/root/.openclaw/workspace/stock-sim/standalone.html').read()
for pat in [r'最后更新[^<]{0,40}', r'总资产.{0,220}', r'累计收益.{0,220}', r'标普500.{0,150}', r'今日盈亏.{0,120}']:
    print(pat, '=>', re.findall(pat, h)[:2])
