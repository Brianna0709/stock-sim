import re
p='/root/.openclaw/workspace/stock-sim/standalone.html'
h=open(p).read()
for label,val,pct in [('标普500','7,196.60','+3.19%'),('纳斯达克','24,420.18','+4.14%'),('道琼斯','48,973.79','+2.21%')]:
    pat=re.compile(r'(<div class="text-sm text-gray-400">'+label+r'</div>\s*<div class="text-2xl font-bold">[^<]*</div>\s*<div class=")text-red-400(" text-sm">📈 )[\+\-][\d\.]+%')
    h,n=pat.subn(r'\1text-green-400\2'+pct,h)
    print(label,n)
open(p,'w').write(h)
