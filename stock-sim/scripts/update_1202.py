import json

path = "data/portfolio.json"
d = json.load(open(path))

prev = {"QQQ": 658.15, "NVDA": 156.79, "MSFT": 475.41}
newp = {"QQQ": 666.26, "NVDA": 151.72, "MSFT": 476.29}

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
prev_total = 106275.70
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
    "last_update": "2026-12-02",
})
d["account"]["market_context"] = {
    "date": "2026-12-02",
    "sp500": 7401.26, "sp500_change_pct": -0.04,
    "nasdaq": 24689.01, "nasdaq_change_pct": -0.45,
    "dow": 51257.32, "dow_change_pct": 0.63,
    "sox_change_pct": -2.59,
    "note": "12/2(周三)收盘：道指七连涨创新高，资金从科技轮动至医疗/金融价值股；费半-2.59%；英伟达-3%，存储股全线回调；微软逆势+0.23%",
}

snap = {
    "date": "2026-12-02",
    "total_value": total,
    "cash": cash,
    "market_value": round(mv_total, 2),
    "invested": round(mv_total, 2),
    "daily_pnl": round(total - prev_total, 2),
    "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": round((total - 100000) / 1000, 3),
    "return_pct": round((total - 100000) / 1000, 3),
    "note": "收盘复盘(12/2周三)：道指51257.32(+0.63% 七连涨，2025年5月来最长) 标普500 7401.26(-0.04%) 纳指24689.01(-0.45%) | NVDA $151.72(-3.23%) | MSFT $476.29(+0.23%) | QQQ $666.26(-0.57%) | 科技杀估值、价值接力：费半-2.59%，存储股集体下跌(西数-4.16%/闪迪-4.05%/希捷-2.74%)，英伟达国会听证持续承压；医疗金融走强(安进+3.38%/联合健康+2.47%/Visa+2%)；谷歌-2.78%；ADP就业+7.6万不及预期8万；VIX约24；市场聚焦周五11月非农与12/8-9 FOMC",
}
d["account"]["snapshots"].append(snap)
d["snapshots"].append(snap)

json.dump(d, open(path, "w"), ensure_ascii=False, indent=2)

for t in ["QQQ", "NVDA", "MSFT"]:
    p = d["positions"][t]
    print(t, p["cur_price"], "mv=", p["market_value"], "pnl%=", p["unrealized_pnl_pct"], "day=", p["today_chg_pct"])
print("TOTAL", total, "DAILY", round(total - prev_total, 2), "PNL", round(total - 100000, 2), "PNLPCT", round((total - 100000) / 1000, 3))
