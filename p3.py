import io

JS2 = '''
  function reset() {
    if (timer) { clearInterval(timer); timer = null; }
    running = false; parsed = false; rows = []; items = [];
    queue = []; qi = 0; totalMB = 0; doneMB = 0;
    var olds = table.querySelectorAll('.t-row');
    for (var i = 0; i < olds.length; i++) { olds[i].remove(); }
    empty.style.display = '';
    empty.textContent = '还没解析。贴一条' + preset().plat + '的链接，点右边「' + preset().btn + '」。';
    setBar(0); setState('待解析');
    btnStart.disabled = true; btnStop.disabled = true; btnAll.disabled = true;
    btnParse.disabled = false;
    btnParse.textContent = preset().btn;
  }

  function usePlat(key, fill) {
    cur = key;
    plats.forEach(function (b) {
      var on = b.getAttribute('data-plat') === key;
      b.className = 'try-plat' + (on ? ' on' : '');
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (fill) input.value = preset().sample;
    lab.textContent = preset().lab;
  }

  function render(list) {
    empty.style.display = 'none';
    var frag = document.createDocumentFragment(), no = 0;
    list.forEach(function (it, i) {
      var row = document.createElement('div');
      row.className = 't-row' + (it.chap ? ' is-chap' : '');
      if (it.chap) {
        row.innerHTML = '<span class="t-name"><span>' + it.name + '</span></span>' +
          '<span></span><span></span><span></span><span></span>';
        frag.appendChild(row);
        return;
      }
      no++;
      row.innerHTML =
        '<label class="t-name"><input type="checkbox" checked aria-label="选中 ' + it.name + '"><span>' + it.name + '</span></label>' +
        '<span class="t-num">' + String(no).padStart(2, '0') + '</span>' +
        '<span class="t-num">' + it.len + '</span>' +
        '<span class="t-q">' + it.q + '</span>' +
        '<span class="t-st">待下载</span>';
      row.style.animationDelay = (i * 45) + 'ms';
      frag.appendChild(row);
      items.push(it);
      rows.push({ item: it, box: row.querySelector('input'), st: row.querySelector('.t-st'), done: false });
    });
    table.appendChild(frag);
    rows.forEach(function (r) { r.box.addEventListener('change', syncButtons); });
  }

  function left() { return rows.filter(function (r) { return r.box.checked && !r.done; }).length; }

  function syncButtons() {
    btnStart.disabled = !parsed || running || left() === 0;
    btnStop.disabled = !running;
    btnAll.disabled = !parsed || running;
    var all = rows.length && rows.every(function (r) { return r.box.checked; });
    btnAll.textContent = all ? '全不选' : '全选';
  }

  function parse() {
    var key = detect(input.value);
    if (!key) {
      reset();
      empty.style.display = '';
      empty.textContent = '这个链接不认识。现在只吃小鹅通的课程页和腾讯会议的回放页——别的站我解析不了。';
      setState('链接不支持');
      return;
    }
    if (key !== cur) usePlat(key, false);
    reset();

    var url = input.value.trim();
    btnParse.disabled = true;
    setState('正在打开' + preset().plat + '页面…');
    empty.textContent = '正在解析…';
    timer = setTimeout(function () {
      timer = null;
      render(build(key, url));
      parsed = true;
      btnParse.disabled = false;
      btnParse.textContent = '重新解析';
      totalMB = items.reduce(function (a, b) { return a + b.mb; }, 0);
      setState('解析到 ' + items.length + ' ' + preset().unit + ' · 合计 ' + fmtSize(totalMB) + ' · 勾上要下的，点开始下载');
      syncButtons();
    }, 850);
  }
'''
io.open('js2.txt', 'w', encoding='utf-8').write(JS2)
print('js2', len(JS2))
