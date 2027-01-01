/* reLEGENDS COLLECTION – redesign: animace pri scrollu, klikaci bannery serii, karta v uvodu, checklist */
(function () {
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // grafy cen se rozjedou, az jsou videt
  ['hodnota', 'ekonomika'].forEach(function (id) {
    var el = document.getElementById(id);
    if (!el || el.closest('.p1-moved')) return;
    if (!('IntersectionObserver' in window)) { el.classList.add('in'); return; }
    var o = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { el.classList.add('in'); o.disconnect(); } }, { threshold: 0.35 });
    o.observe(el);
  });

  // cely banner serie je klikaci
  document.querySelectorAll('.sr-row[data-href]').forEach(function (r) {
    r.addEventListener('click', function (e) { if (e.target.closest('a')) return; location.href = r.dataset.href; });
  });

  // karta v uvodu: naklapi se za mysi, pri scrollu z ni vyjede auto
  var st = document.getElementById('p1Stage');
  if (st) {
    var hero = document.getElementById('start');
    if (!calm && window.matchMedia('(hover:hover)').matches) {
      hero.addEventListener('mousemove', function (e) {
        var r = st.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        x = Math.max(0, Math.min(1, x)); y = Math.max(0, Math.min(1, y));
        st.style.setProperty('--ry', ((x - 0.5) * 22).toFixed(1) + 'deg');
        st.style.setProperty('--rx', ((0.5 - y) * 16).toFixed(1) + 'deg');
        st.style.setProperty('--gx', (x * 100).toFixed(0) + '%');
        st.style.setProperty('--gy', (y * 100).toFixed(0) + '%');
      });
      hero.addEventListener('mouseleave', function () { st.style.setProperty('--rx', '0deg'); st.style.setProperty('--ry', '0deg'); });
    }
    var tick = false;
    var sc = function () { tick = false; var p = calm ? 0 : Math.max(0, Math.min(1, (window.scrollY - 20) / 240)); st.style.setProperty('--p', p.toFixed(3)); };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(sc); } }, { passive: true });
    sc();
  }

  // checklist Series 02
  var dataEl = document.getElementById('clData');
  if (!dataEl) return;
  var D = JSON.parse(dataEl.textContent), U = D.ui;
  var K = [['base', 'BASE', 'GRID Base'], ['silver', 'SILVER', 'GRID Silver'], ['gold', 'GOLD', 'GRID Gold'],
           ['pole', 'x/10', 'POLE POSITION /10'], ['podium', 'x/3', 'PODIUM Full Art /3'], ['champ', '1/1', 'CHAMPION 1/1']];
  var KEY = 'rl-s02-checklist', have = {};
  try { have = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { have = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(have)); } catch (e) {} }
  var tab = -1, rare = false;
  var tabs = document.querySelector('.cl-tabs'), list = document.getElementById('clList');
  var narrow = window.matchMedia('(max-width:900px)');
  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fmt(t, o) { return t.replace(/\{(\w+)\}/g, function (m, k) { return o[k]; }); }
  function chip(car, k) {
    var id = car.n + '-' + k[0];
    return '<button class="cl-chip cl-cell k-' + k[0] + '" data-id="' + id + '" aria-pressed="' + (!!have[id]) + '" title="' + esc(k[2]) + '" aria-label="' + esc(car.name + ', ' + k[2]) + '">' + k[1] + '</button>';
  }
  function drawTabs() {
    var h = '<button role="tab" aria-selected="' + (tab < 0) + '" data-t="-1">' + esc(U.all) + '</button>';
    D.chapters.forEach(function (c, i) { h += '<button role="tab" aria-selected="' + (tab === i) + '" data-t="' + i + '"><i style="background:' + c.color + '"></i>' + esc(c.name) + '</button>'; });
    tabs.innerHTML = h;
  }
  function drawList() {
    var h = '';
    D.chapters.forEach(function (c, i) {
      if (tab >= 0 && tab !== i) return;
      var cs = D.cars.filter(function (x) { return x.c === i && (!rare || x.v.indexOf('pole') >= 0); });
      if (!cs.length) return;
      var tot = 0, got = 0;
      cs.forEach(function (x) { x.v.forEach(function (v) { tot++; if (have[x.n + '-' + v]) got++; }); });
      h += '<div class="cl-chap"><h3><i style="background:' + c.color + '"></i>' + esc(c.name) + ' <small>' + fmt(U.have, { g: got, t: tot }) + '</small></h3><table class="cl-table"><thead><tr><th>' + esc(U.no) + '</th><th>' + esc(U.car) + '</th>' +
        K.map(function (k) { return '<th>' + k[2].toUpperCase() + '</th>'; }).join('') + '</tr></thead><tbody>';
      cs.forEach(function (x) {
        var r = x.v.indexOf('pole') >= 0;
        h += '<tr class="' + (r ? 'rare' : '') + '"><td class="no">' + (x.n < 10 ? '0' : '') + x.n + '</td><td class="nm">' + esc(x.name) + (r ? '<small>' + esc(U.rare) + '</small>' : '') + '</td>';
        if (narrow.matches) {
          h += '<td class="vs">' + K.filter(function (k) { return x.v.indexOf(k[0]) >= 0; }).map(function (k) { return chip(x, k); }).join('') + '</td>';
        } else {
          h += K.map(function (k) { return '<td>' + (x.v.indexOf(k[0]) < 0 ? '<span class="cl-none" aria-label="' + esc(U.none) + '">—</span>' : chip(x, k)) + '</td>'; }).join('');
        }
        h += '</tr>';
      });
      h += '</tbody></table></div>';
    });
    list.innerHTML = h;
    var n = Object.keys(have).filter(function (k) { return have[k]; }).length;
    document.getElementById('clMine').innerHTML = n ? fmt(U.mine, { n: n }) : esc(U.mine0);
  }
  function drawPuzzle() {
    var h = '';
    for (var i = 1; i <= 9; i++) { var id = 'P' + i; h += '<button data-id="' + id + '" aria-pressed="' + (!!have[id]) + '">' + i + '/9</button>'; }
    document.getElementById('clPuzzle').innerHTML = h;
  }
  function drawChamp() {
    document.getElementById('clChamp').innerHTML = D.champ.map(function (t, i) {
      var id = 'C0' + (i + 1);
      return '<button data-id="' + id + '" aria-pressed="' + (!!have[id]) + '"><b>C0' + (i + 1) + ' · 1/1</b><span>' + esc(t) + '</span></button>';
    }).join('');
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('.cl-tabs button');
    if (t) { tab = +t.dataset.t; drawTabs(); drawList(); return; }
    var b = e.target.closest('[data-id]');
    if (b && b.closest('#seznam,#puzzle,#champion')) {
      var id = b.dataset.id; have[id] = !have[id]; if (!have[id]) delete have[id];
      save(); b.setAttribute('aria-pressed', !!have[id]); drawList();
    }
  });
  document.getElementById('clRare').addEventListener('change', function (e) { rare = e.target.checked; drawList(); });
  if (narrow.addEventListener) narrow.addEventListener('change', drawList);
  drawTabs(); drawList(); drawPuzzle(); drawChamp();
})();

/* Predstaveni vzacnosti Series 02 */
(function () {
  var rs = document.getElementById('rs');
  if (!rs) return;
  rs.classList.add('js');
  var tabs = [].slice.call(rs.querySelectorAll('[role="tab"]'));
  var panels = [].slice.call(rs.querySelectorAll('.rs-panel'));
  var cur = 0;
  function show(i, focus) {
    cur = (i + tabs.length) % tabs.length;
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === cur); t.tabIndex = k === cur ? 0 : -1; });
    panels.forEach(function (p, k) { p.classList.toggle('on', k === cur); });
    if (focus) tabs[cur].focus();
    tabs[cur].scrollIntoView({ block: 'nearest', inline: 'center' });
  }
  tabs.forEach(function (t, k) {
    t.addEventListener('click', function () { show(k); });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); show(cur + 1, true); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(cur - 1, true); }
    });
  });
  [].forEach.call(rs.querySelectorAll('[data-rs]'), function (b) {
    b.addEventListener('click', function () { show(cur + (+b.dataset.rs)); });
  });
})();
