import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

a = ".t-head,.t-row{display:grid;grid-template-columns:minmax(0,1fr) 52px 44px 66px 64px 118px;align-items:center;gap:8px}"
b = ".t-head,.t-row{display:grid;grid-template-columns:minmax(0,1fr) 44px 66px 64px 118px;align-items:center;gap:8px}"
if a in s:
    s = s.replace(a, b, 1)

h1 = '<span>章节 / 课时</span><span>选</span><span>#</span>'
h2 = '<span>章节 / 课时</span><span>#</span>'
if h1 in s:
    s = s.replace(h1, h2, 1)

m1 = "  .t-head,.t-row{grid-template-columns:minmax(0,1fr) 44px 88px}\n  .t-head span:nth-child(3),.t-head span:nth-child(5),.t-row .t-num:nth-of-type(2),.t-row .t-q{display:none}\n  .t-save{display:none}"
m2 = "  .t-head,.t-row{grid-template-columns:minmax(0,1fr) 44px 92px}\n  .t-head span:nth-child(3),.t-head span:nth-child(4),.t-row .t-num:nth-of-type(2),.t-row .t-q{display:none}\n  .t-save{display:none}\n  .try-badge{display:none}\n  .try-bar span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}"
if m1 in s:
    s = s.replace(m1, m2, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s), '5col', b in s, 'mobile', m2 in s)
