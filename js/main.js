/* main.js — header, mobile menu, scroll effects, reveal animations */
(function () {
  'use strict';
  document.documentElement.classList.remove('no-js');
  var body = document.body;

  /* Sticky header shadow + back-to-top */
  var header = document.querySelector('.site-header');
  var topBtn = document.querySelector('.fab-top');
  function onScroll() {
    var y = window.pageYOffset || document.documentElement.scrollTop;
    if (header) header.classList.toggle('scrolled', y > 20);
    if (topBtn) topBtn.classList.toggle('show', y > 500);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (topBtn) topBtn.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  /* Mobile navigation */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('main-nav');
  var overlay = document.querySelector('.nav-overlay');
  var closeBtn = document.querySelector('.nav-close');
  var mq = window.matchMedia('(max-width:1024px)');

  function setNav(open) {
    body.classList.toggle('nav-open', open);
    if (toggle) toggle.setAttribute('aria-expanded', String(open));
    if (nav) nav.setAttribute('aria-hidden', mq.matches ? String(!open) : 'false');
    if (open && closeBtn) closeBtn.focus();
    if (!open && toggle && mq.matches) toggle.focus({ preventScroll: true });
  }
  if (toggle) toggle.addEventListener('click', function () { setNav(!body.classList.contains('nav-open')); });
  if (closeBtn) closeBtn.addEventListener('click', function () { setNav(false); });
  if (overlay) overlay.addEventListener('click', function () { setNav(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (body.classList.contains('nav-open')) setNav(false);
      document.querySelectorAll('.has-sub.open').forEach(function (li) { closeSub(li); });
    }
  });
  if (nav) nav.querySelectorAll('a').forEach(function (a) {
    a.addEventListener('click', function () { if (mq.matches) setNav(false); });
  });
  function syncNavState() {
    if (!mq.matches) { body.classList.remove('nav-open'); if (nav) nav.setAttribute('aria-hidden', 'false'); }
    else if (nav && !body.classList.contains('nav-open')) nav.setAttribute('aria-hidden', 'true');
  }
  if (mq.addEventListener) mq.addEventListener('change', syncNavState); else mq.addListener(syncNavState);
  syncNavState();

  /* Submenu (click/tap + keyboard; hover handled in CSS on desktop) */
  function closeSub(li) {
    li.classList.remove('open');
    var b = li.querySelector(':scope > button');
    if (b) b.setAttribute('aria-expanded', 'false');
  }
  document.querySelectorAll('.has-sub > button').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var li = btn.parentElement;
      var open = !li.classList.contains('open');
      document.querySelectorAll('.has-sub.open').forEach(closeSub);
      li.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', function (e) {
    if (!mq.matches && !e.target.closest('.has-sub')) document.querySelectorAll('.has-sub.open').forEach(closeSub);
  });

  /* Scroll reveal (Intersection Observer) */
  var items = document.querySelectorAll('.reveal,.reveal-left,.reveal-right,.img-reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* Footer year */
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
