M_SPANID='0.5.1' SELECT dt, COUNT(1) AS c FROM ba_phx.phx_mdw_detail_message_sync WHERE dt BETWEEN '20261127' AND '20261204' GROUP BY dt ORDER BY dt
M_SPANID='0.5.2' EOF
SKILL_NAME=bi-query-sql SKILL_ID=2453 SKILL_VERSION=V28 M_SPANID='0.5.3' ~/.talos/bin/talos query submit --scene SKILL --region cn --sql-file bi-query-sql/sql/w33_quickcheck.sql
