(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = [].slice.call(document.querySelectorAll('.rv'));
  function show(e) { e.classList.add('in'); }
  // Reveal anything whose top has reached 92% of the screen, including anything scrolled past
  // (for example after jumping to an anchor). Runs on scroll, resize and load, plus an observer.
  function sweep() {
    var vh = window.innerHeight || 800;
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (!e.classList.contains('in') && e.getBoundingClientRect().top < vh * 0.92) show(e);
    }
  }
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(show); }
  else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { show(en.target); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0 });
    els.forEach(function (e) { io.observe(e); });
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; sweep(); spy(); }); }
    }, { passive: true });
    window.addEventListener('resize', sweep);
    window.addEventListener('load', sweep);
    window.addEventListener('hashchange', function () { setTimeout(sweep, 50); });
    sweep();
  }
  // Sticky product bar: highlight the product section in view
  var items = {};
  [].forEach.call(document.querySelectorAll('.pb-item'), function (a) { items[a.getAttribute('data-k')] = a; });
  var secs = [].slice.call(document.querySelectorAll('.ex-dive'));
  function spy() {
    var y = window.innerHeight * 0.4, cur = null;
    secs.forEach(function (s) { var r = s.getBoundingClientRect(); if (r.top <= y && r.bottom > y) cur = s.id; });
    for (var k in items) { items[k].classList.toggle('on', k === cur); }
  }
  if (reduce || !('IntersectionObserver' in window)) {
    window.addEventListener('scroll', function () { requestAnimationFrame(spy); }, { passive: true });
  }
  spy();
  // Phone menu: close after choosing a link
  var mnav = document.querySelector('.m-nav');
  [].forEach.call(document.querySelectorAll('.m-nav a'), function (a) {
    a.addEventListener('click', function () { if (mnav) mnav.removeAttribute('open'); });
  });
  // Close menus on Escape or a click elsewhere
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (mnav) mnav.removeAttribute('open');
      var a = document.activeElement; if (a && a.closest && a.closest('.dd')) a.blur();
    }
  });
  document.addEventListener('click', function (e) {
    if (mnav && mnav.hasAttribute('open') && !mnav.contains(e.target)) mnav.removeAttribute('open');
  });
})();
