// Cookie notice and consent choice for QR Generator.
// The QR tools set no cookies and upload nothing. The visitor's answer is kept
// in local storage so Google Consent Mode can honour it, and this file is the
// only place the Google Tag Manager container is loaded: it is fetched after an
// accepted choice (or on load for a visitor who already accepted), never before.
// See the Consent Mode defaults in each page head.
(function () {
  'use strict';

  var KEY = 'qrgen-cookie-choice';
  var GTM_ID = 'GTM-T366WPH3';
  var GA4_ID = 'G-Y547D9XDH0';
  var gtmLoaded = false;
  var jsCommandSent = false;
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

  /* Google Consent Mode v2. The page head already declares these defaults
     before any Google script could run; this is the fallback for a page built
     without that snippet. Every category stays denied until the visitor
     accepts. granted for functionality and security only covers storage the
     site itself needs (the saved answer, the language choice). */
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };

  function ensureDefaults() {
    if (window.qrgenConsentDefaults) { return; }
    window.qrgenConsentDefaults = true;
    window.gtag('consent', 'default', {
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied',
      analytics_storage: 'denied',
      functionality_storage: 'granted',
      security_storage: 'granted'
    });
  }

  function applyConsent(granted) {
    window.gtag('consent', 'update', {
      ad_storage: granted ? 'granted' : 'denied',
      ad_user_data: granted ? 'granted' : 'denied',
      ad_personalization: granted ? 'granted' : 'denied',
      analytics_storage: granted ? 'granted' : 'denied'
    });
  }

  /* Basic Consent Mode: nothing is requested from Google until this runs, and
     it runs only after acceptance. The flag and the data attribute both guard
     against a second container being injected if the visitor changes their
     mind more than once in the same page. */
  function loadGtm() {
    if (gtmLoaded) { return; }
    gtmLoaded = true;
    if (document.querySelector('script[data-qrgen-gtm]')) { return; }
    // The container's GA4 tag reads the queue when it starts. The consent
    // state has to be settled and the gtag "js" command present by then, or
    // the configuration runs without sending its first page_view.
    if (!jsCommandSent) {
      jsCommandSent = true;
      window.gtag('js', new Date());
    }
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID;
    script.setAttribute('data-qrgen-gtm', '');
    document.head.appendChild(script);
  }

  /* Once the container has been fetched it cannot be unloaded, so a withdrawn
     choice has to be enforced from outside it: the denied consent update stops
     new collection, and the documented per-measurement switch stops the hits the
     container may already have queued (a scroll event can be in flight in the
     moment the visitor clicks Decline). Nothing here claims to remove code that
     is already running. */
  function disableGa() {
    try { window['ga-disable-' + GA4_ID] = true; } catch (error) { /* ignore */ }
  }

  /* A cookie is only removed by a Set-Cookie carrying the same name, domain and
     path it was written with, so every combination the Analytics tag may have
     used is tried: the host, its parent domain, the root path and the current
     one. Secure cookies can only be overwritten with the Secure attribute. */
  function clearGaCookies() {
    var names = ['_ga', '_ga_' + GA4_ID.replace(/^G-/, '')];
    var host = window.location.hostname;
    var labels = host.split('.');
    var domains = ['', host, '.' + host];
    if (labels.length > 2) { domains.push('.' + labels.slice(-2).join('.')); }
    var paths = ['/', window.location.pathname];
    var secure = window.location.protocol === 'https:' ? '; Secure' : '';
    try {
      for (var i = 0; i < names.length; i++) {
        for (var d = 0; d < domains.length; d++) {
          for (var t = 0; t < paths.length; t++) {
            document.cookie = names[i] + '=; Max-Age=0; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=' +
              paths[t] + (domains[d] ? '; domain=' + domains[d] : '') + '; SameSite=Lax' + secure;
          }
        }
      }
    } catch (error) { /* ignore */ }
  }

  function hide() {
    if (banner) { banner.hidden = true; }
    document.body.classList.remove('has-cookie-bar');
  }

  function choose(value) {
    write(value);
    applyConsent(value === 'accepted');
    if (value === 'accepted') { loadGtm(); } else { disableGa(); clearGaCookies(); }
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
    ensureDefaults();
    var saved = read();
    if (saved) {
      applyConsent(saved === 'accepted');
      // A returning visitor who already accepted gets the container once, at
      // page initialisation, without being asked again.
      if (saved === 'accepted') { loadGtm(); } else { disableGa(); }
    } else {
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
