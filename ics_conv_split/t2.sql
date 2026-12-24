WITH o AS (
  SELECT o.order_id, o.user_id, o.host_id,
         ts.before_paid_session_id,
         ts.before_create_session_id
  FROM ba_phx.phx_topic_magic_trade_order o
  LEFT JOIN ba_phx.phx_mdw_aggr_trade_message_session_by_daily ts
    ON o.order_id = ts.order_id
  WHERE o.dt BETWEEN 20261201 AND 20261207
    AND o.category <> 2
    AND o.process_code = 'paid'
    AND o.paid_order_status = 1
)
SELECT
  CASE WHEN d.reply_type_new = 3 THEN 'ics' WHEN d.reply_type_new = 1 THEN 'manual_other' ELSE 'none_other' END AS session_reply_type,
  COUNT(DISTINCT s.from_user_id) AS consult_users,
  COUNT(DISTINCT cm.user_id) AS paid_users
FROM ba_phx.phx_mdw_detail_message_session_reply_time_by_daily s
JOIN ba_phx.phx_dim_message_session d
  ON s.dt = d.dt AND s.session_id = d.session_id
LEFT JOIN (
  SELECT DISTINCT x.user_id
  FROM o x
  JOIN ba_phx.phx_mdw_detail_message_session_reply_time_by_daily s2
    ON x.before_paid_session_id = s2.session_id AND s2.dt BETWEEN 20261201 AND 20261207
  WHERE COALESCE(x.before_paid_session_id,0) > 0
) cm ON cm.user_id = s.from_user_id
WHERE s.dt BETWEEN 20261201 AND 20261207
  AND d.is_check_session = 1
GROUP BY 1
ORDER BY 1
