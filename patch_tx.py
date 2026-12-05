import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

if 'data-plat' in s:
    print('already patched')
    raise SystemExit(0)

old_css = ".try-side b{display:block;font-size:13px;font-weight:500;color:#8E97A4;padding:9px 12px;border-radius:8px;margin-block-end:4px}\n.try-side b.on{color:#EAF0F8;background:rgba(255,255,255,.07);box-shadow:inset 2px 0 0 #5B8CFF}"
new_css = ".try-plat{display:block;width:100%;font:inherit;font-size:13px;font-weight:500;color:#8E97A4;text-align:left;\n  border:0;background:none;padding:9px 12px;border-radius:8px;margin-block-end:4px;cursor:pointer;\n  transition:color .18s,background .18s,box-shadow .18s}\n.try-plat:hover{color:#C9D2E0;background:rgba(255,255,255,.04)}\n.try-plat.on{color:#EAF0F8;background:rgba(255,255,255,.07);box-shadow:inset 2px 0 0 #5B8CFF}"
assert old_css in s
s = s.replace(old_css, new_css, 1)

old_m = "  .try-body{grid-template-columns:1fr}\n  .try-side{display:none}"
new_m = "  .try-body{grid-template-columns:1fr}\n  .try-side{display:flex;gap:6px;padding:10px 12px;border-right:0;\n    border-block-end:1px solid rgba(255,255,255,.07);background:transparent}\n  .try-plat{width:auto;margin:0}\n  .try-plat.on{box-shadow:none;background:rgba(255,255,255,.1)}"
assert old_m in s
s = s.replace(old_m, new_m, 1)

old_side = '              <b class="on">小鹅通</b>\n              <b>腾讯会议</b>'
new_side = '              <button class="try-plat on" type="button" data-plat="xiao">小鹅通</button>\n              <button class="try-plat" type="button" data-plat="tx">腾讯会议</button>'
assert old_side in s
s = s.replace(old_side, new_side, 1)

start = s.index("<script>\n(function () {\n  var $ = function (id)")
end = s.index("</script>", start) + len("</script>")

JS = """<script>
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var table = $('tryTable'), empty = $('tryEmpty'), bar = $('tryBar'), statusEl = $('tryStatus');
  var btnParse = $('tryParse'), btnStart = $('tryStart'), btnStop = $('tryStop');
  var btnAll = $('tryAll'), btnReset = $('tryReset'), input = $('tryUrl'), lab = document.querySelector('.t-lab');
  var plats = [].slice.call(document.querySelectorAll('.try-plat'));

  var PRESETS = {
    xiao: {
      plat: '小鹅通',
      lab: '课程链接',
      url: 'https://app.xiaoe-tech.com/course_detail/2_60b1c9a8e4b0a1f3c',
      parseBtn: '解析课程目录',
      idle: '还没解析。点右边那个「解析课程目录」。',
      done: '解析到 7 节 · 合计 4 小时 16 分 · 勾上要下的，点开始下载',
      unit: '节',
      multi: false,
      items: [
        { chap: true, name: '第一章 · 先把概念理清' },
        { name: '01 课程导论与学习方法', len: '22:14', q: '原画' },
        { name: '02 数据分析思维框架', len: '38:02', q: '原画' },
        { name: '03 Excel 函数与透视表实战', len: '45:10', q: '原画' },
        { chap: true, name: '第二章 · 上手做一遍' },
        { name: '04 图表可视化入门', len: '31:25', q: '原画' },
        { name: '05 SQL 取数与指标口径', len: '52:08', q: '原画' },
        { name: '06 作业点评与真题回放', len: '1:12:40', q: '原画' },
        { name: '07 结课项目：一份完整分析报告', len: '28:36', q: '高画' }
      ]
    },
    tx: {
      plat: '腾讯会议',
      lab: '回放链接',
      url: 'https://meeting.tencent.com/cw/6kQ2mH8tLx9pVe',
      parseBtn: '解析回放列表',
      idle: '还没解析。点右边那个「解析回放列表」。',
      done: '解析到 4 个回放 · 每个含主画面 + 共享画面 · 勾上要下的，点开始下载',
      unit: '个',
      multi: true,
      items: [
        { chap: true, name: '2026 年 11 月 · 回放' },
        { name: '第 12 次周会（含共享屏幕）', len: '1:42:30', q: '原画' },
        { name: '期末复习答疑专场上', len: '58:12', q: '原画' },
        { name: '期末复习答疑专场下', len: '1:05:47', q: '原画' },
        { chap: true, name: '2026 年 12 月 · 回放' },
        { name: '第 13 次周会（含共享屏幕）', len: '2:01:09', q: '原画' }
      ]
    }
  };

  var cur = 'xiao';
  var rows = [], parsed = false, running = false, timer = null;

  function setBar(p) { bar.style.width = Math.max(0, Math.min(100, p)).toFixed(1) + '%'; }
  function setState(t) { statusEl.textContent = t; }
  function short(n) { var i = n.indexOf(' '); return i < 0 ? n : n.slice(i + 1); }
  function preset() { return PRESETS[cur]; }

  function reset() {
    if (timer) { clearTimeout(timer); timer = null; }
    running = false; parsed = false; rows = [];
    var olds = table.querySelectorAll('.t-row');
    for (var i = 0; i < olds.length; i++) { olds[i].remove(); }
    empty.style.display = '';
    empty.textContent = preset().idle;
    setBar(0); setState('待解析');
    btnStart.disabled = true; btnStop.disabled = true; btnAll.disabled = true;
    btnParse.disabled = false;
    btnParse.textContent = preset().parseBtn;
  }

  function usePlat(key) {
    cur = key;
    plats.forEach(function (b) {
      var on = b.getAttribute('data-plat') === key;
      b.className = 'try-plat' + (on ? ' on' : '');
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    input.value = preset().url;
    lab.textContent = preset().lab;
    reset();
  }

  function buildRows() {
    empty.style.display = 'none';
    var frag = document.createDocumentFragment(), no = 0;
    preset().items.forEach(function (it, i) {
      var row = document.createElement('div');
      row.className = 't-row' + (it.chap ? ' is-chap' : '');
      if (it.chap) {
        row.innerHTML = '<span class="t-name"><span>' + it.name + '</span></span>' +
          '<span></span><span></span><span></span><span></span>';
      } else {
        no++;
        row.innerHTML =
          '<label class="t-name"><input type="checkbox" checked aria-label="选中 ' + it.name + '"><span>' + it.name + '</span></label>' +
          '<span class="t-num">' + String(no).padStart(2, '0') + '</span>' +
          '<span class="t-num">' + it.len + '</span>' +
          '<span class="t-q">' + it.q + '</span>' +
          '<span class="t-st">待下载</span>';
        row.style.animationDelay = (i * 45) + 'ms';
      }
      frag.appendChild(row);
      if (!it.chap) {
        rows.push({ name: it.name, box: row.querySelector('input'), st: row.querySelector('.t-st'), done: false });
      }
    });
    table.appendChild(frag);
    rows.forEach(function (r) { r.box.addEventListener('change', syncButtons); });
  }

  function pick() { return rows.filter(function (r) { return r.box.checked; }); }
  function left() { return rows.filter(function (r) { return r.box.checked && !r.done; }).length; }

  function syncButtons() {
    btnStart.disabled = !parsed || running || left() === 0;
    btnStop.disabled = !running;
    btnAll.disabled = !parsed || running;
    var all = rows.length && rows.every(function (r) { return r.box.checked; });
    btnAll.textContent = all ? '全不选' : '全选';
  }

  function parse() {
    reset();
    btnParse.disabled = true;
    setState('正在读取' + preset().plat + '页面…');
    empty.textContent = '正在解析…';
    timer = setTimeout(function () {
      buildRows();
      parsed = true;
      btnParse.disabled = false;
      btnParse.textContent = '重新解析';
      setState(preset().done);
      syncButtons();
    }, 1100);
  }

  function run() {
    if (running || !parsed) return;
    if (left() === 0) { setState('先勾几个'); return; }
    running = true; syncButtons();
    var p = preset();
    var total = pick().length;
    var finished = pick().filter(function (r) { return r.done; }).length;

    function step() {
      var curRow = pick().filter(function (r) { return !r.done; })[0];
      if (!curRow) {
        running = false;
        setBar(100);
        setState('完成 ' + total + ' ' + p.unit + ' · 用时 ' + (p.multi ? '2 分 41 秒' : '1 分 38 秒') + '（演示）');
        syncButtons();
        return;
      }
      if (curRow.pct == null) curRow.pct = 0;
      curRow.pct = Math.min(100, curRow.pct + 6 + Math.random() * 9);

      setBar(((finished + curRow.pct / 100) / total) * 100);
      if (p.multi) {
        var flow = curRow.pct < 45 ? '主画面' : '共享画面';
        curRow.st.className = 't-st ing';
        curRow.st.textContent = curRow.pct < 45 ? '拉流 1/2' : '拉流 2/2';
        setState('正在下载 · ' + flow + ' ' + Math.round(curRow.pct) + '% · ' + short(curRow.name) + ' · 还剩 ' + (total - finished) + ' ' + p.unit);
      } else {
        curRow.st.className = 't-st ing';
        curRow.st.textContent = '下载中 ' + Math.round(curRow.pct) + '%';
        setState('正在下载 · ' + short(curRow.name) + ' · ' + Math.round(curRow.pct) + '% · 还剩 ' + (total - finished) + ' ' + p.unit);
      }

      if (curRow.pct >= 100) {
        curRow.done = true; finished++;
        curRow.st.className = 't-st ok';
        curRow.st.textContent = p.multi ? '已合成' : '已完成';
      }
      timer = setTimeout(step, 120);
    }
    step();
  }

  function stop() {
    if (!running) return;
    running = false;
    if (timer) { clearTimeout(timer); timer = null; }
    var c = pick().filter(function (r) { return !r.done; })[0];
    setState(c ? '已暂停，停在「' + short(c.name) + '」' : '已暂停');
    syncButtons();
  }

  btnParse.addEventListener('click', parse);
  btnStart.addEventListener('click', run);
  btnStop.addEventListener('click', stop);
  btnReset.addEventListener('click', reset);
  btnAll.addEventListener('click', function () {
    if (!parsed || running) return;
    var all = rows.every(function (r) { return r.box.checked; });
    rows.forEach(function (r) { r.box.checked = !all; });
    syncButtons();
  });
  input.addEventListener('keydown', function (e) { if (e.key === 'Enter') parse(); });
  plats.forEach(function (b) {
    b.addEventListener('click', function () {
      if (running) { setState('先点「停止」再换平台'); return; }
      if (b.getAttribute('data-plat') === cur) return;
      usePlat(b.getAttribute('data-plat'));
    });
  });

  usePlat('xiao');
})();
</script>"""

s = s[:start] + JS + s[end:]

s = s.replace('.t-status{min-width:0;color:#8C96A4}',
              '.t-status{min-width:0;color:#8C96A4;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}', 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('patched', len(s))
