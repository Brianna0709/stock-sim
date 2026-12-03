-- Q1b: 诊断 —— 房客主动消息(from_phx_user_id)为空的占比，按消息方向和月份
SELECT SUBSTR(dt,1,6) AS month,
       is_from_phx_host,
       CASE WHEN from_phx_user_id IS NULL THEN 'null_from' ELSE 'has_from' END AS from_flag,
       CASE WHEN to_phx_user_id IS NULL THEN 'null_to' ELSE 'has_to' END AS to_flag,
       COUNT(1) AS msg_cnt,
       COUNT(DISTINCT session_id) AS sess_cnt
FROM ba_phx.phx_mdw_detail_message_sync
WHERE dt BETWEEN '20250801' AND '20251124'
  AND is_im_block_each_today = 0
GROUP BY SUBSTR(dt,1,6), is_from_phx_host,
       CASE WHEN from_phx_user_id IS NULL THEN 'null_from' ELSE 'has_from' END,
       CASE WHEN to_phx_user_id IS NULL THEN 'null_to' ELSE 'has_to' END
ORDER BY month, is_from_phx_host;
