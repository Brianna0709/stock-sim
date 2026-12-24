#!/bin/bash
source ~/.meituan-local-tools/.venv/bin/activate
for t in ba_phx.phx_dim_message_session_trade ba_phx.phx_mdw_aggr_trade_message_session_by_daily ba_phx.phx_dim_order_basic_context; do
  echo "=== $t"
  mtdata table columns -t "$t" -f json 2>&1 | tail -6
done
