import re
p='/root/.openclaw/workspace/stock-sim/standalone.html'
s=open(p).read()
s=re.sub(r'(<div class="text-2xl font-bold">[\d,\.]+</div>\s*<div class=")text-green-400( text-sm">📉)', r'\1text-red-400\2', s)
open(p,'w').write(s)
print('red arrows:', s.count('text-red-400 text-sm">📉'), 'green arrows:', s.count('text-green-400 text-sm">📉'))
