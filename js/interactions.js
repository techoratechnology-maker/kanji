/* interactions.js — FAQ accordion + search, enquiry form validation & WhatsApp hand-off */
(function () {
  'use strict';
  var WA_NUMBER = '919345449445';

  /* ---------- FAQ accordion ---------- */
  document.querySelectorAll('.faq-item').forEach(function (item) {
    var q = item.querySelector('.faq-q');
    var a = item.querySelector('.faq-a');
    if (!q || !a) return;
    q.addEventListener('click', function () {
      var open = !item.classList.contains('open');
      item.classList.toggle('open', open);
      q.setAttribute('aria-expanded', String(open));
      a.setAttribute('aria-hidden', String(!open));
    });
  });

  /* ---------- FAQ search ---------- */
  var search = document.getElementById('faq-search');
  if (search) {
    var empty = document.querySelector('.faq-empty');
    search.addEventListener('input', function () {
      var term = search.value.trim().toLowerCase(), shown = 0;
      document.querySelectorAll('.faq-item').forEach(function (it) {
        var match = !term || it.textContent.toLowerCase().indexOf(term) > -1;
        it.style.display = match ? '' : 'none';
        if (match) shown++;
      });
      document.querySelectorAll('.faq-group').forEach(function (g) {
        var any = Array.prototype.some.call(g.querySelectorAll('.faq-item'), function (i) { return i.style.display !== 'none'; });
        g.style.display = any ? '' : 'none';
      });
      if (empty) empty.style.display = shown ? 'none' : 'block';
    });
  }

  /* ---------- Enquiry form ----------
     There is no server in a static site, so a valid enquiry is handed to WhatsApp
     as a prefilled message. Nothing is claimed as "delivered". */
  var form = document.getElementById('enquiry-form');
  if (form) {
    var status = form.querySelector('.form-status');
    var rules = {
      name: function (v) { return v.trim().length >= 2 ? '' : 'Please enter your name.'; },
      phone: function (v) {
        var d = v.replace(/[\s\-()+]/g, '');
        return /^(91)?[6-9]\d{9}$/.test(d) ? '' : 'Please enter a valid 10-digit Indian mobile number.';
      },
      type: function (v) { return v ? '' : 'Please choose a saree / product type.'; },
      message: function (v) { return v.trim().length >= 10 ? '' : 'Please add a few details (at least 10 characters).'; }
    };
    function check(field) {
      var el = form.elements[field];
      var msg = rules[field](el.value);
      var wrap = el.closest('.field');
      wrap.classList.toggle('invalid', !!msg);
      wrap.querySelector('.err').textContent = msg;
      el.setAttribute('aria-invalid', msg ? 'true' : 'false');
      return !msg;
    }
    Object.keys(rules).forEach(function (f) {
      form.elements[f].addEventListener('blur', function () { check(f); });
      form.elements[f].addEventListener('input', function () {
        if (form.elements[f].closest('.field').classList.contains('invalid')) check(f);
      });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true, firstBad = null;
      Object.keys(rules).forEach(function (f) { if (!check(f)) { ok = false; if (!firstBad) firstBad = form.elements[f]; } });
      if (!ok) { status.textContent = 'Please correct the highlighted fields.'; firstBad.focus(); return; }
      var text = 'Hello N.B.S. Jari Merchants,%0A' +
        encodeURIComponent('I would like to enquire about selling my old silk sarees / jari.') + '%0A%0A' +
        encodeURIComponent('Name: ' + form.elements.name.value.trim()) + '%0A' +
        encodeURIComponent('Phone: ' + form.elements.phone.value.trim()) + '%0A' +
        encodeURIComponent('Saree type: ' + form.elements.type.value) + '%0A' +
        encodeURIComponent('Message: ' + form.elements.message.value.trim());
      var url = 'https://wa.me/' + WA_NUMBER + '?text=' + text;
      var w = window.open(url, '_blank', 'noopener');
      status.textContent = w
        ? 'WhatsApp has been opened with your enquiry. Please press Send in WhatsApp to deliver it.'
        : 'Your browser blocked the pop-up. Please use the WhatsApp or Call button instead.';
    });
  }
})();
