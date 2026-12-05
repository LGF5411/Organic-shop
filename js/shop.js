/* Каталог: фильтр по типу или потребности (?f=), сортировка, счётчик. */
(function () {
  var grid = document.querySelector('[data-grid]'), form = document.querySelector('.tools'); if (!grid || !form) return;
  var cards = [].slice.call(grid.children), orig = cards.slice(), nEl = document.querySelector('[data-n]'), none = document.querySelector('.shop__none');
  var soft = document.documentElement.classList.contains('motion-soft');
  var q = new URLSearchParams(location.search).get('f');
  if (q) { var r = form.querySelector('input[name=f][value="' + q.replace(/[^a-z]/g, '') + '"]'); if (r) r.checked = true; }
  function apply(first) {
    var fEl = form.querySelector('input[name=f]:checked'), f = fEl ? fEl.value : '', sort = form.sort.value, k = 0;
    [].forEach.call(form.querySelectorAll('.opt'), function (o) { o.classList.toggle('is-on', o.querySelector('input').checked); });
    var list = orig.slice();
    if (sort === 'pa') list.sort(function (a, b) { return a.dataset.price - b.dataset.price; });
    if (sort === 'pd') list.sort(function (a, b) { return b.dataset.price - a.dataset.price; });
    if (sort === 'az') list.sort(function (a, b) { return a.dataset.name.localeCompare(b.dataset.name); });
    list.forEach(function (c) {
      var ok = !f || c.dataset.f === f; c.hidden = !ok; grid.appendChild(c);
      if (ok && !first && !soft && k < 16) c.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 380, delay: k * 30, easing: 'cubic-bezier(.22,.8,.26,1)', fill: 'backwards' });
      if (ok) k++;
    });
    nEl.textContent = k; none.hidden = k > 0;
  }
  form.addEventListener('change', function () { apply(false); }); form.addEventListener('submit', function (e) { e.preventDefault(); });
  apply(true);
})();
