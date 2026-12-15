import json
p='/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d=json.load(open(p))
acc=d['account']
prices={'QQQ':627.25,'NVDA':119.37,'MSFT':422.58}
chgs={'QQQ':-0.72,'NVDA':-3.56,'MSFT':-1.38}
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
acc['total_value']=tv
acc['total_unrealized_pnl']=round(sum(x['unrealized_pnl'] for x in d['positions'].values()),2)
acc['daily_pnl']=round(mv-prev_mv,2)
acc['last_update']='2026-12-15'
acc['market_context']={'date':'2026-12-15','sp500':6893.46,'sp500_change_pct':-1.30,
 'nasdaq':23106.43,'nasdaq_change_pct':-0.87,'dow':47713.51,'dow_change_pct':-1.62,
 'sox_change_pct':-1.0,
 'note':'12/15(周二)高开低走三连阴：纳指/道指年内转跌；NVDA -3.56%较10月高点腰斩、市值蒸发2.9万亿；甲骨文+近10%(云基建营收+150%)、Anthropic创收盘新高；能源/零售双杀拖累道指'}
ret=round((tv-100000)/100000*100,4)
snap={'date':'2026-12-15','total_value':tv,'cash':acc['cash'],'market_value':mv,'invested':mv,
 'daily_pnl':acc['daily_pnl'],'total_pnl':round(tv-100000,2),'total_pnl_pct':ret,'return_pct':ret,
 'note':'收盘复盘(12/15周二)：道指47713.51(-1.62% 跌786点) 标普500 6893.46(-1.30%) 纳指23106.43(-0.87%) 纳指/道指年内转跌 | NVDA $119.37(-3.56% 较10月高点腰斩，市值蒸发2.9万亿) | MSFT $422.58(-1.38%) | QQQ $627.25(-0.72%) | 高开低走三连阴(纳指盘中曾涨近1%)；PPI同比5.7%低于预期未能救市；甲骨文+近10%(云基建营收+150%)、Anthropic创收盘新高；能源/零售双杀拖累道指；特斯拉+1.0%逆势；金龙指数-1.20%；周五巨型四巫日7.7万亿期权到期+纳指100年度调仓'}
d['snapshots'].append(snap)
acc['snapshots'].append(snap)
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('total',tv,'daily',acc['daily_pnl'],'ret',ret,'mv',mv)
for s,x in d['positions'].items():
    print(s,x['cur_price'],x['market_value'],x['unrealized_pnl_pct'],x['today_chg_pct'])
