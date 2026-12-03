-- Q2: 开通前后同房东自身对比（首次开通日 first_on_date 前后各30天）
-- 修正：DATEDIFF 在 yyyyMMdd 字符串上参数语义反了，统一用 date 类型计算
WITH
h AS (
    SELECT host_id, ics_switch, dt, gmt_modify
    FROM (
        SELECT host_id, ics_switch, dt, gmt_modify,
               ROW_NUMBER() OVER (PARTITION BY host_id, dt ORDER BY id DESC) AS rn
        FROM ba_phx.phx_base_phx_osv_ics_host_setting_history
        WHERE dt BETWEEN '20250101' AND '20251101'
          AND status = 1
    ) t WHERE rn = 1
),
first_on AS (
    SELECT host_id, MIN(dt) AS first_on_dt
    FROM h WHERE ics_switch = 1
    GROUP BY host_id
),
existing_hosts AS (
    SELECT DISTINCT host_id
    FROM ba_phx.phx_dim_supply_host_extend
    WHERE dt = '20241201'
),
cohort AS (
    SELECT f.host_id, f.first_on_dt,
           TO_DATE(FROM_UNIXTIME(UNIX_TIMESTAMP(f.first_on_dt,'yyyyMMdd'))) AS first_on_date
    FROM first_on f
    JOIN existing_hosts e ON f.host_id = e.host_id
    WHERE f.first_on_dt >= '20250131' AND f.first_on_dt <= '20251003'
),
sess AS (
    SELECT dt, session_id, host_id,
           TO_DATE(FROM_UNIXTIME(UNIX_TIMESTAMP(dt,'yyyyMMdd'))) AS d
    FROM (
        SELECT dt, session_id, to_phx_user_id AS host_id, gmt_msg_gen,
               ROW_NUMBER() OVER (PARTITION BY dt, session_id ORDER BY gmt_msg_gen) AS rn
        FROM ba_phx.phx_mdw_detail_message_sync
        WHERE dt BETWEEN '20250101' AND '20251124'
          AND is_from_phx_host = 0 AND is_auto_send_by_sys = 0
          AND is_im_block_each_today = 0
    ) t WHERE rn = 1
),
labeled AS (
    SELECT c.host_id, s.session_id,
           CASE WHEN DATEDIFF(s.d, c.first_on_date) BETWEEN -30 AND -1 THEN 'before'
                WHEN DATEDIFF(s.d, c.first_on_date) BETWEEN 0 AND 29 THEN 'after'
           END AS phase
    FROM cohort c
    JOIN sess s ON s.host_id = c.host_id
),
agg AS (
    SELECT host_id,
           COUNT(DISTINCT CASE WHEN phase = 'before' THEN session_id END) AS before_sess,
           COUNT(DISTINCT CASE WHEN phase = 'after'  THEN session_id END) AS after_sess,
           MAX(CASE WHEN phase = 'before' THEN 1 ELSE 0 END) AS has_before
    FROM labeled
    WHERE phase IS NOT NULL
    GROUP BY host_id
)
SELECT COUNT(DISTINCT a.host_id) AS cohort_host_cnt,
       COUNT(DISTINCT CASE WHEN a.has_before = 1 THEN a.host_id END) AS hosts_with_before_sess,
       COUNT(DISTINCT CASE WHEN a.before_sess > 0 AND a.after_sess > 0 THEN a.host_id END) AS hosts_with_both,
       ROUND(AVG(CASE WHEN a.has_before = 1 THEN a.before_sess END), 2) AS avg_before_30d_sess,
       ROUND(AVG(CASE WHEN a.has_before = 1 THEN a.after_sess END), 2)  AS avg_after_30d_sess,
       ROUND((AVG(CASE WHEN a.has_before = 1 THEN a.after_sess END) - AVG(CASE WHEN a.has_before = 1 THEN a.before_sess END))
             * 100.0 / NULLIF(AVG(CASE WHEN a.has_before = 1 THEN a.before_sess END), 0), 2) AS change_pct,
       SUM(CASE WHEN a.has_before = 1 THEN a.before_sess END) AS total_before_sess,
       SUM(CASE WHEN a.has_before = 1 THEN a.after_sess END)  AS total_after_sess
FROM agg a
