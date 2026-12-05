/* carousel.js — hero slider: autoplay, arrows, dots, swipe, pause on hover/hidden tab */
(function () {
  'use strict';
  var hero = document.querySelector('.hero');
  if (!hero) return;
  var slides = Array.prototype.slice.call(hero.querySelectorAll('.hero-slide'));
  var dotsWrap = hero.querySelector('.hero-dots');
  if (slides.length < 2) return;
  var reduce = window.matchMedia('(prefers-reduced-motion:reduce)').matches;
  var index = 0, timer = null, DELAY = 6500;

  var dots = slides.map(function (_, i) {
    var b = document.createElement('button');
    b.type = 'button';
    b.setAttribute('aria-label', 'Go to slide ' + (i + 1));
    b.addEventListener('click', function () { go(i); restart(); });
    dotsWrap.appendChild(b);
    return b;
  });

  function go(n) {
    index = (n + slides.length) % slides.length;
    slides.forEach(function (s, i) {
      var on = i === index;
      s.classList.toggle('active', on);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
      s.querySelectorAll('a,button').forEach(function (el) { el.tabIndex = on ? 0 : -1; });
    });
    dots.forEach(function (d, i) {
      d.classList.toggle('active', i === index);
      if (i === index) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current');
    });
  }
  function next() { go(index + 1); }
  function prev() { go(index - 1); }
  function start() { if (!reduce && !timer) timer = setInterval(next, DELAY); }
  function stop() { clearInterval(timer); timer = null; }
  function restart() { stop(); start(); }

  hero.querySelector('.hero-arrow.next').addEventListener('click', function () { next(); restart(); });
  hero.querySelector('.hero-arrow.prev').addEventListener('click', function () { prev(); restart(); });
  hero.addEventListener('mouseenter', stop);
  hero.addEventListener('mouseleave', start);
  hero.addEventListener('focusin', stop);
  hero.addEventListener('focusout', start);
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });

  /* Touch swipe */
  var sx = 0, sy = 0;
  hero.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; stop(); }, { passive: true });
  hero.addEventListener('touchend', function (e) {
    var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) { dx < 0 ? next() : prev(); }
    start();
  }, { passive: true });
  hero.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { next(); restart(); }
    if (e.key === 'ArrowLeft') { prev(); restart(); }
  });

  go(0);
  start();
})();
