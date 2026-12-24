WITH cons AS (
  SELECT s.from_user_id AS user_id,
         MAX(CASE WHEN d.reply_type_new = 3 THEN 1 ELSE 0 END) AS has_ics
  FROM ba_phx.phx_mdw_detail_message_session_reply_time_by_daily s
  JOIN ba_phx.phx_dim_message_session d
    ON s.dt = d.dt AND s.session_id = d.session_id
  WHERE s.dt BETWEEN 20261201 AND 20261207
    AND d.is_check_session = 1
  GROUP BY s.from_user_id
),
paid AS (
  SELECT DISTINCT o.user_id
  FROM ba_phx.phx_topic_magic_trade_order o
  JOIN ba_phx.phx_mdw_aggr_trade_message_session_by_daily ts
    ON o.order_id = ts.order_id
  WHERE o.dt BETWEEN 20261201 AND 20261207
    AND o.category <> 2
    AND o.process_code = 'paid'
    AND o.paid_order_status = 1
    AND COALESCE(ts.before_paid_session_id,0) > 0
)
SELECT c.has_ics,
       COUNT(1) AS consult_users,
       SUM(CASE WHEN p.user_id IS NOT NULL THEN 1 ELSE 0 END) AS paid_users
FROM cons c
LEFT JOIN paid p ON c.user_id = p.user_id
GROUP BY c.has_ics
