import json

path = "data/portfolio.json"
d = json.load(open(path))

prev = {"QQQ": 634.86, "NVDA": 151.35, "MSFT": 487.20}
newp = {"QQQ": 658.15, "NVDA": 156.79, "MSFT": 475.41}

mv_total = 0.0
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
    mv_total += pos["market_value"]

cash = d["account"]["cash"]
total = round(cash + mv_total, 2)
prev_total = 106013.52
cost_sum = sum(p["cost_basis"] for p in d["positions"].values())

d["account"].update({
    "market_value": round(mv_total, 2),
    "invested": round(mv_total, 2),
    "total_value": total,
    "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": round((total - 100000) / 1000, 3),
    "return_pct": round((total - 100000) / 1000, 3),
    "total_unrealized_pnl": round(mv_total - cost_sum, 2),
    "daily_pnl": round(total - prev_total, 2),
    "last_update": "2026-12-01",
})
d["account"]["market_context"] = {
    "date": "2026-12-01",
    "sp500": 7404.20, "sp500_change_pct": 0.82,
    "nasdaq": 24800.05, "nasdaq_change_pct": 1.31,
    "dow": 50935.33, "dow_change_pct": 0.22,
    "sox_change_pct": 4.0,
    "note": "12/1(周二)收盘：纳指/标普三连涨、道指六连涨；费半+4%；存储/光通信领涨；英伟达+2.78%，微软-2.42%",
}

snap = {
    "date": "2026-12-01",
    "total_value": total,
    "cash": cash,
    "market_value": round(mv_total, 2),
    "invested": round(mv_total, 2),
    "daily_pnl": round(total - prev_total, 2),
    "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": round((total - 100000) / 1000, 3),
    "return_pct": round((total - 100000) / 1000, 3),
    "note": "收盘复盘(12/1周二)：道指50935.33(+0.22% 六连涨) 标普500 7404.20(+0.82% 三连涨) 纳指24800.05(+1.31% 三连涨) | NVDA $156.79(+3.59%) | MSFT $475.41(-2.42%) | QQQ $658.15(+3.67%) | 费半+4%，存储光通信大爆发(Coherent+9%/康宁+8.7%/AMD+8.4%)；英伟达GTC密集发布+拟携伙伴在美生产5000亿美元算力设施，特朗普考虑政府入股传闻，+2.78%；微软因Meta推出299美元Muse Charm便携AI设备、AI入口竞争加剧跌2.42%",
}
d["account"]["snapshots"].append(snap)
d["snapshots"].append(snap)

json.dump(d, open(path, "w"), ensure_ascii=False, indent=2)

for t in newp:
    p = d["positions"][t]
    print(t, p["cur_price"], p["today_chg_pct"], p["unrealized_pnl"], p["unrealized_pnl_pct"], p["market_value"])
print("mv", round(mv_total, 2), "cash", cash, "total", total, "daily", round(total - prev_total, 2), "ret%", round((total - 100000) / 1000, 3))
