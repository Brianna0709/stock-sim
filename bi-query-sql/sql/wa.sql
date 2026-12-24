M_SPANID='0.8.1' WITH
M_SPANID='0.8.2' daily AS (
    SELECT dt,
        COUNT(DISTINCT CASE WHEN is_from_phx_host=0 AND is_auto_send_by_sys=0 AND is_im_block_each_today=0 THEN session_id END) AS total_session,
        COUNT(DISTINCT CASE WHEN auto_reply_msg_type='IntelligentResponse' THEN session_id END) AS intelligent_session,
        COUNT(CASE WHEN is_from_phx_host=1 AND auto_reply_msg_type='IntelligentResponse' THEN 1 END) AS ai_msg_cnt,
        COUNT(CASE WHEN is_from_phx_host=1 THEN 1 END) AS total_host_msg
    FROM ba_phx.phx_mdw_detail_message_sync
    WHERE dt BETWEEN '20261205' AND '20261211'
      AND is_im_block_each_today = 0
    GROUP BY dt
),
M_SPANID='0.8.3' ics_daily AS (
    SELECT host_id, ics_switch, dt
    FROM (
        SELECT host_id, ics_switch, dt,
               ROW_NUMBER() OVER (PARTITION BY host_id, dt ORDER BY id DESC) AS rn
        FROM ba_phx.phx_base_phx_osv_ics_host_setting_history
        WHERE dt BETWEEN '20261205' AND '20261211'
    ) t WHERE rn=1
),
M_SPANID='0.8.4' session_host AS (
    SELECT dt, session_id, to_phx_user_id AS host_id
    FROM (
        SELECT dt, session_id, to_phx_user_id,
               ROW_NUMBER() OVER (PARTITION BY dt, session_id ORDER BY gmt_msg_gen) AS rn
        FROM ba_phx.phx_mdw_detail_message_sync
        WHERE dt BETWEEN '20261205' AND '20261211'
          AND is_from_phx_host=0 AND is_auto_send_by_sys=0 AND is_im_block_each_today=0
    ) t WHERE rn=1
),
M_SPANID='0.8.5' ics_session_daily AS (
    SELECT s.dt,
           COUNT(DISTINCT CASE WHEN COALESCE(i.ics_switch,0)=1 THEN s.session_id END) AS ics_on_session
    FROM session_host s
    LEFT JOIN ics_daily i ON s.host_id=i.host_id AND s.dt=i.dt
    GROUP BY s.dt
)
M_SPANID='0.8.6' SELECT
    M_SPANID='0.8.7' ROUND(AVG(d.total_session), 0)                                         AS avg_total_session,
    M_SPANID='0.8.8' ROUND(AVG(d.intelligent_session), 0)                                   AS avg_ai_session,
    M_SPANID='0.8.9' ROUND(AVG(d.intelligent_session)*100.0/AVG(d.total_session), 2)        AS session_coverage_pct,
    M_SPANID='0.8.10' ROUND(AVG(d.ai_msg_cnt)*100.0/NULLIF(AVG(d.total_host_msg),0), 2)     AS msg_coverage_pct,
    M_SPANID='0.8.11' ROUND(AVG(i.ics_on_session)*100.0/AVG(d.total_session), 2)            AS ics_open_session_pct
M_SPANID='0.8.12' FROM daily d
M_SPANID='0.8.13' JOIN ics_session_daily i ON d.dt=i.dt;
M_SPANID='0.8.14' EOF
cat > wb.sql <<'EOF'
M_SPANID='0.8.15' WITH
M_SPANID='0.8.16' smart_reply_hosts AS (
    SELECT DISTINCT host_id
    FROM log.phx_hsop_osv_ai_reply_log
    WHERE dt BETWEEN '20261205' AND '20261211'
      AND ai_msg_recommend_strategy > 0
      AND HOUR(_mt_datetime) >= 7
),
M_SPANID='0.8.17' online_hosts_stats AS (
    SELECT
        COUNT(DISTINCT c.host_id) AS total_hosts,
        COUNT(DISTINCT s.host_id) AS smart_reply_hosts
    FROM ba_phx.phx_dim_supply_host_extend c
    LEFT JOIN smart_reply_hosts s ON c.host_id = s.host_id
    WHERE c.dt = '20261210'
      AND c.online_product_cnt > 0
)
M_SPANID='0.8.18' SELECT
    M_SPANID='0.8.19' '有在线房源的房东' AS segment,
    M_SPANID='0.8.20' o.total_hosts, o.smart_reply_hosts,
    M_SPANID='0.8.21' ROUND(o.smart_reply_hosts * 100.0 / o.total_hosts, 2) AS usage_rate_pct
M_SPANID='0.8.22' FROM online_hosts_stats o;
M_SPANID='0.8.23' EOF
cat > wc.sql <<'EOF'
M_SPANID='0.8.24' SELECT
    M_SPANID='0.8.25' s.dt AS `统计日期`,
    M_SPANID='0.8.26' COUNT(DISTINCT s.host_id) AS `在线活跃房东总数`,
    M_SPANID='0.8.27' COUNT(DISTINCT CASE WHEN s.ics_switch = 0 AND DATE_FORMAT(s.gmt_modify, 'yyyyMMdd') = s.dt THEN s.host_id END) AS `当日操作关闭的房东数`,
    M_SPANID='0.8.28' COUNT(DISTINCT CASE WHEN s.ics_switch = 0 THEN s.host_id END) AS `当日关闭状态的房东数`,
    M_SPANID='0.8.29' ROUND(
        COUNT(DISTINCT CASE WHEN s.ics_switch = 0 AND DATE_FORMAT(s.gmt_modify, 'yyyyMMdd') = s.dt THEN s.host_id END) * 1.0
        / COUNT(DISTINCT s.host_id), 4
    ) AS `当日操作关闭率`,
    M_SPANID='0.8.30' ROUND(
        COUNT(DISTINCT CASE WHEN s.ics_switch = 0 THEN s.host_id END) * 1.0
        / COUNT(DISTINCT s.host_id), 4
    ) AS `当日状态关闭率`
M_SPANID='0.8.31' FROM ba_phx.phx_base_phx_osv_ics_host_setting_history s
M_SPANID='0.8.32' INNER JOIN ba_phx.phx_dim_supply_host_extend e
    M_SPANID='0.8.33' ON s.host_id = e.host_id AND s.dt = e.dt
M_SPANID='0.8.34' WHERE s.dt BETWEEN '20261205' AND '20261211'
  M_SPANID='0.8.35' AND s.status = 1
  M_SPANID='0.8.36' AND e.is_online_host = 1
M_SPANID='0.8.37' GROUP BY s.dt
M_SPANID='0.8.38' ORDER BY s.dt;
M_SPANID='0.8.39' EOF
M_SPANID='0.8.40' for f in wa wb wc; M_SPANID='0.8.41' do echo -n "$f: "; SKILL_NAME=bi-query-sql SKILL_ID=2453 SKILL_VERSION=V28 M_SPANID='0.8.42' ~/.talos/bin/talos query submit --scene SKILL --region cn --sql-file $f.sql 2>&1 | tail -1; M_SPANID='0.8.43' done
