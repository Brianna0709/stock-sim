import re, json, sys

path = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else "tables"
t = open(path, encoding="utf-8", errors="replace").read()
starts = [m.start() for m in re.finditer(r"^\{$", t, re.M)]
d = None
for s in reversed(starts):
    try:
        d = json.loads(t[s:])
        break
    except Exception:
        continue
if d is None:
    print("PARSE_FAIL")
    print(t[-3000:])
    sys.exit(1)

if mode == "tables":
    data = d.get("data", {})
    print("total:", data.get("total_count"))
    for x in data.get("tables", []):
        print(f"{x['db_name']}.{x['table_name']} | {x['engine']} | {x['comment']} | {x.get('owner')} | {x.get('dsn')}")
elif mode == "schema":
    data = d.get("data", {})
    print("summary:", json.dumps(data.get("summary"), ensure_ascii=False))
    sc = data.get("schema", {})
    print("PARTITION:")
    for c in sc.get("partition_columns", []) or []:
        print(f"  {c['name']} {c['type']} {c.get('comment')}")
    print("COLUMNS:")
    for c in sc.get("data_columns", []) or []:
        print(f"  {c['name']} {c['type']} {c.get('comment')}")
else:
    print(json.dumps(d, ensure_ascii=False, indent=2)[:5000])
