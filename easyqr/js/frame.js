/* QR code with a frame and a call-to-action line, exported as PNG or SVG.

   The frame is drawn around the code, never on top of it: the engine's own
   quiet zone stays white and untouched, which is what keeps the code readable
   after it is printed and framed. Everything happens in the browser. */
(function () {
  'use strict';

  // All geometry is expressed in one 1200 px wide design space and scaled at
  // export time, so the preview, the PNG and the SVG always agree.
  var W = 1200;
  var PAD = 72;
  var QRS = W - PAD * 2;
  var GAP = 36;
  var BAND = 196;
  var H = PAD + QRS + GAP + BAND + PAD;
  var ACCENT = '#0f766e';
  var INK = '#111827';
  var FONTS = '"Segoe UI", system-ui, -apple-system, "Noto Sans Arabic", Tahoma, Arial, sans-serif';

  var STYLES = ['band', 'top', 'outline', 'split'];

  var TEXT = {
    en: {
      empty: 'Type the link or text that should sit in the code.',
      tooLong: 'That text is too long for one QR code. Shorten it and try again.',
      png: 'PNG saved.',
      svg: 'SVG saved.',
      fail: 'Could not export the image in this browser.',
      ready: 'Ready to download.'
    },
    ar: {
      empty: 'اكتب الرابط أو النص الذي سيوضع داخل الرمز.',
      tooLong: 'النص أطول من أن يتسع في رمز QR واحد. اختصره ثم حاول مجددًا.',
      png: 'تم حفظ صورة PNG.',
      svg: 'تم حفظ ملف SVG.',
      fail: 'تعذّر تصدير الصورة في هذا المتصفح.',
      ready: 'جاهز للتنزيل.'
    }
  };

  var form = document.getElementById('frame-form');
  if (!form) { return; }

  var contentEl = document.getElementById('frame-content');
  var ctaEl = document.getElementById('frame-text');
  var styleEl = document.getElementById('frame-style');
  var canvas = document.getElementById('frame-preview');
  var statusEl = document.getElementById('frame-status');
  var pngBtn = document.getElementById('frame-png');
  var svgBtn = document.getElementById('frame-svg');

  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var copy = TEXT[lang];
  var measure = document.createElement('canvas').getContext('2d');
  var drawable = false;

  /* The code itself is always plain ink on white with square modules: a frame
     is decoration, and decoration is the first thing that breaks a scan. */
  function qrOptions() {
    return { fg: INK, bg: '#ffffff', dot: 'square', corner: 'square', logo: null };
  }

  function state() {
    var cta = (ctaEl.value || '').trim();
    return {
      content: (contentEl.value || '').trim(),
      // A frame without words still works, it just prints the pattern.
      cta: cta || (lang === 'ar' ? 'امسحني' : 'Scan me'),
      style: STYLES.indexOf(styleEl.value) >= 0 ? styleEl.value : 'band'
    };
  }

  function geometry(style) {
    var bandTop = style === 'top';
    return {
      w: W,
      h: H,
      qr: { x: PAD, y: bandTop ? PAD + BAND + GAP : PAD, s: QRS },
      band: {
        x: PAD,
        y: bandTop ? PAD : PAD + QRS + GAP,
        w: QRS,
        h: BAND,
        r: BAND / 2
      },
      filled: style === 'band' || style === 'top'
    };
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

  /* Shrinks long labels instead of letting them run off the frame. */
  function fontSize(text, maxWidth) {
    var size = 96;
    while (size > 36) {
      measure.font = '700 ' + size + 'px ' + FONTS;
      if (measure.measureText(text).width <= maxWidth) { return size; }
      size -= 4;
    }
    return 36;
  }

  function paint(ctx, value) {
    var g = geometry(value.style);
    ctx.clearRect(0, 0, g.w, g.h);

    if (value.style === 'split') {
      ctx.fillStyle = ACCENT;
      ctx.fillRect(0, 0, g.w, g.h);
      ctx.fillStyle = '#ffffff';
      roundRect(ctx, 36, 36, g.w - 72, g.h - 72, 56);
      ctx.fill();
    } else {
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, g.w, g.h);
      if (value.style === 'outline') {
        ctx.strokeStyle = ACCENT;
        ctx.lineWidth = 10;
        roundRect(ctx, 30, 30, g.w - 60, g.h - 60, 56);
        ctx.stroke();
      }
    }

    // The code is drawn on its own canvas so the frame never paints over it.
    var code = document.createElement('canvas');
    var result = window.QRCore.render(code, g.qr.s, value.content, qrOptions());
    if (!result.ok) { return false; }
    ctx.drawImage(code, g.qr.x, g.qr.y, g.qr.s, g.qr.s);

    if (g.filled) {
      ctx.fillStyle = ACCENT;
      roundRect(ctx, g.band.x, g.band.y, g.band.w, g.band.h, g.band.r);
      ctx.fill();
    }

    ctx.fillStyle = g.filled ? '#ffffff' : ACCENT;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.direction = lang === 'ar' ? 'rtl' : 'ltr';
    ctx.font = '700 ' + fontSize(value.cta, g.band.w - 96) + 'px ' + FONTS;
    ctx.fillText(value.cta, g.w / 2, g.band.y + g.band.h / 2 + 4);
    return true;
  }

  function esc(value) {
    return String(value).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  /* Vector export mirrors the canvas exactly, with the QR engine's own SVG
     nested as a group so the pattern stays one editable object. */
  function buildSVG(value) {
    var g = geometry(value.style);
    var parts = [];
    parts.push('<svg xmlns="http://www.w3.org/2000/svg" width="' + g.w + '" height="' + g.h +
      '" viewBox="0 0 ' + g.w + ' ' + g.h + '">');

    if (value.style === 'split') {
      parts.push('<rect width="' + g.w + '" height="' + g.h + '" fill="' + ACCENT + '"/>');
      parts.push('<rect x="36" y="36" width="' + (g.w - 72) + '" height="' + (g.h - 72) +
        '" rx="56" ry="56" fill="#ffffff"/>');
    } else {
      parts.push('<rect width="' + g.w + '" height="' + g.h + '" fill="#ffffff"/>');
      if (value.style === 'outline') {
        parts.push('<rect x="30" y="30" width="' + (g.w - 60) + '" height="' + (g.h - 60) +
          '" rx="56" ry="56" fill="none" stroke="' + ACCENT + '" stroke-width="10"/>');
      }
    }

    var qr = window.QRCore.toSVG(g.qr.s, value.content, qrOptions());
    if (!qr) { return null; }
    var inner = qr.svg.replace(/^<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '');
    parts.push('<g transform="translate(' + g.qr.x + ' ' + g.qr.y + ')">' + inner + '</g>');

    if (g.filled) {
      parts.push('<rect x="' + g.band.x + '" y="' + g.band.y + '" width="' + g.band.w +
        '" height="' + g.band.h + '" rx="' + g.band.r + '" ry="' + g.band.r +
        '" fill="' + ACCENT + '"/>');
    }

    var size = fontSize(value.cta, g.band.w - 96);
    parts.push('<text x="' + (g.w / 2) + '" y="' + (g.band.y + g.band.h / 2) +
      '" dy="0.35em" text-anchor="middle" font-family=\'' + FONTS +
      '\' font-size="' + size + '" font-weight="700" fill="' +
      (g.filled ? '#ffffff' : ACCENT) + '" direction="' + (lang === 'ar' ? 'rtl' : 'ltr') +
      '">' + esc(value.cta) + '</text>');
    parts.push('</svg>');
    return parts.join('');
  }

  function say(text, kind) {
    if (!statusEl) { return; }
    statusEl.textContent = text || '';
    statusEl.className = 'status' + (kind ? ' ' + kind : '');
  }

  function refresh() {
    var value = state();
    if (!value.content) {
      canvas.getContext('2d').clearRect(0, 0, canvas.width, canvas.height);
      drawable = false;
      say(copy.empty);
    } else {
      drawable = paint(canvas.getContext('2d'), value);
      say(drawable ? copy.ready : copy.tooLong, drawable ? '' : 'error');
    }
    if (pngBtn) { pngBtn.disabled = !drawable; }
    if (svgBtn) { svgBtn.disabled = !drawable; }
  }

  if (pngBtn) {
    pngBtn.addEventListener('click', function () {
      var value = state();
      var out = document.createElement('canvas');
      out.width = W;
      out.height = H;
      if (!paint(out.getContext('2d'), value)) { say(copy.tooLong, 'error'); return; }
      if (out.toBlob) {
        out.toBlob(function (blob) {
          if (!blob) { say(copy.fail, 'error'); return; }
          window.QRCore.download(blob, 'qr-frame-' + (lang === 'ar' ? 'ar' : 'en') + '.png');
          say(copy.png, 'ok');
        }, 'image/png');
      } else {
        say(copy.fail, 'error');
      }
    });
  }

  if (svgBtn) {
    svgBtn.addEventListener('click', function () {
      var svg = buildSVG(state());
      if (!svg) { say(copy.tooLong, 'error'); return; }
      window.QRCore.download(new Blob([svg], { type: 'image/svg+xml' }),
        'qr-frame-' + (lang === 'ar' ? 'ar' : 'en') + '.svg');
      say(copy.svg, 'ok');
    });
  }

  form.addEventListener('input', refresh);
  form.addEventListener('change', refresh);
  refresh();
})();
