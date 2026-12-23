import json
p='/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d=json.load(open(p))
acc=d['account']
prices={'QQQ':677.23,'NVDA':140.81,'MSFT':460.21}
prev={'QQQ':669.46,'NVDA':134.92,'MSFT':462.35}
mv_total=0
for k,v in d['positions'].items():
    v['prev_price']=prev[k]
    v['cur_price']=prices[k]
    v['market_value']=round(v['shares']*prices[k],2)
    v['unrealized_pnl']=round(v['market_value']-v['cost_basis'],2)
    v['unrealized_pnl_pct']=round(v['unrealized_pnl']/v['cost_basis']*100,2)
    v['pnl']=v['unrealized_pnl']; v['pnl_pct']=v['unrealized_pnl_pct']
    v['today_chg_pct']=round((prices[k]-prev[k])/prev[k]*100,2)
    mv_total+=v['market_value']
mv_total=round(mv_total,2)
previous_total=acc['total_value']
total=round(acc['cash']+mv_total,2)
cost_basis_total=sum(x['cost_basis'] for x in d['positions'].values())
acc['market_value']=mv_total
acc['invested']=mv_total
acc['total_value']=total
acc['total_unrealized_pnl']=round(total-acc['cash']-cost_basis_total,2)
acc['total_pnl']=round(total-100000,2)
acc['total_pnl_pct']=round((total-100000)/1000,2)
acc['return_pct']=acc['total_pnl_pct']
acc['daily_pnl']=round(total-previous_total,2)
acc['last_update']='2026-12-23'
acc['market_context']={
 "date":"2026-12-23",
 "sp500":7378.44,"sp500_change_pct":0.82,
 "nasdaq":25028.96,"nasdaq_change_pct":1.14,
 "dow":50106.46,"dow_change_pct":0.65,
 "sox_change_pct":1.75,
 "note":"12/23(周三)三大指数全线收涨、11大板块全线上涨：11月核心PCE环比0.2%/同比3.4%符合预期、油价大跌(WTI-3.62%报81.29)、SpaceX被曝2027年采购约2500亿美元英伟达芯片、特朗普对出口管制法案表达保留意见；道指重上5万点(+0.65%)、标普+0.82%、纳指+1.14%、费半+1.75%；NVDA+4.36%领涨七巨头、Anthropic+10.91%、AMD/博通/奈飞涨超2%；特斯拉+0.47%、微软+0.28%、苹果+0.26%、亚马逊+0.15%、谷歌-0.17%、Meta-0.25%；VIX 15.68(-9.63%)；10年美债5.029%；明日平安夜半日市(美东13:00收)、周五圣诞休市"
}
snap={"date":"2026-12-23","total_value":total,"cash":acc['cash'],"market_value":mv_total,"invested":mv_total,
 "daily_pnl":acc['daily_pnl'],"total_pnl":acc['total_pnl'],"total_pnl_pct":acc['total_pnl_pct'],"return_pct":acc['return_pct'],
 "note":"收盘复盘(12/23周三)：道指50106.46(+0.65%) 标普7378.44(+0.82%) 纳指25028.96(+1.14%) 费半+1.75% | NVDA $140.81(+4.36%) | MSFT $460.21(+0.28%) | QQQ $677.23(+1.20%) | SpaceX 2500亿美元订单传闻+核心PCE符合预期+油价大跌3.6%，芯片股全线反弹"}
for i,s in enumerate(acc['snapshots']):
    if s.get('date')=='2026-12-23':
        acc['snapshots'][i]=snap
        break
else:
    acc['snapshots'].append(snap)
d['snapshots']=acc['snapshots']
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('total_value',total,'daily_pnl',acc['daily_pnl'],'mv',mv_total,'prev_total',previous_total,'ret%',acc['total_pnl_pct'])
for k,v in d['positions'].items():
    print(k,v['cur_price'],v['today_chg_pct'],v['unrealized_pnl'],v['unrealized_pnl_pct'],v['market_value'])
