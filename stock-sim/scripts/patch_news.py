import re

P = '/root/.openclaw/workspace/stock-sim/scripts/build_standalone.py'
s = open(P).read()

old = re.search(r"NEWSNOTE='.*?'\n", s, re.S).group(0)
new = "NEWSNOTE='📰 12/11收盘：纳指23587.96(+1.09%)、标普500 7066.17(+0.28%)、道指48993.88(-0.31%)，费城半导体指数+4.24%强反弹；风格极致轮动——能源板块-4.9%创2025年4月来最大跌幅拖累道指，科技/通信服务领涨；博通Q4 AI半导体营收223亿(+245%)、下季指引260亿，美光+7.10%、博通+7.11%领涨；NVDA盘中123.88创年内新低后翻红收+1.39%；甲骨文营收160.6亿不及预期暴跌近11%；本周三大指数全线累跌(道指-3.48%/标普-3.16%/纳指-2.48%)'\n"
s = s.replace(old, new)
open(P, 'w').write(s)
print('patched')
