import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

start = s.index('<script>\n(function () {\n  var $ = function (id)')
end = s.index('</script>', start) + len('</script>')

JS = '''<script>
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var table = $('tryTable'), empty = $('tryEmpty'), bar = $('tryBar'), statusEl = $('tryStatus');
  var btnParse = $('tryParse'), btnStart = $('tryStart'), btnStop = $('tryStop');
  var btnAll = $('tryAll'), btnReset = $('tryReset'), input = $('tryUrl'), lab = document.querySelector('.t-lab');
  var plats = [].slice.call(document.querySelectorAll('.try-plat'));

  var POOL = {
    xiao: {
      plat: '小鹅通', lab: '课程链接', btn: '解析课程目录', unit: '节', multi: false,
      sample: 'https://app.xiaoe-tech.com/course_detail/2_60b1c9a8e4b0a1f3c',
      chapters: ['第一章 · 基础', '第二章 · 实战', '第三章 · 交付'],
      names: ['课程说明与学习路径', '核心概念拆解', '常见误区对照', '案例一：从 0 到 1',
              '案例二：真实数据复盘', '工具链与效率技巧', '作业讲评与答疑', '延伸阅读与下一步']
    },
    tx: {
      plat: '腾讯会议', lab: '回放链接', btn: '解析回放列表', unit: '个', multi: true,
      sample: 'https://meeting.tencent.com/cw/6kQ2mH8tLx9pVe',
      chapters: ['2026 年 11 月 · 回放', '2026 年 12 月 · 回放'],
      names: ['第12次周会（含共享屏幕）', '期末复习答疑专场上', '期末复习答疑专场下',
              '项目复盘会', '第13次周会（含共享屏幕）', '答疑专场：作业讲评']
    }
  };

  var cur = 'xiao';
  var rows = [], items = [], parsed = false, running = false, timer = null;
  var queue = [], qi = 0, totalMB = 0, doneMB = 0, startedAt = 0, last = 0;

  function setBar(p) { bar.style.width = Math.max(0, Math.min(100, p)).toFixed(1) + '%'; }
  function setState(t) { statusEl.textContent = t; }
  function preset() { return POOL[cur]; }

  function hash(str) {
    var h = 2166136261;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  function rng(seed) {
    var x = seed || 1;
    return function () { x = (Math.imul(x, 1664525) + 1013904223) >>> 0; return x / 4294967296; };
  }
  function fmtLen(sec) {
    var h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), q = sec % 60;
    var mm = (h ? (m < 10 ? '0' + m : m) : m) + ':' + (q < 10 ? '0' + q : q);
    return h ? h + ':' + mm : mm;
  }
  function fmtSize(mb) { return mb >= 1024 ? (mb / 1024).toFixed(2) + ' GB' : mb.toFixed(1) + ' MB'; }
  function fmtEta(sec) {
    sec = Math.max(0, Math.round(sec));
    if (sec < 60) return sec + ' 秒';
    var m = Math.floor(sec / 60), q = sec % 60;
    return m + ' 分 ' + (q < 10 ? '0' + q : q) + ' 秒';
  }

  function detect(u) {
    var str = String(u || '').trim();
    if (!str) return null;
    if (str.indexOf('http') !== 0) str = 'https://' + str;
    var m = str.match(/^https?:.+?#/i);
    var host = '';
    if (m) { host = m[0].replace(/^https?:/i, '').replace(/^[/]+/, '').split('/')[0].split('?')[0].toLowerCase(); }
    if (host.indexOf('xiaoe-tech') >= 0) return 'xiao';
    if (host.indexOf('meeting.tencent') >= 0) return 'tx';
    return null;
  }

  function build(plat, url) {
    var p = POOL[plat], r = rng(hash(url + plat)), n;
    n = plat === 'tx' ? 3 + Math.floor(r() * 3) : 6 + Math.floor(r() * 4);
    var picks = p.names.slice(0, n);
    var list = picks.map(function (nm) {
      var sec = plat === 'tx'
        ? 45 * 60 + Math.floor(r() * 70 * 60)
        : 12 * 60 + Math.floor(r() * 46 * 60);
      var mb = Math.round(sec / 60 * (plat === 'tx' ? 22.8 : 17.6) * (0.85 + r() * 0.3) * 10) / 10;
      return { name: nm, len: fmtLen(sec), q: '原画', mb: mb, loaded: 0 };
    });
    var chs = p.chapters.slice(0, plat === 'tx' ? 2 : 3);
    var per = Math.ceil(list.length / chs.length), out = [];
    chs.forEach(function (c, idx) {
      var part = list.slice(idx * per, (idx + 1) * per);
      if (!part.length) return;
      out.push({ chap: true, name: c });
      part.forEach(function (it) { out.push(it); });
    });
    return out;
  }
'''
io.open('js.part1.txt', 'w', encoding='utf-8').write('HEAD\n' + str(start) + '\n' + str(end) + '\n' + JS)
print('part2 ok')
