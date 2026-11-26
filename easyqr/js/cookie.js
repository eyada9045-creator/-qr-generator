// Cookie notice and consent choice for QR Generator.
// The QR tools set no cookies and upload nothing. The visitor's answer is kept
// in local storage so third-party advertising cookies (Google AdSense) can
// honour it once ads are switched on. No ad or analytics script is loaded here.
(function () {
  'use strict';

  var KEY = 'qrgen-cookie-choice';
  var TEXT = {
    en: {
      body: 'QR Generator is free thanks to advertising. Google and its partners may use cookies to show and personalise ads based on your visits. Your QR content never leaves your browser.',
      short: 'Cookies for ads only. Your QR content stays in your browser.',
      link: 'Privacy policy',
      accept: 'Accept',
      decline: 'Decline'
    },
    ar: {
      body: '‏QR Generator مجاني بفضل الإعلانات. قد تستخدم Google وشركاؤها ملفات تعريف الارتباط لعرض الإعلانات وتخصيصها بناءً على زياراتك. محتوى رموزك لا يغادر متصفحك أبدًا.',
      short: 'ملفات تعريف الارتباط للإعلانات فقط. محتوى رموزك يبقى في متصفحك.',
      link: 'سياسة الخصوصية',
      accept: 'موافق',
      decline: 'رفض'
    }
  };

  var banner = null;

  function lang() {
    return document.documentElement.lang === 'ar' ? 'ar' : 'en';
  }

  function read() {
    try { return window.localStorage.getItem(KEY); } catch (error) { return null; }
  }

  function write(value) {
    try { window.localStorage.setItem(KEY, value); } catch (error) { /* ignore */ }
  }

  /* Google Consent Mode: every category stays denied until the visitor accepts. */
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };

  function applyConsent(granted) {
    window.gtag('consent', 'update', {
      ad_storage: granted ? 'granted' : 'denied',
      ad_user_data: granted ? 'granted' : 'denied',
      ad_personalization: granted ? 'granted' : 'denied',
      analytics_storage: granted ? 'granted' : 'denied'
    });
  }

  function hide() {
    if (banner) { banner.hidden = true; }
    document.body.classList.remove('has-cookie-bar');
  }

  function choose(value) {
    write(value);
    applyConsent(value === 'accepted');
    hide();
  }

  function render() {
    if (!banner) { return; }
    var copy = TEXT[lang()];
    // Two lengths of the same notice: the full paragraph on wide screens, one
    // short line in the thin mobile bar (the privacy link stays in the footer).
    banner.innerHTML =
      '<p>' +
        '<span class="cookie-long">' + copy.body + ' <a href="/privacy">' + copy.link + '</a>.</span>' +
        '<span class="cookie-short">' + copy.short + '</span>' +
      '</p>' +
      '<div class="cookie-actions">' +
        '<button type="button" class="cookie-accept" data-cookie-accept>' + copy.accept + '</button>' +
        '<button type="button" class="cookie-decline" data-cookie-decline>' + copy.decline + '</button>' +
      '</div>';
  }

  function build() {
    var el = document.createElement('div');
    el.className = 'cookie-banner';
    el.setAttribute('role', 'dialog');
    el.setAttribute('aria-modal', 'false');
    el.setAttribute('aria-label', lang() === 'ar' ? 'إشعار ملفات تعريف الارتباط' : 'Cookie notice');
    el.addEventListener('click', function (event) {
      var target = event.target.closest ? event.target.closest('button') : null;
      if (!target) { return; }
      if (target.hasAttribute('data-cookie-accept')) { choose('accepted'); }
      if (target.hasAttribute('data-cookie-decline')) { choose('declined'); }
    });
    banner = el;
    render();
    return el;
  }

  function show() {
    if (!banner) {
      document.body.appendChild(build());
      var accept = banner.querySelector('.cookie-accept');
      if (accept) { accept.focus({ preventScroll: true }); }
    }
    banner.hidden = false;
    document.body.classList.add('has-cookie-bar');
  }

  function init() {
    var saved = read();
    if (saved) {
      applyConsent(saved === 'accepted');
    } else {
      window.gtag('consent', 'default', {
        ad_storage: 'denied',
        ad_user_data: 'denied',
        ad_personalization: 'denied',
        analytics_storage: 'denied'
      });
      show();
    }

    document.addEventListener('click', function (event) {
      var trigger = event.target.closest ? event.target.closest('[data-cookie-settings]') : null;
      if (trigger) {
        event.preventDefault();
        show();
      }
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && banner && !banner.hidden) { hide(); }
    });

    // The generator's language button changes <html lang>; keep the notice in step.
    if (window.MutationObserver) {
      new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
