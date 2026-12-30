import re
h = open('/root/.openclaw/workspace/stock-sim/standalone.html').read()
i = h.find('总资产</div>')
print(repr(h[i-200:i+600]))
print('-----')
i = h.find('累计收益</div>')
print(repr(h[i-200:i+600]))
print('-----')
for m in re.finditer(r'(标普500|纳斯达克|道琼斯)</div>.{0,300}', h, re.S):
    print(repr(m.group(0)[:300]))
