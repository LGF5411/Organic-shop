/* Баннер «Витрина десертов»: смена слайда = сироп нового цвета стекает сверху (≤0,56 с), банка падает на место,
   ингредиенты «выкладываются» как топпинги. Автопрокрутка 6,5 с с паузой при наведении, фокусе, открытом окне и вне экрана. */
(function () {
  var hero = document.querySelector('.hero'); if (!hero || !window.OS) return;
  var D = OS.slides, N = D.length, root = document.documentElement;
  var soft = root.classList.contains('motion-soft');
  function $$(s, c) { return [].slice.call((c || hero).querySelectorAll(s)); }
  var comps = $$('.comp'), slides = $$('.slide'), sets = $$('.set'), words = $$('.hero__word'), tabs = $$('.tab');
  var bks = []; $$('.bk').forEach(function (b) { bks[+b.getAttribute('data-i')] = b; });
  var stage = hero.querySelector('.hero__stage'), syrup = hero.querySelector('.hero__syrup'), grad = syrup.querySelector('radialGradient'), stH = syrup.querySelector('.sy-h'), stB = syrup.querySelector('.sy-b');
  var ritual = hero.querySelector('.ritual'), bar = hero.querySelector('.ritual__bar'), countEl = hero.querySelector('[data-cur]');
  var cur = 0, live = [], prog = null, DUR = 6500, paused = {}, inView = true, pourId = 0;

  // пружина через linear(): x(t) = 1 − e^(−ζωt)(cos ω_d t + ζ/√(1−ζ²) sin ω_d t)
  var canLinear = window.CSS && CSS.supports && CSS.supports('animation-timing-function', 'linear(0, 1)');
  function spring(z, w, n) {
    var wd = w * Math.sqrt(1 - z * z), k = z / Math.sqrt(1 - z * z), s = [];
    for (var i = 0; i <= n; i++) { var t = i / n; s.push((1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + k * Math.sin(wd * t))).toFixed(4)); }
    s[n] = '1'; return 'linear(' + s.join(',') + ')';
  }
  var SP_JAR = canLinear ? spring(.66, 11.5, 40) : 'cubic-bezier(.3,1.3,.6,1)';
  var SP_PC = canLinear ? spring(.5, 13, 46) : 'cubic-bezier(.3,1.5,.6,1)';
  var SP_TX = canLinear ? spring(.8, 10, 32) : 'cubic-bezier(.2,.9,.3,1.04)';

  function anim(el, kf, o) {
    var a = el.animate(kf, o); live.push(a);
    a.finished.then(drop, drop); function drop() { var i = live.indexOf(a); if (i >= 0) live.splice(i, 1); }
    return a;
  }
  function finishAll() { live.slice().forEach(function (a) { try { a.finish(); } catch (e) { a.cancel(); } }); }
  // уходящий элемент: дождаться анимаций, спрятать, снять заливку
  function retire(el, list) {
    el.classList.remove('is-cur'); el.classList.add('is-out');
    var done = function () { if (!el.classList.contains('is-cur')) el.classList.remove('is-out'); list.forEach(function (a) { a.cancel(); }); };
    Promise.all(list.map(function (a) { return a.finished; })).then(done, done);
  }

  // ---------- сироп: маска с каплями под текущий размер ----------
  function rand(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  function drip() {
    var W = hero.clientWidth, H = hero.clientHeight, Dp = Math.round(Math.min(230, Math.max(110, H * .19))), r = rand(11);
    var d = 'M0 0H' + W + 'V' + H, x = W - 10 - r() * 40;
    while (x > 30) {
      var w = Math.max(20, Math.min(66, W * .034)) * (.65 + r() * .7), len = Dp * (.22 + r() * .78), nk = w * .17;
      var xr = x, xl = x - w, rr = (w - 2 * nk) / 2, R = rr * 1.16, yb = H + len - R;
      d += 'H' + (xr + 7).toFixed(1) + 'C' + xr.toFixed(1) + ' ' + H + ' ' + (xr - nk).toFixed(1) + ' ' + (H + 5) + ' ' + (xr - nk).toFixed(1) + ' ' + (H + 16) +
        'V' + yb.toFixed(1) + 'A' + R.toFixed(1) + ' ' + R.toFixed(1) + ' 0 1 1 ' + (xl + nk).toFixed(1) + ' ' + yb.toFixed(1) +
        'V' + (H + 16) + 'C' + (xl + nk).toFixed(1) + ' ' + (H + 5) + ' ' + xl.toFixed(1) + ' ' + H + ' ' + (xl - 7).toFixed(1) + ' ' + H;
      x = xl - 26 - r() * Math.max(50, W / 10);
    }
    d += 'H0Z';
    syrup.setAttribute('viewBox', '0 0 ' + W + ' ' + (H + Dp));
    syrup.querySelector('.sy-main').setAttribute('d', d); syrup.querySelector('.sy-shade').setAttribute('d', d);
    hero.style.setProperty('--drip', Dp + 'px');
    var hx = stage.offsetLeft + stage.offsetWidth / 2, hy = stage.offsetTop + stage.offsetHeight / 2;
    hero.style.setProperty('--hx', hx + 'px'); hero.style.setProperty('--hy', hy + 'px');
    grad.setAttribute('cx', hx); grad.setAttribute('cy', hy); grad.setAttribute('r', stage.offsetWidth * .64);
  }
  function setBg(s) { hero.style.setProperty('--h-bg', s.bg); hero.style.setProperty('--h-halo', s.halo); }
  function pour(s) {
    var id = ++pourId;
    if (soft) { setBg(s); return; }
    stH.setAttribute('stop-color', s.halo); stB.setAttribute('stop-color', s.bg);
    syrup.style.visibility = 'visible';
    var h = syrup.getBoundingClientRect().height, a = anim(syrup, [{ transform: 'translate3d(0,' + (-h) + 'px,0)' }, { transform: 'translate3d(0,0,0)' }], { duration: 560, easing: 'cubic-bezier(.55,.04,.2,1)' });
    var done = function () { setBg(s); if (id === pourId) syrup.style.visibility = 'hidden'; };
    a.finished.then(done, done);
  }

  // ---------- композиция: банка и топпинги ----------
  function vec(p, i) {
    var x = +p.getAttribute('data-cx'), y = +p.getAttribute('data-cy'), l = Math.hypot(x, y) || 1;
    return { x: x / l, y: y / l, r: (i % 2 ? 1 : -1) * (14 + (i * 7) % 16) };
  }
  function compOut(c) {
    var S = stage.offsetWidth, list = [];
    $$('.pc', c).forEach(function (p, i) {
      if (p.classList.contains('pc--main')) list.push(anim(p, [{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translate3d(0,' + S * .04 + 'px,0) scale(.94)' }], { duration: 150, easing: 'cubic-bezier(.5,0,.8,.2)', fill: 'forwards' }));
      else { var v = vec(p, i); list.push(anim(p, [{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translate3d(' + v.x * S * .16 + 'px,' + v.y * S * .16 + 'px,0) rotate(' + v.r + 'deg) scale(.6)' }], { duration: 260, easing: 'cubic-bezier(.5,0,.85,.25)', fill: 'forwards' })); }
    });
    list.push(anim(c.querySelector('.comp__shadow'), [{ opacity: 1 }, { opacity: 0 }], { duration: 200, fill: 'forwards' }));
    retire(c, list);
  }
  function compIn(c) {
    c.classList.add('is-cur');
    var S = stage.offsetWidth, main = c.querySelector('.pc--main');
    anim(main, [{ transform: 'translate3d(0,' + (-S * .09) + 'px,0) scale(1.05)' }, { transform: 'none' }], { duration: 560, delay: 120, easing: SP_JAR, fill: 'backwards' });
    anim(main, [{ opacity: 0 }, { opacity: 1 }], { duration: 150, delay: 125, fill: 'backwards' });
    anim(c.querySelector('.comp__shadow'), [{ opacity: 0, transform: 'translateY(-50%) scaleX(.6)' }, { opacity: 1, transform: 'translateY(-50%)' }], { duration: 520, delay: 160, easing: SP_JAR, fill: 'backwards' });
    $$('.pc:not(.pc--main)', c).map(function (p, i) { return { p: p, i: i, d: Math.hypot(+p.getAttribute('data-cx'), +p.getAttribute('data-cy')) }; })
      .sort(function (a, b) { return a.d - b.d; })
      .forEach(function (o, k) {
        var v = vec(o.p, o.i), dl = 150 + k * 28;
        anim(o.p, [{ transform: 'translate3d(' + v.x * S * .2 + 'px,' + (v.y * S * .2 - S * .05) + 'px,0) rotate(' + (-v.r) + 'deg) scale(.5)' }, { transform: 'none' }], { duration: 540, delay: dl, easing: SP_PC, fill: 'backwards' });
        anim(o.p, [{ opacity: 0 }, { opacity: 1 }], { duration: 160, delay: dl, fill: 'backwards' });
      });
  }

  // ---------- текст, слово-призрак, окно ритуала, боке ----------
  function textOut(el) { retire(el, [].slice.call(el.children).map(function (c, i) { return anim(c, [{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(-12px)' }], { duration: 170, delay: i * 16, easing: 'cubic-bezier(.4,0,1,1)', fill: 'forwards' }); })); }
  function textIn(el) {
    el.classList.add('is-cur');
    [].slice.call(el.children).forEach(function (c, i) { anim(c, [{ opacity: 0, transform: 'translateY(26px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 120 + i * 44, easing: SP_TX, fill: 'backwards' }); });
  }
  function wordSwap(o, n) {
    retire(o, [anim(o, [{ opacity: 1 }, { opacity: 0 }], { duration: 200, easing: 'ease-in', fill: 'forwards' })]);
    n.classList.add('is-cur');
    anim(n, [{ clipPath: 'inset(0 0 100% 0)', transform: 'translate(-50%,-57%)' }, { clipPath: 'inset(0 0 0% 0)', transform: 'translate(-50%,-50%)' }], { duration: 640, delay: 80, easing: 'cubic-bezier(.3,.75,.2,1)', fill: 'backwards' });
  }
  function setSwap(o, n) {
    retire(o, [anim(o, [{ opacity: 1 }, { opacity: 0 }], { duration: 150, fill: 'forwards' })]);
    n.classList.add('is-cur');
    anim(n, [{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 480, delay: 130, easing: SP_TX, fill: 'backwards' });
    $$('.set__list li', n).forEach(function (li, i) { anim(li, [{ opacity: 0, transform: 'translateX(16px)' }, { opacity: 1, transform: 'none' }], { duration: 460, delay: 190 + i * 60, easing: SP_TX, fill: 'backwards' }); });
  }
  function bkSwap(o, n) {
    if (o) retire(o, [anim(o, [{ opacity: .9 }, { opacity: 0 }], { duration: 220, fill: 'forwards' })]);
    if (n) { n.classList.add('is-cur'); anim(n, [{ opacity: 0, transform: 'translate3d(60px,-40px,0) rotate(-40deg) scale(.75)' }, { opacity: .9, transform: 'rotate(-14deg)' }], { duration: 700, delay: 140, easing: SP_TX, fill: 'backwards' }); }
  }
  function softSwap(o, n) { o.classList.remove('is-cur'); n.classList.add('is-cur'); anim(n, [{ opacity: 0 }, { opacity: 1 }], { duration: 200 }); }

  // ---------- переход ----------
  var liveEl = hero.querySelector('.slides');
  function go(n, user) {
    n = (n % N + N) % N; if (n === cur) return;
    liveEl.setAttribute('aria-live', user ? 'polite' : 'off');
    finishAll();
    var a = cur, s = D[n]; cur = n;
    hero.style.setProperty('--h-ink', s.ink); hero.style.setProperty('--h-wd', s.wd); hero.style.setProperty('--h-deep', s.deep);
    pour(s);
    if (soft) { [comps, slides, sets, words].forEach(function (g) { softSwap(g[a], g[n]); }); if (bks[a]) bks[a].classList.remove('is-cur'); if (bks[n]) bks[n].classList.add('is-cur'); }
    else { compOut(comps[a]); compIn(comps[n]); textOut(slides[a]); textIn(slides[n]); wordSwap(words[a], words[n]); setSwap(sets[a], sets[n]); bkSwap(bks[a], bks[n]); }
    [slides, sets].forEach(function (g) { g[a].setAttribute('aria-hidden', 'true'); g[a].inert = true; g[n].removeAttribute('aria-hidden'); g[n].inert = false; });
    tabs.forEach(function (t, i) { var on = i === n; t.classList.toggle('is-cur', on); t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; });
    if (countEl) countEl.textContent = (n < 9 ? '0' : '') + (n + 1);
    bar.querySelector('.ritual__bar-t').textContent = s.panel; bar.querySelector('.ritual__bar-n').textContent = s.steps + ' ' + s.unit;
    var tc = document.querySelector('meta[name=theme-color]'); if (tc) tc.setAttribute('content', s.bg);
    document.dispatchEvent(new CustomEvent('os:slide', { detail: s }));
    restart();
  }
  // ---------- автопрокрутка ----------
  function restart() {
    if (prog) { prog.cancel(); prog = null; }
    if (soft) return;
    prog = tabs[cur].querySelector('.tab__bar').animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: DUR, easing: 'linear', fill: 'forwards' });
    prog.onfinish = function () { go(cur + 1); };
    sync();
  }
  function sync() {
    if (!prog) return;
    var stop = !inView || document.hidden || Object.keys(paused).some(function (k) { return paused[k]; });
    if (stop && prog.playState === 'running') prog.pause(); else if (!stop && prog.playState === 'paused') prog.play();
  }
  function hold(k, on) { paused[k] = on; sync(); }

  // ---------- ввод ----------
  tabs.forEach(function (t, i) { t.addEventListener('click', function () { go(i, true); }); });
  hero.querySelector('.hero__tabs').addEventListener('keydown', function (e) {
    var k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!k) return;
    e.preventDefault(); go(cur + k, true); tabs[cur].focus();
  });
  $$('.arrow').forEach(function (b) { b.addEventListener('click', function () { go(cur + (+b.getAttribute('data-dir')), true); }); });
  var sx = null, sy = 0;
  hero.addEventListener('pointerdown', function (e) { if (e.target.closest('button,a,input,label,.ritual')) return; sx = e.clientX; sy = e.clientY; });
  hero.addEventListener('pointerup', function (e) {
    if (sx === null) return; var dx = e.clientX - sx, dy = e.clientY - sy; sx = null;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) go(cur + (dx < 0 ? 1 : -1), true);
  });
  var wheelLock = false;
  hero.addEventListener('wheel', function (e) {
    if (wheelLock || Math.abs(e.deltaX) < 30 || Math.abs(e.deltaX) < Math.abs(e.deltaY) * 1.5) return;
    wheelLock = true; setTimeout(function () { wheelLock = false; }, 650); go(cur + (e.deltaX > 0 ? 1 : -1), true);
  }, { passive: true });
  var fine = matchMedia('(hover:hover) and (pointer:fine)');
  if (fine.matches && !soft) {
    var raf = 0, mx = 0, my = 0;
    hero.addEventListener('pointermove', function (e) {
      mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1;
      if (!raf) raf = requestAnimationFrame(function () { raf = 0; hero.style.setProperty('--px', mx.toFixed(3)); hero.style.setProperty('--py', my.toFixed(3)); });
    });
    hero.addEventListener('pointerleave', function () { hero.style.setProperty('--px', 0); hero.style.setProperty('--py', 0); });
    ['.ritual', '.hero__nav', '.slide__cta'].forEach(function (s) { $$(s).forEach(function (el) {
      el.addEventListener('pointerenter', function () { hold('hover', true); }); el.addEventListener('pointerleave', function () { hold('hover', false); }); }); });
  }
  hero.addEventListener('focusin', function (e) { if (e.target.matches(':focus-visible')) hold('focus', true); });
  hero.addEventListener('focusout', function () { hold('focus', false); });
  document.addEventListener('visibilitychange', sync);
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { inView = es[0].intersectionRatio > .35; sync(); }, { threshold: [0, .35, .6] }).observe(hero);

  // окно ритуала: на планшете и телефоне — нижняя шторка
  bar.addEventListener('click', function () {
    var open = !ritual.classList.contains('is-open'); ritual.classList.toggle('is-open', open);
    bar.setAttribute('aria-expanded', open); hold('sheet', open);
  });
  sets.forEach(function (f) {
    var boxes = [].slice.call(f.querySelectorAll('input[type=checkbox]')), tot = f.querySelector('.set__total'), btn = f.querySelector('.set__add');
    function sum() { var s = 0, k = 0; boxes.forEach(function (b) { if (b.checked) { s += +b.getAttribute('data-price'); k++; } }); tot.textContent = '€' + s.toFixed(2); btn.disabled = !k; }
    boxes.forEach(function (b) { b.addEventListener('change', sum); });
    f.addEventListener('submit', function (e) {
      e.preventDefault(); var hs = boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; });
      if (hs.length && window.Bag) Bag.add(hs, f.querySelector('.set__title').textContent);
    });
  });

  // подготовка: маска сиропа, загрузка всех слоёв заранее
  drip(); var rt = 0; addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(drip, 150); });
  addEventListener('load', function () { $$('img[loading=lazy]', stage).concat($$('img[loading=lazy]', hero.querySelector('.hero__bokeh'))).forEach(function (i) { i.loading = 'eager'; }); });
  window.Hero = { go: go, get cur() { return cur; } };
  restart();
})();
