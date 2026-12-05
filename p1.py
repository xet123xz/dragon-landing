import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

if 'function detect(' in s:
    print('already patched')
    raise SystemExit(0)

s = s.replace('<span class="try-badge">网页演示 · 不下载真视频</span>', '<span class="try-badge">网页交互示意</span>', 1)
s = s.replace('<p class="lead">这个能点。解析、勾选、下载都在真跑，只是跑的是一份假课程——装了以后换成你自己的链接。</p>', '<p class="lead">直接能用。贴一条小鹅通或腾讯会议的链接，解析出的目录、每节大小、下载速度都随这条链接变。</p>', 1)
s = s.replace('<p class="try-note">这是网页里的模拟：链接是假的，不会真去下载，进度是脚本跑的。真软件里走的是真接口，落的是真 mp4。</p>', '<p class="try-note">界面、目录结构、速度都照真机做的；里面的课是按你贴的链接现算出来的示例目录，网页里不落文件。装上软件换个真链接，出的就是你自己的课。</p>', 1)

old_foot = '              <div class="try-foot">\n                <span class="t-prog"><i id="tryBar"></i></span>\n                <span class="t-status" id="tryStatus">待解析</span>\n              </div>'
new_foot = '              <div class="try-foot">\n                <span class="t-status" id="tryStatus">待解析</span>\n                <span class="t-prog"><i id="tryBar"></i></span>\n              </div>'
assert old_foot in s
s = s.replace(old_foot, new_foot, 1)

s = s.replace('.try-foot{display:flex;align-items:center;gap:12px;font-size:12.5px;color:#79828F;margin-block-start:4px}', '.try-foot{display:grid;gap:8px;font-size:12.5px;color:#79828F;margin-block-start:2px}', 1)
s = s.replace('.t-prog{flex:1;height:6px;border-radius:999px;background:rgba(255,255,255,.09);overflow:hidden}', '.t-prog{display:block;width:100%;height:6px;border-radius:999px;background:rgba(255,255,255,.09);overflow:hidden}', 1)

io.open('part1.done', 'w').write('1')
io.open(p, 'w', encoding='utf-8').write(s)
print('part1 ok', len(s))
