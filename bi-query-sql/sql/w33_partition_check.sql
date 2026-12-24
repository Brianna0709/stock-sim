SELECT dt, COUNT(1) AS cnt FROM ba_phx.phx_mdw_detail_message_sync WHERE dt BETWEEN '20261127' AND '20261204' GROUP BY dt ORDER BY dt
