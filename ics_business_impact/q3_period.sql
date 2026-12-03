-- Q3: 三段区间（A: 2025-01-01~04-30 / B: 05-01~08-31 / C: 09-01~11-24）× ics on/off
-- 输出：会话覆盖率、消息覆盖率、AI消息数、房东消息总数、覆盖房东数、覆盖房源数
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
sess_flag AS (
    SELECT dt, session_id,
           MAX(CASE WHEN art = 'IntelligentResponse' THEN 1 ELSE 0 END) AS is_ai_sess
    FROM base GROUP BY dt, session_id
),
ics_snap AS (
    SELECT host_id, ics_switch, dt
    FROM (
        SELECT host_id, ics_switch, dt,
               ROW_NUMBER() OVER (PARTITION BY host_id, dt ORDER BY id DESC) AS rn
        FROM ba_phx.phx_base_phx_osv_ics_host_setting_history
        WHERE dt BETWEEN '20250101' AND '20251124'
    ) t WHERE rn = 1
),
sess AS (
    SELECT s.dt, s.session_id, s.host_id, COALESCE(i.ics_switch, 0) AS ics,
           COALESCE(f.is_ai_sess, 0) AS is_ai_sess,
           CASE WHEN s.dt <= '20250430' THEN 'A_2025Jan_Apr'
                WHEN s.dt <= '20250831' THEN 'B_2025May_Aug'
                ELSE 'C_2025Sep_Nov' END AS period
    FROM session_host s
    LEFT JOIN ics_snap i ON s.host_id = i.host_id AND s.dt = i.dt
    LEFT JOIN sess_flag f ON s.session_id = f.session_id AND s.dt = f.dt
),
sess_agg AS (
    SELECT period, ics,
           COUNT(DISTINCT session_id) AS session_cnt,
           COUNT(DISTINCT CASE WHEN is_ai_sess = 1 THEN session_id END) AS ai_session_cnt
    FROM sess GROUP BY period, ics
),
msg_host AS (
    -- 房东侧消息：按 会话首条房客消息的房东 归属 ics 分组
    SELECT s.period, s.ics,
           COUNT(1) AS total_host_msg,
           COUNT(CASE WHEN b.art = 'IntelligentResponse' THEN 1 END) AS ai_msg_cnt,
           COUNT(DISTINCT b.product_id) AS product_cnt
    FROM base b
    JOIN sess s ON b.session_id = s.session_id AND b.dt = s.dt
    WHERE b.is_from_phx_host = 1
    GROUP BY s.period, s.ics
)
SELECT a.period,
       CASE WHEN a.ics = 1 THEN 'on' ELSE 'off' END AS ics_group,
       a.session_cnt,
       a.ai_session_cnt,
       ROUND(a.ai_session_cnt * 100.0 / NULLIF(a.session_cnt, 0), 2) AS session_coverage_pct,
       m.total_host_msg,
       m.ai_msg_cnt,
       ROUND(m.ai_msg_cnt * 100.0 / NULLIF(m.total_host_msg, 0), 2) AS msg_coverage_pct,
       h.host_cnt,
       m.product_cnt
FROM sess_agg a
LEFT JOIN msg_host m ON a.period = m.period AND a.ics = m.ics
LEFT JOIN (
    SELECT period, ics, COUNT(DISTINCT host_id) AS host_cnt
    FROM sess GROUP BY period, ics
) h ON a.period = h.period AND a.ics = h.ics
ORDER BY a.period, ics_group;
