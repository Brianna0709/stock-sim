import json
p='/root/.openclaw/workspace/stock-sim/data/portfolio.json'
d=json.load(open(p))
acc=d['account']
prices={'QQQ':676.22,'NVDA':141.43,'MSFT':458.76}
prev={'QQQ':737.55,'NVDA':139.38,'MSFT':452.15}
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
acc['last_update']='2026-12-21'
acc['market_context']={
 "date":"2026-12-21",
 "sp500":7349.16,"sp500_change_pct":0.66,
 "nasdaq":25017.28,"nasdaq_change_pct":0.52,
 "dow":49799.83,"dow_change_pct":0.45,
 "sox_change_pct":-0.67,
 "note":"12/21(周一)三大指数四连涨：标普+0.66% 四连涨为10月初以来最长、距历史高点约6%；纳指+0.52%；道指+0.45%；费半-0.67%逆势回调；Alphabet+3%、博通+2.42%、微软+1.46%、Meta/亚马逊/苹果涨超1%；纳指100年度调样生效，Anthropic(ANT)首日纳入即跌超7%，因限制Claude预训练研究遭业内抵制(英伟达官方账号质疑、马斯克认同)；半导体分化：AMAT/LRCX跌超3%；纳指中国金龙-0.12%；1月加息25bp概率85%；周四平安夜提前1点收盘、周五圣诞休市"
}
snap={"date":"2026-12-21","total_value":total,"cash":acc['cash'],"market_value":mv_total,"invested":mv_total,
 "daily_pnl":acc['daily_pnl'],"total_pnl":acc['total_pnl'],"total_pnl_pct":acc['total_pnl_pct'],"return_pct":acc['return_pct'],
 "note":"收盘复盘(12/21周一)：道指49799.83(+0.45%) 标普7349.16(+0.66%) 纳指25017.28(+0.52%) 费半-0.67% | NVDA $141.43(+1.47%) | MSFT $458.76(+1.46%) | QQQ $676.22(+1.67%) | 四连涨，纳指100调样生效Anthropic首日-7%"}
for i,s in enumerate(acc['snapshots']):
    if s.get('date')=='2026-12-21':
        acc['snapshots'][i]=snap
        break
else:
    acc['snapshots'].append(snap)
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('total_value',total,'daily_pnl',acc['daily_pnl'],'mv',mv_total,'prev_total',previous_total)
for k,v in d['positions'].items():
    print(k,v['cur_price'],v['today_chg_pct'],v['unrealized_pnl'],v['unrealized_pnl_pct'],v['market_value'])
