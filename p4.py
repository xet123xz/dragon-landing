import io

JS3 = '''
  function run() {
    if (running || !parsed) return;
    var picked = rows.filter(function (r) { return r.box.checked && !r.done; });
    if (!picked.length) { setState('先勾几个'); return; }
    running = true; syncButtons();
    queue = picked.map(function (r) { return r.item; });
    qi = 0;
    totalMB = rows.filter(function (r) { return r.box.checked; })
                 .reduce(function (a, r) { return a + r.item.mb; }, 0);
    doneMB = rows.filter(function (r) { return r.box.checked && r.done; })
                 .reduce(function (a, r) { return a + r.item.mb; }, 0);
    startedAt = Date.now(); last = startedAt;
    timer = setInterval(step, 120);
  }

  function step() {
    var now = Date.now(), dt = Math.min(0.5, (now - last) / 1000);
    last = now;
    var it = queue[qi];
    if (!it) { finish(); return; }

    var row = rows.filter(function (r) { return r.item === it; })[0];
    var speed = 13 + Math.random() * 9;
    it.loaded = Math.min(it.mb, it.loaded + speed * dt);
    var pct = it.loaded / it.mb * 100;

    row.st.className = 't-st ing';
    row.st.textContent = (preset().multi ? (pct < 45 ? '拉流 1/2' : '拉流 2/2') : Math.round(pct) + '%');

    var gotMB = doneMB + it.loaded;
    setBar(gotMB / totalMB * 100);
    var leftMB = totalMB - gotMB;
    setState('正在下载 ' + (qi + 1) + '/' + queue.length + ' · ' + fmtSize(gotMB) + ' / ' + fmtSize(totalMB) +
      ' · ' + speed.toFixed(1) + ' MB/s · 剩 ' + fmtEta(leftMB / speed) + ' · ' + it.name);

    if (it.loaded >= it.mb) {
      row.done = true;
      row.st.className = 't-st ok';
      row.st.textContent = preset().multi ? '已合成' : '已完成';
      doneMB += it.mb;
      qi++;
      if (qi >= queue.length) finish();
    }
  }

  function finish() {
    if (timer) { clearInterval(timer); timer = null; }
    running = false;
    setBar(100);
    var used = (Date.now() - startedAt) / 1000;
    setState('完成 ' + queue.length + ' ' + preset().unit + ' · ' + fmtSize(totalMB) + ' · 用时 ' + fmtEta(used));
    syncButtons();
  }

  function stop() {
    if (!running) return;
    if (timer) { clearInterval(timer); timer = null; }
    running = false;
    var it = queue[qi];
    setState(it ? '已暂停 · 已下 ' + fmtSize(doneMB + it.loaded) + ' / ' + fmtSize(totalMB) : '已暂停');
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
  input.addEventListener('input', function () {
    var k = detect(input.value);
    if (k && k !== cur && !running) usePlat(k, false);
  });
  plats.forEach(function (b) {
    b.addEventListener('click', function () {
      if (running) { setState('先点「停止」再换平台'); return; }
      if (b.getAttribute('data-plat') === cur && !parsed) return;
      usePlat(b.getAttribute('data-plat'), true);
      reset();
    });
  });

  usePlat('xiao', true);
  reset();
})();
</script>'''
io.open('js3.txt', 'w', encoding='utf-8').write(JS3)
print('js3', len(JS3))
