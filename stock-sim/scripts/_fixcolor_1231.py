import re

p = '/root/.openclaw/workspace/stock-sim/standalone.html'
h = open(p).read()
before = h
h = h.replace('<div class="text-green-400 text-sm">📉', '<div class="text-red-400 text-sm">📉')
print('replaced', before.count('<div class="text-green-400 text-sm">📉'), 'changed', h != before)
open(p, 'w').write(h)
