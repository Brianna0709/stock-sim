import json
p='/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d=json.load(open(p))
acc=d['account']
prices={'QQQ':692.51,'NVDA':137.77,'MSFT':439.18}
chgs={'QQQ':5.35,'NVDA':11.75,'MSFT':4.00}
prev_mv=acc['invested']
mv=0
for s,pos in d['positions'].items():
    pos['prev_price']=pos['cur_price']
    pos['cur_price']=prices[s]
    pos['market_value']=round(pos['shares']*prices[s],2)
    pos['unrealized_pnl']=round(pos['market_value']-pos['cost_basis'],2)
    pos['pnl']=pos['unrealized_pnl']
    pos['unrealized_pnl_pct']=round(pos['unrealized_pnl']/pos['cost_basis']*100,2)
    pos['pnl_pct']=pos['unrealized_pnl_pct']
    pos['today_chg_pct']=chgs[s]
    mv+=pos['market_value']
mv=round(mv,2)
tv=round(acc['cash']+mv,2)
acc['invested']=mv
acc['market_value']=mv
acc['total_value']=tv
acc['total_unrealized_pnl']=round(sum(x['unrealized_pnl'] for x in d['positions'].values()),2)
acc['daily_pnl']=round(mv-prev_mv,2)
acc['last_update']='2026-12-17'
acc['market_context']={'date':'2026-12-17','sp500':7196.60,'sp500_change_pct':3.19,
 'nasdaq':24420.18,'nasdaq_change_pct':4.14,'dow':48973.79,'dow_change_pct':2.21,
 'sox_change_pct':8.6,
 'note':'12/17(周四)连续第二日暴力反弹、高开高走：纳指+4.14%创年内最大单日涨幅，标普+3.19%、道指+2.21%，三大指数年内收益全部转正；费半+8.6%，两日累计涨幅为2002年以来最大；NVDA +11.75%报137.77(市值+3520亿美元)、AMD+11%、英特尔+9%、谷歌+5%、微软+4%、特斯拉/亚马逊/Meta+3%；触发因素：Anthropic拟举债170亿美元买英伟达芯片(5000亿合作计划首单)、美监管批准甲骨文/OpenAI数据中心供气管道、“大空头”Burry平仓NVDA看跌期权转多、周五四巫日前空头回补；QQQ盘后回落0.5%'}
ret=round((tv-100000)/100000*100,4)
snap={'date':'2026-12-17','total_value':tv,'cash':acc['cash'],'market_value':mv,'invested':mv,
 'daily_pnl':acc['daily_pnl'],'total_pnl':round(tv-100000,2),'total_pnl_pct':ret,'return_pct':ret,
 'note':'收盘复盘(12/17周四)：纳指24420.18(+4.14%)、标普500 7196.60(+3.19%)、道指48973.79(+2.21%)、费半+8.6% | NVDA $137.77(+11.75%) | MSFT $439.18(+4.00% 估算) | QQQ $692.51(+5.35% 估算) | 连续第二日暴力反弹，三大指数年内收益转正；Anthropic拟举债170亿买NVDA芯片+甲骨文数据中心供气获批+Burry空翻多+四巫日空头回补；标普11大板块全线上涨，科技+5.50%/通信+3.81%领涨；QQQ盘后-0.5%'}
d['snapshots'].append(snap)
acc['snapshots'].append(snap)
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('total',tv,'daily',acc['daily_pnl'],'ret',ret,'mv',mv)
for s,x in d['positions'].items():
    print(s,x['cur_price'],x['market_value'],x['unrealized_pnl_pct'],x['today_chg_pct'])
