import io, os

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

start = s.index("<script>\n(function () {\n  var $ = function (id)")
end = s.index('</script>', start) + len('</script>')

js1 = io.open('js1.txt', encoding='utf-8').read()
js2 = io.open('js2.txt', encoding='utf-8').read()
js3 = io.open('js3.txt', encoding='utf-8').read()

s = s[:start] + js1 + js2 + js3 + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)

for f in ['js1.txt', 'js2.txt', 'js3.txt']:
    if os.path.exists(f):
        os.remove(f)

print('stitched', len(s), 'detect', 'function detect(' in s)
