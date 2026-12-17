import re
p='/root/.openclaw/workspace/stock-sim/standalone.html'
html=open(p).read()

# --- positions table rows (hardcoded, not touched by build_standalone prev-dict)
rows = {
 'QQQ':  ('text-green-400','$577.18','$692.51','25.9884','$17,997.23','text-green-400','+19.98%','text-green-400','+5.35%'),
 'NVDA': ('text-red-400','$174.40','$137.77','86.0092','$11,849.49','text-red-400','-21.00%','text-green-400','+11.75%'),
 'MSFT': ('text-green-400','$370.17','$439.18','54.0292','$23,728.54','text-green-400','+18.64%','text-green-400','+4.00%'),
}
for sym,(c0,cost,price,sh,mv,cpnl,pnl,cchg,chg) in rows.items():
    pat = re.compile(r'<tr class="border-t border-gray-700 hover:bg-gray-700/50"><td class="py-3 px-4 font-bold [^"]*">'+sym+r'</td><td class="py-3 px-4">[^<]*</td><td class="py-3 px-4">[^<]*</td><td class="py-3 px-4">[^<]*</td><td class="py-3 px-4">[^<]*</td><td class="py-3 px-4 [^"]*">[^<]*</td><td class="py-3 px-4 [^"]*">[^<]*</td></tr>')
    new = (f'<tr class="border-t border-gray-700 hover:bg-gray-700/50"><td class="py-3 px-4 font-bold {c0}">{sym}</td>'
           f'<td class="py-3 px-4">{cost}</td><td class="py-3 px-4">{price}</td><td class="py-3 px-4">{sh}</td>'
           f'<td class="py-3 px-4">{mv}</td><td class="py-3 px-4 {cpnl}">{pnl}</td><td class="py-3 px-4 {cchg}">{chg}</td></tr>')
    html, n = pat.subn(new, html)
    print(sym, 'rows replaced:', n)

# --- 累计收益 color: positive -> green
html = html.replace('<div class="text-2xl font-bold text-red-400">$3,575.29</div>\n                <div class="text-red-400 text-sm">+3.58%</div>',
                    '<div class="text-2xl font-bold text-green-400">$3,575.29</div>\n                <div class="text-green-400 text-sm">+3.58%</div>')
open(p,'w').write(html)
print('累计收益 color fixed:', 'text-green-400">$3,575.29' in html)
