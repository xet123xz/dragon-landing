import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

if 'tryParse' in s:
    print('already patched')
    raise SystemExit(0)

CSS = """
/* ---------- try: 可点的模拟界面 ---------- */
.try-win{border:1px solid rgba(255,255,255,.1);border-radius:14px;overflow:hidden;
  background:linear-gradient(180deg,#171A20,#12151A);
  box-shadow:0 40px 90px -44px rgba(0,0,0,.95),0 0 0 1px rgba(255,255,255,.03) inset}
.try-bar{display:flex;align-items:center;gap:7px;height:42px;padding:0 16px;
  border-bottom:1px solid rgba(255,255,255,.07);background:#1B1F26;font-size:13px;color:#C9D2E0}
.try-bar i{width:10px;height:10px;border-radius:50%;background:#3A414C}
.try-bar i:nth-child(1){background:#E5695C}.try-bar i:nth-child(2){background:#D9A94A}.try-bar i:nth-child(3){background:#4FAE72}
.try-bar span{margin-inline-start:8px;font-weight:600}
.try-bar em{margin-inline-start:10px;font-style:normal;font-size:11.5px;color:#77808D;
  border:1px solid rgba(255,255,255,.1);border-radius:6px;padding:1px 7px}
.try-badge{margin-inline-start:auto;font-size:11.5px;color:#9CC0FF;border:1px solid rgba(91,140,255,.45);
  background:rgba(91,140,255,.12);border-radius:999px;padding:2px 9px}
.try-body{display:grid;grid-template-columns:150px minmax(0,1fr);min-height:372px}
.try-side{padding:16px 10px;border-right:1px solid rgba(255,255,255,.07);background:#14171D}
.try-side b{display:block;font-size:13px;font-weight:500;color:#8E97A4;padding:9px 12px;border-radius:8px;margin-block-end:4px}
.try-side b.on{color:#EAF0F8;background:rgba(255,255,255,.07);box-shadow:inset 2px 0 0 #5B8CFF}
.try-main{padding:18px 20px 16px;display:grid;gap:14px;align-content:start}
.try-link{display:flex;align-items:center;gap:10px;font-size:13px}
.t-lab{color:#79828F;white-space:nowrap}
.t-input{flex:1;min-width:0;font:inherit;font-size:13px;color:#C3CBD8;background:#1B1F26;
  border:1px solid rgba(255,255,255,.09);border-radius:8px;padding:9px 12px}
.t-input:focus-visible{border-color:rgba(91,140,255,.55)}
.t-mini{font:inherit;font-size:12.5px;color:#A9B3C1;background:transparent;border:1px solid rgba(255,255,255,.12);
  border-radius:8px;padding:8px 12px;white-space:nowrap;transition:border-color .2s,color .2s}
.t-mini:hover{color:#E7EDF6;border-color:rgba(255,255,255,.24)}
.t-mini[disabled]{opacity:.45;cursor:not-allowed}
.try-tools{display:flex;align-items:center;gap:10px;font-size:13px;flex-wrap:wrap}
.t-pri{font:inherit;font-size:13px;font-weight:600;color:#fff;background:#2F7BF6;border:0;border-radius:8px;
  padding:9px 18px;box-shadow:0 8px 20px -10px rgba(47,123,246,.95);transition:filter .2s,opacity .2s}
.t-pri:hover{filter:brightness(1.08)}
.t-pri[disabled]{opacity:.45;cursor:not-allowed;filter:none}
.t-stop{font:inherit;font-size:13px;color:#FF7A6E;background:transparent;border:1px solid rgba(255,122,110,.35);
  border-radius:8px;padding:9px 14px;transition:background .2s}
.t-stop:hover{background:rgba(255,122,110,.1)}
.t-stop[disabled]{opacity:.35;cursor:not-allowed;background:transparent}
.t-ghost{font:inherit;font-size:13px;color:#98A2B0;background:transparent;border:0;padding:9px 6px}
.t-ghost:hover{color:#E7EDF6}
.t-ghost[disabled]{opacity:.4;cursor:not-allowed}
.t-save{margin-inline-start:auto;font-size:12.5px;color:#7D8794}
.t-head,.t-row{display:grid;grid-template-columns:minmax(0,1fr) 52px 44px 66px 64px 104px;align-items:center;gap:8px}
.t-head{font-size:12px;color:#6F7885;padding:9px 4px;letter-spacing:.04em;border-block-end:1px solid rgba(255,255,255,.07)}
.t-row{font-size:13px;color:#D7DDE7;padding:9px 4px;border-block-end:1px solid rgba(255,255,255,.05);
  animation:tryIn .32s var(--ease) both}
@keyframes tryIn{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:none}}
.t-name{display:flex;align-items:center;gap:9px;min-width:0;cursor:pointer}
.t-name input{appearance:none;-webkit-appearance:none;margin:0;width:15px;height:15px;flex:none;border-radius:4px;
  border:1px solid rgba(255,255,255,.28);background:transparent;position:relative;cursor:pointer;transition:.15s}
.t-name input:checked{background:#2F7BF6;border-color:#2F7BF6}
.t-name input:checked::after{content:"";position:absolute;inset:2px 2px 3px;border:solid #fff;border-width:0 0 2px 2px;
  transform:rotate(-45deg) scale(.85)}
.t-name span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.t-num{color:#8A93A0;font-variant-numeric:tabular-nums;font-size:12.5px}
.t-q{color:#8A93A0;font-size:12.5px}
.t-st{font-size:12.5px;color:#98A2B0;display:inline-flex;align-items:center;gap:6px}
.t-st::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor;opacity:.85}
.t-st.ok{color:#5FD3A0}.t-st.ing{color:#79B0FF}
.t-row.is-chap{border:0;padding-block:14px 6px;font-size:13px;color:#E4EAF3;font-weight:600;
  background:linear-gradient(90deg,rgba(255,255,255,.05),transparent 62%)}
.t-row.is-chap .t-num,.t-row.is-chap .t-q,.t-row.is-chap .t-st{display:none}
.t-empty{margin:0;padding:34px 4px;font-size:13px;color:#79828F}
.try-foot{display:flex;align-items:center;gap:12px;font-size:12.5px;color:#79828F;margin-block-start:4px}
.t-prog{flex:1;height:6px;border-radius:999px;background:rgba(255,255,255,.09);overflow:hidden}
.t-prog i{display:block;height:100%;width:0%;border-radius:999px;
  background:linear-gradient(90deg,#2F7BF6,#6FA2FF);transition:width .18s linear}
.t-status{min-width:0;color:#8C96A4}
.try-note{margin-block-start:14px;font-size:.8125rem;color:var(--ink-3)}
@media (max-width:760px){
  .try-body{grid-template-columns:1fr}
  .try-side{display:none}
  .try-main{padding:14px}
  .t-head,.t-row{grid-template-columns:minmax(0,1fr) 44px 88px}
  .t-head span:nth-child(3),.t-head span:nth-child(5),.t-row .t-num:nth-of-type(2),.t-row .t-q{display:none}
  .t-save{display:none}
}
</style>
"""

HTML = """
  <section class="sec" id="try" aria-labelledby="try-title">
    <div class="shell">
      <div class="sec-head reveal">
        <h2 id="try-title">先点两下，再决定装不装</h2>
        <p class="lead">这个能点。解析、勾选、下载都在真跑，只是跑的是一份假课程——装了以后换成你自己的链接。</p>
      </div>

      <div class="try reveal">
        <div class="try-win">
          <div class="try-bar">
            <i></i><i></i><i></i><span>Dragon 课程下载器</span><em>1.1.58</em>
            <span class="try-badge">网页演示 · 不下载真视频</span>
          </div>
          <div class="try-body">
            <aside class="try-side">
              <b class="on">小鹅通</b>
              <b>腾讯会议</b>
            </aside>
            <div class="try-main">
              <div class="try-link">
                <span class="t-lab">课程链接</span>
                <input class="t-input" id="tryUrl" type="text" spellcheck="false"
                  value="https://app.xiaoe-tech.com/course_detail/2_60b1c9a8e4b0a1f3c" aria-label="课程链接（演示用）">
                <button class="t-mini" id="tryParse" type="button">解析课程目录</button>
              </div>
              <div class="try-tools">
                <button class="t-pri" id="tryStart" type="button" disabled>开始下载</button>
                <button class="t-stop" id="tryStop" type="button" disabled>停止</button>
                <button class="t-ghost" id="tryAll" type="button" disabled>全选</button>
                <button class="t-ghost" id="tryReset" type="button">重置</button>
                <span class="t-save">保存到 D 盘 · 课程备份</span>
              </div>
              <div class="try-table" id="tryTable">
                <div class="t-head"><span>章节 / 课时</span><span>选</span><span>#</span><span>时长</span><span>清晰度</span><span>状态</span></div>
                <p class="t-empty" id="tryEmpty">还没解析。点右边那个「解析课程目录」。</p>
              </div>
              <div class="try-foot">
                <span class="t-prog"><i id="tryBar"></i></span>
                <span class="t-status" id="tryStatus">待解析</span>
              </div>
            </div>
          </div>
        </div>
        <p class="try-note">这是网页里的模拟：链接是假的，不会真去下载，进度是脚本跑的。真软件里走的是真接口，落的是真 mp4。</p>
      </div>
    </div>
  </section>

"""

JS = """
<script>
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var table = $('tryTable'), empty = $('tryEmpty'), bar = $('tryBar'), statusEl = $('tryStatus');
  var btnParse = $('tryParse'), btnStart = $('tryStart'), btnStop = $('tryStop');
  var btnAll = $('tryAll'), btnReset = $('tryReset'), input = $('tryUrl');

  var LESSONS = [
    { chap: true, name: '第一章 · 先把概念理清' },
    { name: '01 课程导论与学习方法', len: '22:14', q: '原画' },
    { name: '02 数据分析思维框架', len: '38:02', q: '原画' },
    { name: '03 Excel 函数与透视表实战', len: '45:10', q: '原画' },
    { chap: true, name: '第二章 · 上手做一遍' },
    { name: '04 图表可视化入门', len: '31:25', q: '原画' },
    { name: '05 SQL 取数与指标口径', len: '52:08', q: '原画' },
    { name: '06 作业点评与真题回放', len: '1:12:40', q: '原画' },
    { name: '07 结课项目：一份完整分析报告', len: '28:36', q: '高画' }
  ];

  var rows = [], parsed = false, running = false, timer = null;

  function setBar(p) { bar.style.width = Math.max(0, Math.min(100, p)).toFixed(1) + '%'; }
  function setState(t) { statusEl.textContent = t; }
  function short(n) { var i = n.indexOf(' '); return i < 0 ? n : n.slice(i + 1); }

  function reset() {
    if (timer) { clearTimeout(timer); timer = null; }
    running = false; parsed = false; rows = [];
    var olds = table.querySelectorAll('.t-row');
    for (var i = 0; i < olds.length; i++) { olds[i].remove(); }
    empty.style.display = '';
    empty.textContent = '还没解析。点右边那个「解析课程目录」。';
    setBar(0); setState('待解析');
    btnStart.disabled = true; btnStop.disabled = true; btnAll.disabled = true;
    btnParse.disabled = false;
  }

  function buildRows() {
    empty.style.display = 'none';
    var frag = document.createDocumentFragment(), no = 0;
    LESSONS.forEach(function (it, i) {
      var row = document.createElement('div');
      row.className = 't-row' + (it.chap ? ' is-chap' : '');
      if (it.chap) {
        row.innerHTML = '<span class="t-name"><span>' + it.name + '</span></span>' +
          '<span></span><span></span><span></span><span></span><span></span>';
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
    setState('正在读取课程页…');
    empty.textContent = '正在解析…';
    timer = setTimeout(function () {
      buildRows();
      parsed = true;
      btnParse.disabled = false;
      btnParse.textContent = '重新解析';
      setState('解析到 7 节 · 合计 4 小时 16 分 · 勾上要下的，点开始下载');
      syncButtons();
    }, 1100);
  }

  function run() {
    if (running || !parsed) return;
    if (left() === 0) { setState('先勾几节课'); return; }
    running = true; syncButtons();
    var total = pick().length;
    var finished = pick().filter(function (r) { return r.done; }).length;

    function step() {
      var cur = pick().filter(function (r) { return !r.done; })[0];
      if (!cur) {
        running = false;
        setBar(100);
        setState('完成 ' + total + ' 节 · 用时 1 分 38 秒（演示）');
        syncButtons();
        return;
      }
      if (cur.pct == null) cur.pct = 0;
      cur.pct = Math.min(100, cur.pct + 6 + Math.random() * 9);
      cur.st.className = 't-st ing';
      cur.st.textContent = '下载中 ' + Math.round(cur.pct) + '%';
      setBar(((finished + cur.pct / 100) / total) * 100);
      setState('正在下载 · ' + short(cur.name) + ' · ' + Math.round(cur.pct) + '% · 还剩 ' + (total - finished) + ' 节');
      if (cur.pct >= 100) {
        cur.done = true; finished++;
        cur.st.className = 't-st ok';
        cur.st.textContent = '已完成';
      }
      timer = setTimeout(step, 120);
    }
    step();
  }

  function stop() {
    if (!running) return;
    running = false;
    if (timer) { clearTimeout(timer); timer = null; }
    var cur = pick().filter(function (r) { return !r.done; })[0];
    setState(cur ? '已暂停，停在「' + short(cur.name) + '」' : '已暂停');
    syncButtons();
  }

  btnParse.addEventListener('click', parse);
  btnStart.addEventListener('click', run);
  btnStop.addEventListener('click', stop);
  btnReset.addEventListener('click', function () { btnParse.textContent = '解析课程目录'; reset(); });
  btnAll.addEventListener('click', function () {
    if (!parsed || running) return;
    var all = rows.every(function (r) { return r.box.checked; });
    rows.forEach(function (r) { r.box.checked = !all; });
    syncButtons();
  });
  input.addEventListener('keydown', function (e) { if (e.key === 'Enter') parse(); });
})();
</script>
"""

assert '</style>' in s
s = s.replace('</style>', CSS, 1)

anchor = '  <!-- 6 价格 -->'
assert anchor in s
s = s.replace(anchor, HTML + anchor, 1)

assert '<a href="#demos">演示</a>' in s
s = s.replace('<a href="#demos">演示</a>', '<a href="#demos">演示</a>\n      <a href="#try">试用</a>', 1)

assert '</body>' in s
s = s.replace('</body>', JS + '</body>', 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('patched', len(s))
