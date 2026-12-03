-- Q4: 大盘规模（月度）
WITH
base AS (
    SELECT dt, session_id, is_from_phx_host, is_auto_send_by_sys, is_im_block_each_today,
           COALESCE(auto_reply_msg_type, '') AS art,
           to_phx_user_id, product_id, gmt_msg_gen
    FROM ba_phx.phx_mdw_detail_message_sync
    WHERE dt BETWEEN '20250101' AND '20251124'
      AND is_im_block_each_today = 0
),
session_host AS (
    SELECT dt, session_id, host_id
    FROM (
        SELECT dt, session_id, to_phx_user_id AS host_id,
               ROW_NUMBER() OVER (PARTITION BY dt, session_id ORDER BY gmt_msg_gen) AS rn
        FROM base
        WHERE is_from_phx_host = 0 AND is_auto_send_by_sys = 0
    ) t WHERE rn = 1
),
s_month AS (
    SELECT SUBSTR(dt, 1, 6) AS month,
           COUNT(DISTINCT session_id) AS total_session,
           COUNT(DISTINCT host_id) AS host_cnt
    FROM session_host
    GROUP BY SUBSTR(dt, 1, 6)
),
ai_sess AS (
    SELECT SUBSTR(dt, 1, 6) AS month, COUNT(DISTINCT session_id) AS ai_session_cnt
    FROM base WHERE art = 'IntelligentResponse'
    GROUP BY SUBSTR(dt, 1, 6)
),
ai_msg AS (
    SELECT SUBSTR(dt, 1, 6) AS month, COUNT(1) AS ai_msg_cnt
    FROM base WHERE is_from_phx_host = 1 AND art = 'IntelligentResponse'
    GROUP BY SUBSTR(dt, 1, 6)
),
prod AS (
    SELECT SUBSTR(dt, 1, 6) AS month, COUNT(DISTINCT product_id) AS product_cnt
    FROM base WHERE product_id IS NOT NULL AND product_id > 0
    GROUP BY SUBSTR(dt, 1, 6)
)
SELECT s.month, s.total_session, s.host_cnt,
       p.product_cnt,
       COALESCE(a.ai_session_cnt, 0) AS ai_session_cnt,
       ROUND(COALESCE(a.ai_session_cnt, 0) * 100.0 / NULLIF(s.total_session, 0), 2) AS session_coverage_pct,
       COALESCE(m.ai_msg_cnt, 0) AS ai_msg_cnt
FROM s_month s
LEFT JOIN ai_sess a ON s.month = a.month
LEFT JOIN ai_msg m ON s.month = m.month
LEFT JOIN prod p ON s.month = p.month
ORDER BY s.month;
