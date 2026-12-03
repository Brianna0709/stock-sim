-- Q1v2: ics on/off 分组 × 月度（基于「天颗粒度」口径：会话→当日首条房客主动消息的房东→当日 ics 快照）
-- 修正点：去掉跨月 host 级聚合（原版把月内不同天不同 ics 状态合并会放大 AI 消息重复计数）
WITH
base AS (
    SELECT dt, session_id, is_from_phx_host, is_auto_send_by_sys, is_im_block_each_today,
           COALESCE(auto_reply_msg_type, '') AS art, to_phx_user_id, gmt_msg_gen
    FROM ba_phx.phx_mdw_detail_message_sync
    WHERE dt BETWEEN '20250101' AND '20251124'
      AND is_im_block_each_today = 0
      AND is_from_phx_host IN (0,1)
),
session_host AS (
    SELECT dt, session_id, host_id FROM (
        SELECT dt, session_id, to_phx_user_id AS host_id,
               ROW_NUMBER() OVER (PARTITION BY dt, session_id ORDER BY gmt_msg_gen) AS rn
        FROM base WHERE is_from_phx_host = 0 AND is_auto_send_by_sys = 0
    ) t WHERE rn = 1
),
sess_msg AS (
    SELECT dt, session_id,
           MAX(CASE WHEN art = 'IntelligentResponse' THEN 1 ELSE 0 END) AS is_ai_sess,
           COUNT(CASE WHEN is_from_phx_host = 1 THEN 1 END) AS host_msg_cnt,
           COUNT(CASE WHEN is_from_phx_host = 1 AND art = 'IntelligentResponse' THEN 1 END) AS ai_msg_cnt
    FROM base GROUP BY dt, session_id
),
ics_snap AS (
    SELECT host_id, ics_switch, dt FROM (
        SELECT host_id, ics_switch, dt,
               ROW_NUMBER() OVER (PARTITION BY host_id, dt ORDER BY id DESC) AS rn
        FROM ba_phx.phx_base_phx_osv_ics_host_setting_history
        WHERE dt BETWEEN '20250101' AND '20251124'
    ) t WHERE rn = 1
),
sess_day AS (
    SELECT s.dt, s.session_id, s.host_id, COALESCE(i.ics_switch,0) AS ics,
           COALESCE(m.is_ai_sess,0) AS is_ai_sess,
           COALESCE(m.host_msg_cnt,0) AS host_msg_cnt,
           COALESCE(m.ai_msg_cnt,0) AS ai_msg_cnt,
           SUBSTR(s.dt,1,6) AS month
    FROM session_host s
    LEFT JOIN ics_snap i ON s.host_id=i.host_id AND s.dt=i.dt
    LEFT JOIN sess_msg m ON s.session_id=m.session_id AND s.dt=m.dt
)
SELECT month,
       CASE WHEN ics=1 THEN 'on' ELSE 'off' END AS ics_group,
       COUNT(DISTINCT session_id) AS session_cnt,
       COUNT(DISTINCT CASE WHEN is_ai_sess=1 THEN session_id END) AS ai_session_cnt,
       SUM(ai_msg_cnt) AS ai_msg_cnt,
       SUM(host_msg_cnt) AS host_msg_cnt,
       ROUND(COUNT(DISTINCT CASE WHEN is_ai_sess=1 THEN session_id END)*100.0/NULLIF(COUNT(DISTINCT session_id),0),2) AS session_coverage_pct,
       ROUND(SUM(ai_msg_cnt)*100.0/NULLIF(SUM(host_msg_cnt),0),2) AS msg_coverage_pct,
       COUNT(DISTINCT host_id) AS svc_host_cnt
FROM sess_day
GROUP BY month, ics
ORDER BY month, ics_group;
