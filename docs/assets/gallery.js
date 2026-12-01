// Video Gallery (octoloom#396): cards open a player overlay; the root page gets search + tag chips.
(function () {
  function player(a) {
    var ov = document.createElement('div'); ov.className = 'ol-vg-ov'; ov.setAttribute('role', 'dialog');
    ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', a.dataset.title || 'Video');
    ov.innerHTML = '<div class="ol-vg-box"><div class="ol-vg-head"><b></b><button type="button" class="ol-vg-x" aria-label="Close">×</button></div>' +
      '<video controls autoplay playsinline></video></div>';
    ov.querySelector('b').textContent = a.dataset.title || '';
    var v = ov.querySelector('video'); v.poster = a.dataset.poster || ''; v.src = a.getAttribute('href');
    function close() { v.pause(); ov.remove(); document.removeEventListener('keydown', key); a.focus(); }
    function key(e) { if (e.key === 'Escape') close(); }
    ov.addEventListener('click', function (e) { if (e.target === ov) close(); });
    ov.querySelector('.ol-vg-x').addEventListener('click', close);
    document.addEventListener('keydown', key);
    document.body.appendChild(ov); ov.querySelector('.ol-vg-x').focus();
  }
  function init() {
    document.querySelectorAll('a.ol-vg-card').forEach(function (a) {
      if (a.dataset.ready) return; a.dataset.ready = '1';
      a.addEventListener('click', function (e) {
        if (e.ctrlKey || e.metaKey || e.shiftKey) return;
        e.preventDefault(); player(a);
      });
    });
    var bar = document.querySelector('.ol-vg-bar');
    if (!bar || bar.dataset.ready) return; bar.dataset.ready = '1';
    var items = [].slice.call(document.querySelectorAll('figure.ol-vg-item'));
    var q = bar.querySelector('.ol-vg-search'), chips = bar.querySelector('.ol-vg-chips'), count = bar.querySelector('.ol-vg-count');
    var tags = [], on = null;
    items.forEach(function (f) { (f.dataset.tags || '').split('|').forEach(function (t) { if (t && tags.indexOf(t) < 0) tags.push(t); }); });
    function apply() {
      var s = q.value.trim().toLowerCase(), n = 0;
      items.forEach(function (f) {
        var ok = (!s || f.dataset.q.indexOf(s) >= 0) && (!on || f.dataset.tags.split('|').indexOf(on) >= 0);
        f.hidden = !ok; if (ok) n++;
      });
      count.textContent = n + (n === 1 ? ' video' : ' videos');
    }
    ['All'].concat(tags).forEach(function (t) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'ol-vg-chip' + (t === 'All' ? ' on' : ''); b.textContent = t;
      b.setAttribute('aria-pressed', t === 'All' ? 'true' : 'false');
      b.addEventListener('click', function () {
        on = t === 'All' ? null : t;
        chips.querySelectorAll('.ol-vg-chip').forEach(function (c) { var x = c === b; c.classList.toggle('on', x); c.setAttribute('aria-pressed', x ? 'true' : 'false'); });
        apply();
      });
      chips.appendChild(b);
    });
    q.addEventListener('input', apply); apply();
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(init);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
