import re
p = '/root/.openclaw/workspace/stock-sim/scripts/build_standalone.py'
s = open(p, encoding='utf-8').read()
new = ("📰 12/8收盘：道指50738.80(+0.63%)、标普500 7257.08(+0.48%)、纳指24026.11(+0.84%)，两连跌后企稳；"
       "风格切换——软件/IT设备接棒(思科+7.95%、IBM+6.31%、CrowdStrike+4.80%)，微软+3.99%领涨大盘股；"
       "半导体掉队(费半-0.69%，美光-1.91%)，NVDA -0.77%五连跌；SpaceX盘中+5.4%后盘后7.98亿股解禁(约1022亿美元)；"
       "FOMC第二日，市场定价加息25bp约95%，决议北京时间12/10 03:00；周三NVDA须补交10-Q成最大变量")
s2, n = re.subn(r"NEWSNOTE='📰 [^']*'", "NEWSNOTE='" + new + "'", s, count=1)
assert n == 1, n
open(p, 'w', encoding='utf-8').write(s2)
print('patched')
