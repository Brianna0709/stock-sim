# Q5：交易 / 订单表关联（ics on/off × 间夜 / GMV / 下单量）

## 结论：未找到可用表 —— 无法完成

## 搜索与验证过程

使用 `dsx table search` / `table inspect` 在 `ba_phx`、mart 层检索关键词 `phx_order`、`order`、`榛果 订单`、`订单 间夜`，候选表与阻断原因如下：

| 表 | 层级/等级 | 关键字段 | 结果 |
|---|---|---|---|
| `ba_phx.phx_topic_trade_order` | topic / **C-4+** | host_id、room_nights、gmv、create_order_dt、paid_order_dt | ❌ 安全屋拦截（SAFE_ROOM_TOKEN_MISSING）；且 gmv/room_nights 字段另有权限拒绝 |
| `ba_phx.phx_mdw_aggr_trade_order_consumption_unit` | 中间层 / C-2 | host_id、consumption_biz_day、order_id、room_night_rank | ❌ 表权限拒绝（TABLE_PERMISSION_DENIED，当前账号 wanglingyun04 无表权限）；且 room_night_rank 是"间夜序号（最后一行为清洁费）"，**不是间夜数** |
| `ba_phx.phx_dim_order_basic_context` | 维表 / C-2 | order_id、host_id、product_id | ⚠️ 可读，但**无日期、无金额、无间夜字段**，无法做时间序列对比 |
| `mart_hoteltopic.topic_ord_order_d_cut` | topic / C-4 | poi_id、datekey、order_amt、pay_amt、order_roomnight_cnt | ⚠️ **无 host_id**（粒度为 poi_id），无法关联 ics 按房东分组 |
| `mart_hoteltopic.topic_ord_order_d` / `topic_ord_order_d_user` / `phx_topic_cross_trade_order` / `phx_mdw_detail_trade_order_payment_unit` | C-4+ | — | ❌ 高敏，需安全屋 Token |
| `app_hotel.app_oshotel_distribution_order_daily` | C-3 | 境外分销 cube | 不适用（境外、非榛果全量） |

## 如需补齐，最短路径

1. 申请 `ba_phx.phx_mdw_aggr_trade_order_consumption_unit` 表权限（C-2，最轻量），可产出「入住日 × host_id」的订单量/入住单元数对比；但间夜/GMV 仍需金额字段，需再申请。
2. 或走安全屋环境执行 `ba_phx.phx_topic_trade_order`（含 host_id + room_nights + gmv + create_order_dt，是唯一字段完美匹配的表）。

## 对结论的影响

本报告的"业务结果"证据以 **会话量/回复量** 为主（Q1–Q4），交易侧仅能做**定性推断**：智能回复直接影响的是「房客消息是否被及时响应」，而响应时效与转化强相关；但当前无法用订单数据直接量化。这一点在 SUMMARY 的"数据限制"中必须明确说明。
