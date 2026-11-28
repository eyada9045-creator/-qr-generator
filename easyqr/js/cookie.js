// Cookie notice and consent choice for QR Generator.
// The QR tools set no cookies and upload nothing. The visitor's answer is kept
// in local storage so Google Consent Mode can honour it for the Google services
// loaded through Google Tag Manager (see the page head). This file only records
// the answer and never loads a tag itself.
(function () {
  'use strict';

  var KEY = 'qrgen-cookie-choice';
  var TEXT = {
    en: {
      body: 'QR Generator is free and may show ads. If ads are shown, Google and its partners may use cookies to show and personalise them based on your visits. We also use Google Tag Manager, which may load Google analytics or advertising services that use cookies to measure traffic. Your QR content never leaves your browser.',
      short: 'Google tags measure traffic only with your consent. QR content stays in your browser.',
      link: 'Privacy policy',
      accept: 'Accept',
      decline: 'Decline'
    },
    ar: {
      body: '‏QR Generator مجاني وقد يعرض إعلانات. وإذا عُرضت إعلانات فقد تستخدم Google وشركاؤها ملفات تعريف الارتباط لعرضها وتخصيصها بناءً على زياراتك. ونستخدم أيضًا Google Tag Manager الذي قد يحمّل خدمات تحليلات أو إعلانات من Google تستخدم ملفات تعريف الارتباط لقياس الزيارات. محتوى رموزك لا يغادر متصفحك أبدًا.',
      short: 'تستخدم وسوم Google ملفات الارتباط لقياس الزيارات بموافقتك فقط. محتوى رموزك يبقى في متصفحك.',
      link: 'سياسة الخصوصية',
      accept: 'موافق',
      decline: 'رفض'
    }
  };

  var banner = null;

  /* The footer's terms link is written in the page's own language. The home
     page can also render the other language in place, so keep that one label
     in step with the document language. */
  var TERMS = { en: 'Terms of Service', ar: 'شروط الخدمة' };

  function syncTermsLabel() {
    var link = document.getElementById('footer-terms');
    if (link) { link.textContent = TERMS[lang()]; }
  }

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
    syncTermsLabel();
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
    syncTermsLabel();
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
