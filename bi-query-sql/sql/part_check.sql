SELECT 'msg' AS src, dt, COUNT(1) AS cnt
FROM ba_phx.phx_mdw_detail_message_sync
WHERE dt BETWEEN '20261204' AND '20261212'
GROUP BY dt
UNION ALL
SELECT 'ai_log' AS src, dt, COUNT(1) AS cnt
FROM log.phx_hsop_osv_ai_reply_log
WHERE dt BETWEEN '20261204' AND '20261212'
GROUP BY dt
UNION ALL
SELECT 'host_ext' AS src, dt, COUNT(1) AS cnt
FROM ba_phx.phx_dim_supply_host_extend
WHERE dt BETWEEN '20261204' AND '20261212'
GROUP BY dt
UNION ALL
SELECT 'ics_setting' AS src, dt, COUNT(1) AS cnt
FROM ba_phx.phx_base_phx_osv_ics_host_setting_history
WHERE dt BETWEEN '20261204' AND '20261212'
GROUP BY dt
