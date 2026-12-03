import json, csv, os
D = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in ['q1_result.json','q3_result.jsonl','q4_result.jsonl']:
    for line in open(os.path.join(D,f)):
        line=line.strip()
        if not line or not line.startswith('{'): continue
        o=json.loads(line)
        if 'columns' in o: cols=o['columns']
        elif 'session_cnt' in o or 'period' in o or 'total_session' in o:
            rows.append(o)
def dump(name, cols, filt):
    rs=[r for r in rows if filt(r)]
    with open(os.path.join(D,name),'w',newline='') as fh:
        w=csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
        w.writeheader(); w.writerows(rs)
    print(name, len(rs))
dump('q1_group_monthly.csv', ['month','ics_group','session_cnt','ai_session_cnt','ai_msg_cnt','svc_host_cnt'], lambda r:'month' in r and 'ics_group' in r and 'svc_host_cnt' in r)
dump('q3_period.csv', ['period','ics_group','session_cnt','ai_session_cnt','session_coverage_pct','total_host_msg','ai_msg_cnt','msg_coverage_pct','host_cnt','product_cnt'], lambda r:'period' in r)
dump('q4_scale_monthly.csv', ['month','total_session','host_cnt','product_cnt','ai_session_cnt','session_coverage_pct','ai_msg_cnt'], lambda r:'month' in r and 'total_session' in r)
