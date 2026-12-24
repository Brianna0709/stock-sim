import os
p = '/root/.openclaw/workspace/weekly_report_ics.md'
lines = open(p, encoding='utf-8').read().split('\n')
vals = {
    '智能回复使用率-有在线房源房东': '27.43%',
    '智能客服关闭率-房东(操作关闭率日均)': '0.025%',
    '智能IM房客点击未解决率(SQL1)': '2.8193%',
    '智能IM房东反馈错误率(SQL2)': '0.16%',
    '智能回复消息覆盖率': '22.78%',
    '智能回复会话覆盖率': '75.16%',
}
done = set()
for i, l in enumerate(lines):
    s = l.strip()
    if s.startswith('| 智能') and s.endswith('|'):
        cells = s.split('|')
        name = cells[1].strip()
        if name in vals and name not in done and cells[-2].strip() != vals[name]:
            cells[-1] = ' ' + vals[name] + ' '
            lines[i] = '|'.join(cells)
            done.add(name)
print('filled:', done)
open(p, 'w', encoding='utf-8').write('\n'.join(lines))
