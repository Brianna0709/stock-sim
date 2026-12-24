import json
p='/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d=json.load(open(p))
acc=d['account']
# 12/22 收盘价：NVDA -4.6%(标普下调评级AA->AA- + 芯片出口管制法案) ；QQQ 按纳指100 -1.08% 估算 -1.0%；MSFT 按"Meta/微软涨超1%" 估 +0.78%
prices={'QQQ':669.46,'NVDA':134.92,'MSFT':462.35}
prev={'QQQ':676.22,'NVDA':141.43,'MSFT':458.76}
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
acc['last_update']='2026-12-22'
acc['market_context']={
 "date":"2026-12-22",
 "sp500":7318.07,"sp500_change_pct":-0.42,
 "nasdaq":24745.98,"nasdaq_change_pct":-1.08,
 "dow":49781.23,"dow_change_pct":-0.04,
 "sox_change_pct":-4.57,
 "note":"12/22(周二)芯片股集体重挫终结四连涨：众议院331-0通过AI芯片出口管制法案送签、标普将NVDA评级AA下调至AA-；道指-0.04%、纳指-1.08%、费半-4.57%；Meta/微软涨超1%、谷歌小涨、苹果微跌；能源逆势(布油91美元上方，RRC+4.59%/EQT+4.42%)；消费者信心指数不及预期；10年美债重回5%上方；圣诞短周：周四平安夜1点提前收盘、周五休市；周三PCE"
}
snap={"date":"2026-12-22","total_value":total,"cash":acc['cash'],"market_value":mv_total,"invested":mv_total,
 "daily_pnl":acc['daily_pnl'],"total_pnl":acc['total_pnl'],"total_pnl_pct":acc['total_pnl_pct'],"return_pct":acc['return_pct'],
 "note":"收盘复盘(12/22周二)：道指49781.23(-0.04%) 标普7318.07(-0.42%) 纳指24745.98(-1.08%) 费半-4.57% | NVDA $134.92(-4.60%) | MSFT $462.35(+0.78% 估算) | QQQ $669.46(-1.00% 估算) | 芯片出口管制法案331-0通过+标普下调NVDA评级至AA-，四连涨终结"}
for i,s in enumerate(acc['snapshots']):
    if s.get('date')=='2026-12-22':
        acc['snapshots'][i]=snap
        break
else:
    acc['snapshots'].append(snap)
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('total_value',total,'daily_pnl',acc['daily_pnl'],'mv',mv_total,'prev_total',previous_total,'ret%',acc['total_pnl_pct'])
for k,v in d['positions'].items():
    print(k,v['cur_price'],v['today_chg_pct'],v['unrealized_pnl'],v['unrealized_pnl_pct'],v['market_value'])
