import re
P='/root/.openclaw/workspace/stock-sim/standalone.html'
h=open(P).read()
NOTE='📰 12/7收盘：道指-0.67%、标普-1.02%、纳指-1.49%；英伟达推迟10-Q+披露内控重大缺陷跌5.72%(四连跌累跌16.3%)，特斯拉与SpaceX合并谈判终止暴跌10.4%；资金轮动出AI硬件：Meta+4%创10月下旬新高，微软/苹果/奈飞涨超1%；存储链继续崩(闪迪-11.4%/美光-6.7%)；金龙指数+1.15%；VIX 23.26；周三FOMC加息25bp概率94%'
h2,n=re.subn(r'📰 [^<]*', NOTE, h, count=1)
open(P,'w').write(h2)
print('replaced',n)
print(re.search(r'<div class="text-sm text-gray-400">标普500.*?</div>', h2, re.S).group(0)[:200].replace('\n',' '))
