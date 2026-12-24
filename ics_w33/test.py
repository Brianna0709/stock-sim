import io
p = '/root/.openclaw/workspace/weekly_report_ics.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
r = '27.44%'
for i, l in enumerate(lines):
    if l.strip() == '|' + r + '|':
        lines[i] = r
        print('fixed line', i + 1)
    elif l.strip() == '|' + r + ' |':
        lines[i] = r
        print('fixed line(trailing space)', i + 1)
io.open(p, 'w', encoding='utf-8').write('\n'.join(lines))
