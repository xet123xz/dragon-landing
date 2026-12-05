import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

for a, b in [("'第 12 次周会（含共享屏幕）'", "'第12次周会（含共享屏幕）'"),
             ("'第 13 次周会（含共享屏幕）'", "'第13次周会（含共享屏幕）'")]:
    if a in s:
        s = s.replace(a, b)

io.open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))
