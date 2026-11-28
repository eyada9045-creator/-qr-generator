/* Theme choice for the whole site.
   The pages follow the operating system's light/dark setting by themselves (see
   the palette in css/styles.css); this adds the manual switch in the header and
   remembers the visitor's own choice. Nothing here touches consent, storage is
   used only for this one preference, and the QR preview keeps its white plate in
   both themes. */
(function () {
  'use strict';

  var KEY = 'qrgen-theme';
  var root = document.documentElement;

  function read() {
    try { return window.localStorage.getItem(KEY); } catch (error) { return null; }
  }

  function write(value) {
    try { window.localStorage.setItem(KEY, value); } catch (error) { /* ignore */ }
  }

  function systemDark() {
    return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  }

  function current() {
    var saved = read();
    if (saved === 'dark' || saved === 'light') { return saved; }
    return systemDark() ? 'dark' : 'light';
  }

  function isArabic() {
    return (root.lang || document.documentElement.lang || '').toLowerCase().indexOf('ar') === 0;
  }

  function label(next) {
    if (isArabic()) {
      return next === 'dark' ? 'التبديل إلى الوضع الداكن' : 'التبديل إلى الوضع الفاتح';
    }
    return next === 'dark' ? 'Switch to dark theme' : 'Switch to light theme';
  }

  var ICONS =
    '<svg class="theme-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" ' +
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.6A8.6 8.6 0 0 1 9.4 4a8.6 8.6 0 1 0 10.6 10.6Z"/></svg>' +
    '<svg class="theme-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" ' +
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/>' +
    '<path d="M12 2.6v2.1M12 19.3v2.1M2.6 12h2.1M19.3 12h2.1M5.3 5.3l1.5 1.5M17.2 17.2l1.5 1.5M18.7 5.3l-1.5 1.5M6.8 17.2l-1.5 1.5"/></svg>';

  function paint() {
    var button = document.getElementById('theme-toggle');
    if (!button) { return; }
    var next = current() === 'dark' ? 'light' : 'dark';
    button.setAttribute('aria-label', label(next));
    button.setAttribute('title', label(next));
    button.setAttribute('aria-pressed', current() === 'dark' ? 'true' : 'false');
  }

  function toggle() {
    var next = current() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    write(next);
    paint();
  }

  function mount() {
    var bar = document.querySelector('.header-inner');
    if (!bar || document.getElementById('theme-toggle')) { return; }
    var button = document.createElement('button');
    button.type = 'button';
    button.id = 'theme-toggle';
    button.className = 'theme-btn';
    button.innerHTML = ICONS;
    button.addEventListener('click', toggle);
    // Sits beside the language button, before it in the markup so it stays
    // reachable on the narrow header where the menu collapses.
    bar.insertBefore(button, bar.querySelector('.lang-btn'));
    paint();
  }

  if (window.matchMedia) {
    var query = window.matchMedia('(prefers-color-scheme: dark)');
    var sync = function () { if (!read()) { paint(); } };
    if (query.addEventListener) { query.addEventListener('change', sync); }
    else if (query.addListener) { query.addListener(sync); }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mount);
  } else {
    mount();
  }
})();
