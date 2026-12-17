import re
p='/root/.openclaw/workspace/stock-sim/standalone.html'
s=open(p).read()

# header live prices
s=s.replace('$666.26','$627.25').replace('$17,315.03','$16,301.22')

# 累计收益 sign + pct
s=re.sub(r'(<div class="text-sm text-gray-400">累计收益</div>\s*<div class="text-2xl font-bold )text-green-400(">)\$-600\.17',
         r'\g<1>text-red-400\g<2>-$600.17', s)
s=re.sub(r'(<div class="text-sm text-gray-400">累计收益</div>\s*<div class="text-2xl font-bold text-red-400">-\$600\.17</div>\s*<div class=")text-green-400( text-sm">)\+1\.58%',
         r'\g<1>text-red-400\g<2>-0.60%', s)

# positions tbody rebuild
rows=[]
data=[('QQQ','577.18','627.25','25.9884','16,301.22','+8.67%','-0.72%','text-green-400'),
      ('NVDA','174.40','119.37','86.0092','10,266.92','-31.55%','-3.56%','text-red-400'),
      ('MSFT','370.17','422.58','54.0292','22,831.66','+14.16%','-1.38%','text-green-400')]
for t,c,pr,sh,mv,pnl,chg,col in data:
    rows.append('<tr class="border-t border-gray-700 hover:bg-gray-700/50">'
        f'<td class="py-3 px-4 font-bold {col}">{t}</td>'
        f'<td class="py-3 px-4">${c}</td>'
        f'<td class="py-3 px-4">${pr}</td>'
        f'<td class="py-3 px-4">{sh}</td>'
        f'<td class="py-3 px-4">${mv}</td>'
        f'<td class="py-3 px-4 {"text-green-400" if pnl.startswith("+") else "text-red-400"}">{pnl}</td>'
        f'<td class="py-3 px-4 {"text-green-400" if chg.startswith("+") else "text-red-400"}">{chg}</td></tr>')
i=s.find('📊 当前持仓')
st=s.find('<tbody>',i); en=s.find('</tbody>',st)+len('</tbody>')
s=s[:st]+'<tbody>\n'+'\n'.join(rows)+'\n</tbody>'+s[en:]
open(p,'w').write(s)
print('ok')
