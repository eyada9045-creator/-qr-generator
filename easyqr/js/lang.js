/* Shared language switch for the QR Generator pages that are not the generator
   itself: about, contact, privacy, 404 and the guide pages. Those pages carry
   both languages inline and show one at a time.

   Language order matches the home page: an explicit ?lang=ar|en link (the
   hreflang version), then the visitor's saved choice, then the browser's own
   language list, then English. Only an explicit click on the toggle is saved,
   so a visitor who never chooses keeps following their browser. */
(function () {
  'use strict';
  var KEY = 'qrgen-lang';
  var root = document.documentElement;
  var body = document.body;
  var lang = 'en';

  function fromStorage() {
    try {
      var saved = window.localStorage.getItem(KEY);
      return (saved === 'ar' || saved === 'en') ? saved : null;
    } catch (error) { return null; }
  }

  function fromBrowser() {
    var list = (navigator.languages && navigator.languages.length)
      ? navigator.languages
      : [navigator.language || ''];
    for (var i = 0; i < list.length; i++) {
      if (String(list[i]).toLowerCase().indexOf('ar') === 0) { return 'ar'; }
    }
    return null;
  }

  var requested = /[?&]lang=(ar|en)\b/.exec(window.location.search);
  // About, contact and privacy now exist as real Arabic pages, so those
  // English pages carry a fixed language instead of an inline translation.
  var fixed = body.getAttribute('data-fixed-lang');
  lang = fixed || (requested && requested[1]) || fromStorage() || fromBrowser() || 'en';

  function apply(next, remember) {
    lang = next;
    root.lang = lang;
    root.dir = lang === 'ar' ? 'rtl' : 'ltr';

    var title = body.getAttribute(lang === 'ar' ? 'data-title-ar' : 'data-title-en');
    if (title) { document.title = title; }

    var desc = body.getAttribute(lang === 'ar' ? 'data-desc-ar' : 'data-desc-en');
    var meta = document.querySelector('meta[name="description"]');
    if (desc && meta) { meta.setAttribute('content', desc); }

    Array.prototype.forEach.call(document.querySelectorAll('[data-lang-block]'), function (el) {
      el.hidden = el.getAttribute('data-lang-block') !== lang;
    });

    var label = document.getElementById('lang-label');
    if (label) { label.textContent = lang === 'ar' ? 'English' : 'العربية'; }

    var toggle = document.getElementById('lang-toggle');
    if (toggle) { toggle.setAttribute('aria-label', lang === 'ar' ? 'Switch to English' : 'التبديل إلى العربية'); }

    // The guides are real pages per language rather than two halves of one
    // page, so every link to their index is pointed at the right edition.
    var guidesHref = lang === 'ar' ? '/ar/guides/' : '/guides/';
    Array.prototype.forEach.call(document.querySelectorAll('[data-guides-link]'), function (el) {
      el.setAttribute('href', guidesHref);
    });

    var navToggle = document.getElementById('nav-toggle');
    if (navToggle) { navToggle.setAttribute('aria-label', lang === 'ar' ? 'القائمة' : 'Menu'); }

    if (remember) {
      try { window.localStorage.setItem(KEY, lang); } catch (error) { /* ignore */ }
    }
  }

  var toggleBtn = document.getElementById('lang-toggle');
  if (toggleBtn && !fixed) {
    toggleBtn.addEventListener('click', function () { apply(lang === 'en' ? 'ar' : 'en', true); });
  }

  /* Mobile navigation: one button instead of the seven header links. */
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

  /* Offline support: the same worker as the home page. */
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(function () { /* no offline */ });
    });
  }

  apply(lang, false);
})();
