#!/bin/bash
cd /root/.talos/bin
D=/root/.openclaw/workspace/ics_business_impact
for f in q1_group_monthly q3_period q4_scale_monthly q2_before_after; do
  echo "== $f"
  ./talos diag check --region cn --sql-file $D/$f.sql 2>&1 | grep -E '"pass"|message' | head -3
done
