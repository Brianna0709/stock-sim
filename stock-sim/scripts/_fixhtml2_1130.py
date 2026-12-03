p = '/mnt/openclaw/.openclaw/workspace/stock-sim/standalone.html'
s = open(p).read()
pairs = [('-2.73%', '+1.43%'), ('-3.91%', '+1.37%'), ('-0.82%', '-1.15%')]
for old, new in pairs:
    # only replace occurrences inside position rows: pattern text-red-400">X%<  following cur price blocks
    s = s.replace('text-red-400">' + old + '</td>', 'text-red-400">' + new + '</td>')
s = s.replace('text-red-400">+1.43%', 'text-green-400">+1.43%')
s = s.replace('text-red-400">+1.37%', 'text-green-400">+1.37%')
open(p, 'w').write(s)
print('ok')
