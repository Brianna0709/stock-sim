import re
p = '/mnt/openclaw/.openclaw/workspace/stock-sim/standalone.html'
h = open(p).read()
NEW = ("📰 12/9收盘：道指50735.17(-0.01%)、标普500 7258.07(+0.01%)、纳指24063.38(+0.16%)，"
       "美联储加息25bp并预告2027年再加息两次，三大指数盘中一度跌1.4%-1.5%、道指跌近600点后V型反转收平；"
       "费半+3.1%，美光+11%、SK海力士+4.7%存储链领涨，NVDA +1.81%(10-Q按期补交)；微软/特斯拉跌超4%杀估值；"
       "10Y美债反降10bp至4.92%；金价V型反转收涨超2%，比特币破5万美元")
h2 = re.sub(r'📰 (?:(?!</div>).)*', NEW, h, count=1)
open(p, 'w').write(h2)
print('changed', h2 != h)
