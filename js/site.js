/* Общие функции концепта: шапка, корзина (localStorage), поиск, подбор скраба, меню-превью, рассылка, режим движения. */
(function () {
  var OS = window.OS || { products: {}, icons: {} }, P = OS.products, I = OS.icons;
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return [].slice.call((c || document).querySelectorAll(s)); }
  function eur(v) { return '€' + v.toFixed(2); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // ---------- шапка ----------
  var nav = $('#nav'), hero = $('.hero'), lastY = scrollY, navTick = false, dPan = null;
  function navUpdate() {
    navTick = false; var y = scrollY, hh = hero ? hero.offsetHeight - 72 : 0;
    nav.classList.toggle('is-solid', y > hh || (dPan && !dPan.hidden));
    nav.classList.toggle('is-hidden', y > 300 && y > lastY + 4 && !document.body.classList.contains('lock'));
    if (y < lastY - 4 || y < 300) nav.classList.remove('is-hidden');
    lastY = y;
  }
  addEventListener('scroll', function () { if (!navTick) { navTick = true; requestAnimationFrame(navUpdate); } }, { passive: true });
  function heroInk(s) { nav.style.setProperty('--nav-ink', s.ink); nav.style.setProperty('--nav-acc', s.deep); }
  if (hero && OS.slides) heroInk(OS.slides[0]);
  document.addEventListener('os:slide', function (e) { heroInk(e.detail); });
  // меню «Shop»
  var dBtn = $('.drop__btn'); dPan = $('.drop__panel');
  function drop(on) { if (!dBtn) return; dPan.hidden = !on; dBtn.setAttribute('aria-expanded', on); if (on) { nav.classList.add('is-solid'); if (!(window.Motion && Motion.soft)) dPan.animate([{ opacity: 0, transform: 'translateY(-10px)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: 'cubic-bezier(.22,.8,.26,1)' }); } else navUpdate(); }
  if (dBtn) { dBtn.addEventListener('click', function (e) { e.stopPropagation(); drop(dPan.hidden); });
    document.addEventListener('click', function (e) { if (!dPan.hidden && !e.target.closest('.drop')) drop(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !dPan.hidden) { drop(false); dBtn.focus(); } }); }
  navUpdate();
  // фон из пятен не нужен, пока баннер закрывает экран
  var fx = $('.bgfx');
  if (fx && hero && 'IntersectionObserver' in window) new IntersectionObserver(function (es) { fx.classList.toggle('is-off', es[0].intersectionRatio > .97); }, { threshold: [.9, .97, 1] }).observe(hero);

  // ---------- слои поверх: корзина, поиск, меню ----------
  var scrim = $('.scrim'), openEl = null, opener = null;
  function open(id, from) {
    close(); var el = document.getElementById(id === 'menu' ? 'm-menu' : id); if (!el) return;
    openEl = el; opener = from || null; el.hidden = false; document.body.classList.add('lock'); document.body.style.overflow = 'hidden';
    if (id !== 'menu') scrim.hidden = false;
    if (id === 'menu') { var b = $('.nav__menu'); b.setAttribute('aria-expanded', 'true'); b.querySelector('span').textContent = 'Close'; nav.classList.remove('is-hidden'); }
    if (id === 'search') { var inp = $('#search input'); inp.value = ''; renderSearch(''); setTimeout(function () { inp.focus(); }, 30); }
    if (id === 'bag') { renderBag(); setTimeout(function () { $('#bag .x').focus(); }, 30); }
    if (!(window.Motion && Motion.soft)) el.animate(id === 'bag' ? [{ transform: 'translateX(40px)', opacity: 0 }, { transform: 'none', opacity: 1 }] : [{ transform: 'translateY(-16px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 320, easing: 'cubic-bezier(.22,.8,.26,1)' });
  }
  function close() {
    if (!openEl) return;
    openEl.hidden = true; scrim.hidden = true; document.body.classList.remove('lock'); document.body.style.overflow = '';
    if (openEl.id === 'm-menu') { var b = $('.nav__menu'); b.setAttribute('aria-expanded', 'false'); b.querySelector('span').textContent = 'Menu'; }
    openEl = null; if (opener) { opener.focus(); opener = null; }
  }
  document.addEventListener('click', function (e) {
    var o = e.target.closest('[data-open]');
    if (o) { var id = o.getAttribute('data-open'); if (id === 'menu' && openEl && openEl.id === 'm-menu') close(); else open(id, o); return; }
    if (e.target.closest('[data-close]') || e.target === scrim) { close(); return; }
    if (openEl && openEl.id === 'm-menu' && e.target.closest('#m-menu a')) { opener = null; close(); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); var r = $('.ritual.is-open'); if (r) $('.ritual__bar').click(); } });

  // ---------- корзина ----------
  var KEY = 'os-bag', bag = [];
  try { bag = JSON.parse(localStorage.getItem(KEY) || '[]').filter(function (x) { return P[x.h]; }); } catch (e) { bag = []; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(bag)); } catch (e) {} count(); }
  function count() {
    var n = bag.reduce(function (s, x) { return s + x.q; }, 0), c = $('[data-count]'), b = $('.nav__bag');
    c.textContent = n; b.setAttribute('aria-label', 'Bag, ' + n + ' item' + (n === 1 ? '' : 's'));
    c.classList.add('is-bump'); setTimeout(function () { c.classList.remove('is-bump'); }, 260);
  }
  function add(hs, label) {
    hs.forEach(function (h) { var it = bag.filter(function (x) { return x.h === h; })[0]; if (it) it.q++; else bag.push({ h: h, q: 1 }); });
    save(); toast(label ? 'Added ' + label.toLowerCase() + ': ' + hs.length + ' item' + (hs.length > 1 ? 's' : '') : 'Added ' + (hs.length > 1 ? hs.length + ' × ' : '') + P[hs[0]].n);
    if (openEl && openEl.id === 'bag') renderBag();
  }
  function renderBag() {
    var ul = $('.drawer__list'), sum = 0;
    ul.innerHTML = bag.map(function (x) {
      var p = P[x.h]; sum += p.p * x.q;
      return '<li><img src="' + p.i + '" alt=""><p><a href="p/' + x.h + '.html">' + esc(p.n) + '</a><small>' + eur(p.p) + '</small></p><div class="qty" data-h="' + x.h + '"><button type="button" data-q="-1" aria-label="One less ' + esc(p.n) + '">' + I.minus + '</button><b>' + x.q + '</b><button type="button" data-q="1" aria-label="One more ' + esc(p.n) + '">' + I.plus + '</button></div></li>';
    }).join('');
    $('.drawer__empty').hidden = bag.length > 0; $('[data-sum]').textContent = eur(sum);
  }
  $('.drawer__list').addEventListener('click', function (e) {
    var b = e.target.closest('[data-q]'); if (!b) return;
    var h = b.parentNode.getAttribute('data-h'), it = bag.filter(function (x) { return x.h === h; })[0]; if (!it) return;
    it.q += +b.getAttribute('data-q'); if (it.q < 1) bag.splice(bag.indexOf(it), 1);
    save(); renderBag();
  });
  document.addEventListener('click', function (e) { var b = e.target.closest('[data-add]'); if (b) add([b.getAttribute('data-add')]); });
  window.Bag = { add: add };
  count(); $('[data-count]').classList.remove('is-bump');

  var tEl = $('.toast'), tT = 0;
  function toast(msg) {
    tEl.innerHTML = (I.check || '') + esc(msg); tEl.hidden = false; clearTimeout(tT);
    if (!(window.Motion && Motion.soft)) tEl.animate([{ opacity: 0, transform: 'translate(-50%,16px)' }, { opacity: 1, transform: 'translate(-50%,0)' }], { duration: 300, easing: 'cubic-bezier(.22,.8,.26,1)' });
    tT = setTimeout(function () { tEl.hidden = true; }, 2600);
  }

  // ---------- поиск ----------
  var TYPE = OS.types || {};
  function renderSearch(q) {
    var t = q.toLowerCase().trim().split(/\s+/).filter(Boolean), out = [];
    Object.keys(P).forEach(function (h) {
      var p = P[h], hay = (p.n + ' ' + TYPE[p.t] + ' ' + (p.c || '') + ' ' + h.replace(/-/g, ' ')).toLowerCase();
      if (t.every(function (w) { return hay.indexOf(w) >= 0; })) out.push(h);
    });
    $('.search__list').innerHTML = out.slice(0, 12).map(function (h) {
      var p = P[h]; return '<li><img src="' + p.i + '" alt=""><p><a href="p/' + h + '.html">' + esc(p.n) + '</a><small>' + TYPE[p.t] + (p.c ? ' · ' + esc(p.c) : '') + ' · ' + eur(p.p) + '</small></p><button class="add" type="button" data-add="' + h + '" aria-label="Add ' + esc(p.n) + ' to bag">' + I.plus + 'Add</button></li>';
    }).join('') || '<li class="search__none">Nothing found. Try “sugar”, “salt”, “coconut” or “mist”.</li>';
  }
  var sIn = $('#search input'); if (sIn) sIn.addEventListener('input', function () { renderSearch(sIn.value); });

  // ---------- подбор скраба ----------
  var fq = $('.finder__q');
  if (fq) {
    var why = JSON.parse($('.finder__why').getAttribute('data-why')), cards = $$('.finder__grid .card');
    function apply(first) {
      var need = fq.querySelector('input[name=need]:checked').value, base = fq.querySelector('input[name=base]:checked').value, k = 0;
      $$('.opt', fq).forEach(function (o) { o.classList.toggle('is-on', o.querySelector('input').checked); });
      cards.forEach(function (c) {
        var ok = c.getAttribute('data-need') === need && (base === 'any' || c.getAttribute('data-base') === base);
        c.hidden = !ok;
        if (ok && !first && !(window.Motion && Motion.soft)) c.animate([{ opacity: 0, transform: 'translateY(18px)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: k * 45, easing: 'cubic-bezier(.22,.8,.26,1)', fill: 'backwards' });
        if (ok) k++;
      });
      $('.finder__why span').textContent = why[need];
      $('[data-found]').textContent = k ? k + (k === 1 ? ' scrub matches.' : ' scrubs match.') : 'No scrub with this base here: try “Any base”.';
    }
    fq.addEventListener('change', function () { apply(false); }); apply(true);
  }
  // ссылки «Scrubs for dry skin» в баннере выбирают потребность
  $$('.slide__cta .lnk[href="#finder"]').forEach(function (a) {
    a.addEventListener('click', function () {
      var t = a.textContent.toLowerCase(), map = { dull: 'dull', rough: 'rough', dry: 'dry', seasonal: 'season' };
      Object.keys(map).forEach(function (k) { if (t.indexOf(k) >= 0) { var r = fq && fq.querySelector('input[value=' + map[k] + ']'); if (r) { r.checked = true; fq.dispatchEvent(new Event('change')); } } });
    });
  });

  // ---------- меню: сцены категорий собираются по скроллу ----------
  var cats = $$('.cat');
  if (cats.length && !(window.Motion && Motion.soft)) {
    var cTick = false;
    function ease(x) { x = x < 0 ? 0 : x > 1 ? 1 : x; return 1 - Math.pow(1 - x, 3); }
    function catUpdate() {
      cTick = false; var vh = innerHeight, ps = cats.map(function (c) { return (vh - c.getBoundingClientRect().top) / vh; });
      cats.forEach(function (c, i) {
        var p = ps[i], cover = i < cats.length - 1 ? Math.max(0, Math.min(1, ps[i + 1])) : 0;
        if (p < -.2) return;
        c.classList.toggle('is-covered', cover >= 1);
        c.style.setProperty('--e', ease((p - .18) / .78).toFixed(3));
        c.style.setProperty('--t', ease((p - .5) / .5).toFixed(3));
        c.style.setProperty('--cover', cover.toFixed(3));
      });
    }
    addEventListener('scroll', function () { if (!cTick) { cTick = true; requestAnimationFrame(catUpdate); } }, { passive: true });
    addEventListener('resize', catUpdate); catUpdate();
  }

  // ---------- рассылка (концепт) ----------
  var cf = $('.club__form');
  if (cf) cf.addEventListener('submit', function (e) {
    e.preventDefault(); var m = cf.querySelector('input'), msg = cf.querySelector('.club__msg'), ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m.value.trim());
    msg.classList.toggle('is-ok', ok); msg.classList.toggle('is-err', !ok);
    msg.innerHTML = (ok ? I.check + 'Looks good. In the real store you would now be on the list; this concept sends nothing.' : I.x + 'Please check the email address.');
    if (!ok) m.focus();
  });

  // ---------- страница товара: количество и «в корзину» ----------
  var buy = $('[data-buy]');
  if (buy) {
    var qi = buy.querySelector('input');
    buy.addEventListener('click', function (e) { var b = e.target.closest('[data-q]'); if (b) qi.value = Math.max(1, Math.min(20, (+qi.value || 1) + (+b.getAttribute('data-q')))); });
    buy.addEventListener('submit', function (e) { e.preventDefault(); var h = buy.getAttribute('data-buy'), n = +qi.value || 1, hs = []; while (n--) hs.push(h); add(hs, n === 0 && hs.length > 1 ? null : null); });
  }
  var cfm = $('.cform');
  if (cfm) cfm.addEventListener('submit', function (e) {
    e.preventDefault(); var m = cfm.querySelector('input'), t = cfm.querySelector('textarea'), msg = cfm.querySelector('.club__msg'), ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m.value.trim()) && t.value.trim().length > 4;
    msg.classList.toggle('is-ok', ok); msg.classList.toggle('is-err', !ok);
    msg.innerHTML = ok ? I.check + 'Looks good. The real store would send this; the concept sends nothing.' : I.x + 'Please add a valid email and a short message.';
  });

  // ---------- режим движения ----------
  var mb = $('[data-motion]');
  if (mb && window.Motion) { mb.querySelector('span').textContent = Motion.soft ? 'Full motion' : 'Reduce motion'; mb.addEventListener('click', function () { Motion.setReduced(!Motion.soft); }); }
})();
