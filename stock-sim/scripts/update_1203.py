import json

d = json.load(open('data/portfolio.json'))
prev = {"QQQ": 666.26, "NVDA": 151.72, "MSFT": 476.29}
newp = {"QQQ": 672.09, "NVDA": 150.26, "MSFT": 468.41}
mv = 0.0
for t, p in newp.items():
    pos = d["positions"][t]
    pos["prev_price"] = round(prev[t], 2)
    pos["cur_price"] = round(p, 2)
    pos["today_chg_pct"] = round((p - prev[t]) / prev[t] * 100, 2)
    pos["market_value"] = round(pos["shares"] * p, 2)
    pos["unrealized_pnl"] = round(pos["market_value"] - pos["cost_basis"], 2)
    pos["pnl"] = pos["unrealized_pnl"]
    pos["unrealized_pnl_pct"] = round(pos["unrealized_pnl"] / pos["cost_basis"] * 100, 2)
    pos["pnl_pct"] = pos["unrealized_pnl_pct"]
    mv += pos["market_value"]

cash = d["account"]["cash"]
total = round(cash + mv, 2)
prev_total = 106097.95
cost_sum = sum(p["cost_basis"] for p in d["positions"].values())
d["account"].update({
    "market_value": round(mv, 2), "invested": round(mv, 2), "total_value": total,
    "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": round((total - 100000) / 1000, 3),
    "return_pct": round((total - 100000) / 1000, 3),
    "total_unrealized_pnl": round(mv - cost_sum, 2),
    "daily_pnl": round(total - prev_total, 2),
    "last_update": "2026-12-03",
})
d["account"]["market_context"] = {
    "date": "2026-12-03", "sp500": 7405.98, "sp500_change_pct": 0.06,
    "nasdaq": 24773.0, "nasdaq_change_pct": 0.34,
    "dow": 51154.0, "dow_change_pct": -0.20, "sox_change_pct": 3.4,
    "note": "12/3(周四)收盘：三大指数涨跌不一，道指止步七连涨；费半+3.4%，存储/量子计算/网络安全暴涨，英伟达逆势小跌；微软-1.65%因软件板块被杀（Salesforce指引暴雷）",
}
snap = {
    "date": "2026-12-03", "total_value": total, "cash": cash,
    "market_value": round(mv, 2), "invested": round(mv, 2),
    "daily_pnl": round(total - prev_total, 2), "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": round((total - 100000) / 1000, 3),
    "return_pct": round((total - 100000) / 1000, 3),
    "note": "收盘复盘(12/3周四)：道指51154(-0.20% 七连涨终结) 标普500 7405.98(+0.06%) 纳指24773(+0.34%) | NVDA $150.26(-0.96%) | MSFT $468.41(-1.65%) | QQQ $672.09(+0.87%) | 费半+3.4%存储狂欢(闪迪+11.86%/SK海力士+6.28%/美光+5.42%)，量子计算+网络安全爆发(IonQ+20%/Cloudflare+15%/PANW+14%)；英伟达CEO国会遭质询股价反复最终小跌；Salesforce Q4指引暴雷跌约12%拖累软件股；加密货币概念崩盘(Strategy-17%/Coinbase-11%)；金价+2.65%报3757；布油-2.69%报92.77；美元指数创2025年2月来新高105.06",
}
d["account"]["snapshots"].append(snap)
d["snapshots"].append(snap)
json.dump(d, open('data/portfolio.json', 'w'), ensure_ascii=False, indent=2)
print(total, round(mv, 2), round(total - prev_total, 2), round((total - 100000) / 1000, 3))
