/* First Answer Studio: minimal progressive enhancement.
   The page works without this file. It adds:
   1. Mobile nav toggle
   2. Friendlier mailto handling for the snapshot form */
(function () {
  'use strict';

  document.documentElement.classList.add('js');

  /* 1. Mobile nav toggle */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');

  function setNav(open) {
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    nav.classList.toggle('is-open', open);
  }

  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      setNav(toggle.getAttribute('aria-expanded') !== 'true');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setNav(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setNav(false);
        toggle.focus();
      }
    });
  }

  /* 2. Snapshot form: build a clean mailto message.
     Only runs while the form action is a mailto: link. If you switch the
     action to a form backend URL (see the comment in index.html), the form
     posts normally and this block does nothing. */
  var form = document.getElementById('audit-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      var action = form.getAttribute('action') || '';
      if (action.indexOf('mailto:') !== 0) return;

      e.preventDefault();
      var to = form.getAttribute('data-mailto') || action.slice(7);
      var v = function (name) {
        var el = form.elements[name];
        return el ? String(el.value).trim() : '';
      };
      var subject = 'Free snapshot request: ' + v('store_url');
      var body = [
        'Name: ' + v('name'),
        'Work email: ' + v('email'),
        'Store URL: ' + v('store_url'),
        'Competitors: ' + (v('competitors') || '(none given)'),
        '',
        'Message:',
        v('message') || '(none)'
      ].join('\n');

      window.location.href = 'mailto:' + to +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);

      var status = document.getElementById('form-status');
      if (status) {
        status.textContent = 'Your email app should now be open with the request ready to send. ' +
          'If nothing opened, email ' + to + ' with your website address.';
      }
    });
  }
})();
