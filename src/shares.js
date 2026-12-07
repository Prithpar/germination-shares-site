(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = [].slice.call(document.querySelectorAll('.rv'));
  // count-up numbers: start from zero only on the website, and only for ones not yet on screen
  function fmt(n, dec, pre, suf) { var s = dec ? n.toFixed(dec) : Math.round(n).toLocaleString('en-US'); return (pre || '') + s + (suf || ''); }
  var cus = [].slice.call(document.querySelectorAll('.cu'));
  cus.forEach(function (c) { c._to = parseFloat(c.getAttribute('data-to')); c._dec = +(c.getAttribute('data-dec') || 0); c._pre = c.getAttribute('data-pre') || ''; c._suf = c.getAttribute('data-suf') || ''; });
  function count(c) {
    if (c._done) return; c._done = true;
    if (reduce) { c.textContent = fmt(c._to, c._dec, c._pre, c._suf); return; }
    var t0 = null, dur = 1400;
    function step(t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur); p = 1 - Math.pow(1 - p, 3); c.textContent = fmt(c._to * p, c._dec, c._pre, c._suf); if (p < 1) requestAnimationFrame(step); else c.textContent = fmt(c._to, c._dec, c._pre, c._suf); }
    requestAnimationFrame(step);
  }
  function show(e) { e.classList.add('in'); [].forEach.call(e.querySelectorAll('.cu'), count); }
  function sweep() {
    var vh = window.innerHeight || 800;
    for (var i = 0; i < els.length; i++) { var e = els[i]; if (!e.classList.contains('in') && e.getBoundingClientRect().top < vh * 0.92) show(e); }
  }
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(show); return; }
  var vh0 = window.innerHeight || 800;
  cus.forEach(function (c) { if (c.getBoundingClientRect().top > vh0 * 0.92) c.textContent = fmt(0, c._dec, c._pre, c._suf); });
  var io = new IntersectionObserver(function (entries) { entries.forEach(function (en) { if (en.isIntersecting) { show(en.target); io.unobserve(en.target); } }); }, { rootMargin: '0px 0px -8% 0px', threshold: 0 });
  els.forEach(function (e) { io.observe(e); });
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; sweep(); }); } }, { passive: true });
  window.addEventListener('resize', sweep); window.addEventListener('load', sweep);
  window.addEventListener('hashchange', function () { setTimeout(sweep, 50); });
  sweep();
  // safety net: anything still hidden after 6 seconds of being on the page gets shown when scrolled to
})();
