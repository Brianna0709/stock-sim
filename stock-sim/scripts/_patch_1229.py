import json, re

PPATH = '/root/.openclaw/workspace/stock-sim/data/portfolio.json'
HPATH = '/root/.openclaw/workspace/stock-sim/standalone.html'
p = json.load(open(PPATH))
acc = p['account']

NEWSNOTE = ("📰 12/29收盘：纳指24936.33(-0.61%)、标普500 7393.40(-0.34%)、道指50455.94(-0.05%)，三连涨终结后第二日下跌；"
            "10年期美债收益率升破5.056%(+2bp)压制成长股估值；费半9634.80(-1.94%)领跌，美光/英特尔各跌超2%，"
            "谷歌圣诞节期间两款Gemini模型代码被窃、股价再跌近1%；纳指盘中低点24882尾盘修复；"
            "中国金龙指数-3.78%(MAAS-40%)；年末成交清淡、元旦前观望；等美联储12月纪要")

h = open(HPATH).read()
h = re.sub(r'📰 (?:(?!</div>).)*', NEWSNOTE, h, count=1)
open(HPATH, 'w').write(h)
print('news patched')
