import io
p = '/root/.openclaw/workspace/weekly_report_ics.md'
t = io.open(p, encoding='utf-8').read()
# fix header separator: remove one extra column marker
lines = t.split('\n')
for i, l in enumerate(lines):
    if l.startswith('|------|') and l.count(':---:') == 31:
        lines[i] = '|------|' + '|'.join([':---:'] * 31) + '|'
        print('fixed separator line', i + 1, '->', lines[i].count(':---:'))
t = '\n'.join(lines)
needles = [
    (':---:|\n| 智能回复使用率-有在线房源房东 |', ':---:|\n| 智能回复使用率-有在线房源房东 |'),
]
# collapse "||" patterns in data rows
out = []
for l in t.split('\n'):
    s = l
    if s.startswith('| 智') or s.startswith('| 智能'):
        s = s.replace('||', '|')
        # also collapse stray pattern like '| 27.43% |  ' ok
    out.append(s)
t = '\n'.join(out)
io.open(p, 'w', encoding='utf-8').write(t)
