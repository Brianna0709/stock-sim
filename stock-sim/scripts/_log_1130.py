p = '/mnt/openclaw/.openclaw/workspace/stock-sim/trade_log.md'
s = open(p).read().rstrip('\n')
line = '| 2026-11-30 | $151.35 (+1.37%) | $490.42 (-1.15%) | $634.86 (+1.43%) | $106,013.52 | +6.01% |'
if '2026-11-30' not in s:
    s = s + '\n' + line + '\n'
open(p, 'w').write(s)
print(s[-260:])
