/* Printable A4 cards: a Wi-Fi card and a restaurant table card.

   The card is designed on a canvas at print resolution and the finished page is
   embedded in a one-page A4 PDF as a single image. Drawing the Arabic title on
   the canvas is what makes the PDF correct in both languages: the browser does
   the shaping, the PDF only carries the picture. Nothing leaves the device. */
(function () {
  'use strict';

  var W = 1800;            // 210 mm at about 217 dpi
  var H = 2545;            // 297 mm, same scale
  var INK = '#111827';
  var MUTED = '#4b5563';
  var ACCENT = '#0f766e';
  var FONTS = '"Segoe UI", system-ui, -apple-system, "Noto Sans Arabic", Tahoma, Arial, sans-serif';

  var TEXT = {
    en: {
      empty: 'Fill in the card and the code will appear here.',
      done: 'A4 PDF saved.',
      fail: 'Could not build the PDF in this browser.',
      long: 'That text is too long for the card. Shorten it a little.',
      title: 'Wi-Fi',
      line: 'Scan to join the network',
      menuTitle: 'Our menu',
      menuLine: 'Scan for the menu'
    },
    ar: {
      empty: 'املأ بيانات البطاقة وسيظهر الرمز هنا.',
      done: 'تم حفظ ملف A4 بصيغة PDF.',
      fail: 'تعذّر إنشاء ملف PDF في هذا المتصفح.',
      long: 'النص أطول من أن يتسع في البطاقة. اختصره قليلًا.',
      title: 'شبكة Wi-Fi',
      line: 'امسح للانضمام إلى الشبكة',
      menuTitle: 'قائمتنا',
      menuLine: 'امسح لعرض القائمة'
    }
  };

  var form = document.getElementById('print-form');
  if (!form) { return; }

  var kindEl = document.getElementById('print-kind');
  var ssidEl = document.getElementById('print-ssid');
  var passEl = document.getElementById('print-pass');
  var secEl = document.getElementById('print-security');
  var linkEl = document.getElementById('print-link');
  var titleEl = document.getElementById('print-title');
  var lineEl = document.getElementById('print-line');
  var wifiBox = document.getElementById('print-wifi');
  var menuBox = document.getElementById('print-menu');
  var canvas = document.getElementById('print-preview');
  var statusEl = document.getElementById('print-status');
  var pdfBtn = document.getElementById('print-pdf');

  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var copy = TEXT[lang];
  var measure = document.createElement('canvas').getContext('2d');
  var ready = false;

  /* The Wi-Fi payload format phones expect. Reserved characters are escaped so
     a password with ; or , still parses on the other side. */
  function escapeWifi(value) {
    return String(value || '').replace(/([\\;,:\"])/g, '\\$1');
  }

  function wifiPayload() {
    var type = secEl && secEl.value ? secEl.value : 'WPA';
    var ssid = (ssidEl && ssidEl.value || '').trim();
    var pass = (passEl && passEl.value || '').trim();
    if (!ssid) { return ''; }
    if (type === 'nopass' || !pass) { return 'WIFI:T:nopass;S:' + escapeWifi(ssid) + ';;'; }
    return 'WIFI:T:' + type + ';S:' + escapeWifi(ssid) + ';P:' + escapeWifi(pass) + ';;';
  }

  function payload() {
    if (kindEl && kindEl.value === 'menu') {
      return (linkEl && linkEl.value || '').trim();
    }
    return wifiPayload();
  }

  function isMenu() {
    return kindEl && kindEl.value === 'menu';
  }

  function texts() {
    var title = (titleEl && titleEl.value || '').trim();
    var line = (lineEl && lineEl.value || '').trim();
    if (isMenu()) {
      return { title: title || copy.menuTitle, line: line || copy.menuLine };
    }
    return { title: title || copy.title, line: line || copy.line };
  }

  /* The card itself: thin border, title, line, and a code large enough to scan
     from across a table. Everything is centred so both scripts look right. */
  function paint(ctx, value) {
    var t = value.texts;
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = '#d7dde3';
    ctx.lineWidth = 6;
    roundRect(ctx, 96, 96, W - 192, H - 192, 44);
    ctx.stroke();

    ctx.fillStyle = ACCENT;
    ctx.fillRect(W / 2 - 90, 250, 180, 12);

    var dir = lang === 'ar' ? 'rtl' : 'ltr';
    ctx.direction = dir;
    ctx.textAlign = 'center';

    ctx.fillStyle = INK;
    ctx.font = '700 ' + fit(t.title, 1400, 120) + 'px ' + FONTS;
    ctx.textBaseline = 'alphabetic';
    ctx.fillText(t.title, W / 2, 430);

    ctx.fillStyle = MUTED;
    ctx.font = '600 ' + fit(t.line, 1380, 64) + 'px ' + FONTS;
    ctx.fillText(t.line, W / 2, 530);

    var code = document.createElement('canvas');
    var result = window.QRCore.render(code, 1080, value.payload,
      { fg: INK, bg: '#ffffff', dot: 'square', corner: 'square', logo: null });
    if (!result.ok) { return false; }
    ctx.drawImage(code, (W - 1080) / 2, 680, 1080, 1080);

    if (value.note) {
      ctx.fillStyle = MUTED;
      ctx.font = '600 ' + fit(value.note, 1400, 52) + 'px ' + FONTS;
      ctx.fillText(value.note, W / 2, 1880);
    }
    return true;
  }

  function roundRect(ctx, x, y, w, h, r) {
    r = Math.max(0, Math.min(r, w / 2, h / 2));
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function fit(text, maxWidth, size) {
    while (size > 34) {
      measure.font = '700 ' + size + 'px ' + FONTS;
      if (measure.measureText(text).width <= maxWidth) { return size; }
      size -= 4;
    }
    return 34;
  }

  function state() {
    var note = '';
    if (!isMenu()) {
      var ssid = (ssidEl && ssidEl.value || '').trim();
      var pass = (passEl && passEl.value || '').trim();
      // Printed credentials save guests a second step; never print an empty one.
      if (ssid) { note = ssid + (pass ? '  •  ' + pass : ''); }
    }
    return { payload: payload(), texts: texts(), note: note };
  }

  function say(text, kind) {
    if (!statusEl) { return; }
    statusEl.textContent = text || '';
    statusEl.className = 'status' + (kind ? ' ' + kind : '');
  }

  function refresh() {
    if (wifiBox) { wifiBox.hidden = isMenu(); }
    if (menuBox) { menuBox.hidden = !isMenu(); }
    var value = state();
    if (!value.payload) {
      canvas.getContext('2d').clearRect(0, 0, canvas.width, canvas.height);
      ready = false;
      say(copy.empty);
    } else {
      ready = paint(canvas.getContext('2d'), value);
      say(ready ? '' : copy.long, ready ? '' : 'error');
    }
    if (pdfBtn) { pdfBtn.disabled = !ready; }
  }

  /* One A4 page, one JPEG. Mirrors the writer in qr-core.js so the site keeps a
     single PDF approach, but the picture is the whole card instead of a code. */
  function pdf(jpeg, pxW, pxH) {
    var encoder = new TextEncoder();
    var parts = [];
    var pos = 0;
    var offsets = {};

    function add(text) {
      var bytes = encoder.encode(text);
      parts.push(bytes);
      pos += bytes.length;
    }
    function addBytes(bytes) { parts.push(bytes); pos += bytes.length; }
    function begin(id) { offsets[id] = pos; add(id + ' 0 obj\n'); }

    add('%PDF-1.4\n');
    begin(1); add('<< /Type /Catalog /Pages 2 0 R >>\nendobj\n');
    begin(2); add('<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n');
    begin(3); add('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.28 841.89] ' +
      '/Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>\nendobj\n');
    begin(4); add('<< /Type /XObject /Subtype /Image /Width ' + pxW + ' /Height ' + pxH +
      ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + jpeg.length + ' >>\nstream\n');
    addBytes(jpeg);
    add('\nendstream\nendobj\n');

    var stream = 'q 595.28 0 0 841.89 0 0 cm /Im0 Do Q';
    begin(5); add('<< /Length ' + stream.length + ' >>\nstream\n' + stream + '\nendstream\nendobj\n');

    var xref = pos;
    add('xref\n0 6\n0000000000 65535 f \n');
    for (var id = 1; id <= 5; id++) {
      var offset = String(offsets[id]);
      while (offset.length < 10) { offset = '0' + offset; }
      add(offset + ' 00000 n \n');
    }
    add('trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n' + xref + '\n%%EOF\n');
    return new Blob(parts, { type: 'application/pdf' });
  }

  function jpegBytes(dataUrl) {
    var binary = atob(dataUrl.split(',')[1]);
    var bytes = new Uint8Array(binary.length);
    for (var i = 0; i < binary.length; i++) { bytes[i] = binary.charCodeAt(i); }
    return bytes;
  }

  if (pdfBtn) {
    pdfBtn.addEventListener('click', function () {
      var value = state();
      var page = document.createElement('canvas');
      page.width = W;
      page.height = H;
      if (!paint(page.getContext('2d'), value)) { say(copy.long, 'error'); return; }
      try {
        var jpeg = jpegBytes(page.toDataURL('image/jpeg', 0.92));
        window.QRCore.download(pdf(jpeg, W, H), 'qr-card-' + (lang === 'ar' ? 'ar' : 'en') + '.pdf');
        say(copy.done, 'ok');
      } catch (error) {
        say(copy.fail, 'error');
      }
    });
  }

  form.addEventListener('input', refresh);
  form.addEventListener('change', refresh);
  refresh();
})();
