import json
p='/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d=json.load(open(p))
acc=d['account']
prices={'QQQ':657.33,'NVDA':123.28,'MSFT':422.29}
chgs={'QQQ':2.04,'NVDA':3.41,'MSFT':0.0}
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
acc['last_update']='2026-12-16'
acc['market_context']={'date':'2026-12-16','sp500':6974.08,'sp500_change_pct':1.17,
 'nasdaq':23448.49,'nasdaq_change_pct':1.48,'dow':47916.42,'dow_change_pct':0.43,
 'sox_change_pct':5.99,
 'note':'12/16(周三)芯片股报复性反弹：费半+5.99%创三周最大涨幅，存储/光通信领涨(闪迪+11.87%、Ciena+13%、美光+7.87%、AMD+9.30%)；NVDA终结连跌+3.41%报123.28；微软收平422.29；AI云概念续涨(CoreWeave+14%)；标普500等权指数逆势-1.36%，涨势极度集中'}
ret=round((tv-100000)/100000*100,4)
snap={'date':'2026-12-16','total_value':tv,'cash':acc['cash'],'market_value':mv,'invested':mv,
 'daily_pnl':acc['daily_pnl'],'total_pnl':round(tv-100000,2),'total_pnl_pct':ret,'return_pct':ret,
 'note':'收盘复盘(12/16周三)：道指47916.42(+0.43%) 标普500 6974.08(+1.17%) 纳指23448.49(+1.48%) 纳指100 26252.68(+2.04%) 费半+5.99% | NVDA $123.28(+3.41% 年内新低118.25后V型反转) | MSFT $422.29(0.00% 收平) | QQQ $657.33(+2.04% 估算) | 芯片股报复性反弹，存储光通信大爆发(闪迪+11.87%/Ciena+13%/希捷+11%/美光+7.87%/AMD+9.30%/SK海力士+9.27%)；博通上调2027财年AI营收展望；AI云CoreWeave+14%/Cerebras+17%；标普500等权-1.36%，涨势极度集中于AI硬件；VIX 23.75(-6.5%)；12月制造业活动逾一年半首次萎缩；WTI+2.97%报78.34、布油+3.62%报86.18；金龙指数-0.55%'}
d['snapshots'].append(snap)
acc['snapshots'].append(snap)
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('total',tv,'daily',acc['daily_pnl'],'ret',ret,'mv',mv)
for s,x in d['positions'].items():
    print(s,x['cur_price'],x['market_value'],x['unrealized_pnl_pct'],x['today_chg_pct'])
