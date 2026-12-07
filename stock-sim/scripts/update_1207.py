import json

d = json.load(open('data/portfolio.json'))
prev = {"QQQ": 655.50, "NVDA": 138.81, "MSFT": 451.30}
newp = {"QQQ": 645.80, "NVDA": 130.87, "MSFT": 452.18}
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
prev_total = 103357.75
cost_sum = sum(p["cost_basis"] for p in d["positions"].values())
ret = round((total - 100000) / 1000, 3)
d["account"].update({
    "market_value": round(mv, 2), "invested": round(mv, 2), "total_value": total,
    "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": ret, "return_pct": ret,
    "total_unrealized_pnl": round(mv - cost_sum, 2),
    "daily_pnl": round(total - prev_total, 2),
    "last_update": "2026-12-07",
})
d["account"]["market_context"] = {
    "date": "2026-12-07", "sp500": 7222.54, "sp500_change_pct": -1.02,
    "nasdaq": 23826.04, "nasdaq_change_pct": -1.49,
    "dow": 50420.61, "dow_change_pct": -0.67, "sox_change_pct": -3.96,
    "note": "12/7(周一)收盘：科技二连跌，英伟达推迟10-Q+披露内控重大缺陷、特斯拉与SpaceX合并谈判终止领跌；Meta+4%、微软/苹果/奈飞涨超1%，资金从AI硬件轮动到软件与防御；VIX升至23.26；周三FOMC加息25bp概率超94%",
}
snap = {
    "date": "2026-12-07", "total_value": total, "cash": cash,
    "market_value": round(mv, 2), "invested": round(mv, 2),
    "daily_pnl": round(total - prev_total, 2), "total_pnl": round(total - 100000, 2),
    "total_pnl_pct": ret, "return_pct": ret,
    "note": "收盘复盘(12/7周一)：道指50420.61(-0.67%) 标普500 7222.54(-1.02%) 纳指23826.04(-1.49%) | NVDA $130.87(-5.72% 四连跌累跌16.3%) | MSFT $452.18(+1.90%) | QQQ $645.80(约-1.48% 估) | 费半-3.96%；英伟达首次20年来迟交10-Q并披露内控重大缺陷，GPU安全漏洞引发监管关注；特斯拉与SpaceX终止合并谈判暴跌10.4%；资金轮动出AI硬件：Meta+4%创10月下旬新高、微软/苹果/奈飞涨超1%；存储链继续崩(闪迪-11.4%/美光-6.7%/SK海力士-5%)；金龙指数+1.15%(携程+6%/拼多多+3%)；WTI-2.2%报81.32、黄金+0.54%报3803.6；VIX 23.26(+7.3%)",
}
d["account"]["snapshots"].append(snap)
d["snapshots"].append(snap)
json.dump(d, open('data/portfolio.json', 'w'), ensure_ascii=False, indent=2)
print(total, round(mv, 2), round(total - prev_total, 2), ret)
for t, p in d["positions"].items():
    print(t, p["cur_price"], p["today_chg_pct"], p["unrealized_pnl_pct"], p["market_value"])
