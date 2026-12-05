import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

a = ".t-head,.t-row{display:grid;grid-template-columns:minmax(0,1fr) 52px 44px 66px 64px 104px;align-items:center;gap:8px}"
b = ".t-head,.t-row{display:grid;grid-template-columns:minmax(0,1fr) 52px 44px 66px 64px 118px;align-items:center;gap:8px}"
if a in s:
    s = s.replace(a, b, 1)

c = ".t-st{font-size:12.5px;color:#98A2B0;display:inline-flex;align-items:center;gap:6px}"
d = ".t-st{font-size:12.5px;color:#98A2B0;display:inline-flex;align-items:center;gap:6px;white-space:nowrap}"
if c in s:
    s = s.replace(c, d, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s), '118px' in s, 'nowrap}' in s)
