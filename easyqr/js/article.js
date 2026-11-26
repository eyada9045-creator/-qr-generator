/* Small page script for the standalone guide articles.

   The guides are real separate pages per language (unlike the generator and the
   policy pages, which carry both languages inline), so there is no in-page
   language switch here: the header button is a plain link to the other
   language version. This script does three things only:

   * opens and closes the mobile navigation,
   * remembers which language version the reader chose, so the rest of the site
     follows them,
   * registers the offline worker used by every page on the site.
   It never redirects: a guide URL always shows the language it is written in. */
(function () {
  'use strict';

  var navBtn = document.getElementById('nav-toggle');
  var nav = document.getElementById('site-nav');
  if (navBtn && nav) {
    var setOpen = function (open) {
      navBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.classList.toggle('is-open', open);
    };
    navBtn.addEventListener('click', function () {
      setOpen(navBtn.getAttribute('aria-expanded') !== 'true');
    });
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) { setOpen(false); }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') { setOpen(false); }
    });
  }

  var choice = document.querySelector('[data-lang-choice]');
  if (choice) {
    choice.addEventListener('click', function () {
      try {
        window.localStorage.setItem('qrgen-lang', choice.getAttribute('data-lang-choice'));
      } catch (error) { /* ignore */ }
    });
  }

  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(function () { /* no offline */ });
    });
  }
})();
