/* gallery.js — category filters + accessible lightbox */
(function () {
  'use strict';
  var grids = document.querySelectorAll('[data-gallery]');
  if (!grids.length) return;

  /* Filters */
  document.querySelectorAll('.filters').forEach(function (bar) {
    var scope = document.querySelector(bar.getAttribute('data-target')) || document;
    bar.querySelectorAll('button').forEach(function (btn) {
      btn.addEventListener('click', function () {
        bar.querySelectorAll('button').forEach(function (b) { b.classList.remove('active'); b.setAttribute('aria-pressed', 'false'); });
        btn.classList.add('active'); btn.setAttribute('aria-pressed', 'true');
        var cat = btn.getAttribute('data-filter');
        scope.querySelectorAll('.g-item').forEach(function (it) {
          var show = cat === 'all' || it.getAttribute('data-cat') === cat;
          if (show) { it.classList.remove('hide'); requestAnimationFrame(function () { it.style.opacity = 1; it.style.transform = 'none'; }); }
          else { it.style.opacity = 0; it.style.transform = 'scale(.96)'; setTimeout(function () { if (it.style.opacity === '0') it.classList.add('hide'); }, 300); }
        });
      });
    });
  });

  /* Lightbox */
  var lb = document.createElement('div');
  lb.className = 'lightbox';
  lb.setAttribute('role', 'dialog');
  lb.setAttribute('aria-modal', 'true');
  lb.setAttribute('aria-label', 'Image viewer');
  lb.innerHTML =
    '<button class="lb-btn lb-close" aria-label="Close"><svg class="icon"><use href="#i-close"/></svg></button>' +
    '<button class="lb-btn lb-prev" aria-label="Previous image"><svg class="icon"><use href="#i-left"/></svg></button>' +
    '<figure><img alt=""><figcaption></figcaption></figure>' +
    '<button class="lb-btn lb-next" aria-label="Next image"><svg class="icon"><use href="#i-right"/></svg></button>';
  document.body.appendChild(lb);
  var img = lb.querySelector('img'), cap = lb.querySelector('figcaption');
  var list = [], cur = 0, lastFocus = null;

  function visibleItems(grid) {
    return Array.prototype.slice.call(grid.querySelectorAll('.g-item:not(.hide)'));
  }
  function show(i) {
    cur = (i + list.length) % list.length;
    var it = list[cur], im = it.querySelector('img');
    img.src = it.getAttribute('data-full') || im.src;
    img.alt = im.alt;
    cap.textContent = it.getAttribute('data-caption') || im.alt;
  }
  function open(grid, item) {
    list = visibleItems(grid);
    lastFocus = document.activeElement;
    show(list.indexOf(item));
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
    lb.querySelector('.lb-close').focus();
  }
  function close() {
    lb.classList.remove('open');
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus({ preventScroll: true });
  }
  grids.forEach(function (grid) {
    grid.addEventListener('click', function (e) {
      var it = e.target.closest('.g-item');
      if (it) open(grid, it);
    });
  });
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
  lb.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
    if (e.key === 'Tab') { /* simple focus trap */
      var f = lb.querySelectorAll('button'); var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
})();
