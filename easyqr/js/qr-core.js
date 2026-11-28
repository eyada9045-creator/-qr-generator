/* QR Generator - shared QR engine.
   Encoding, drawing styles and PNG/SVG/PDF export, all in the browser.
   No network requests, no analytics, no external services. */
(function (global) {
  'use strict';

  var QR = global.qrcode;
  if (!QR) { return; }

  // UTF-8 so accents, emoji and non-Latin scripts survive a scan.
  if (QR.stringToBytesFuncs && QR.stringToBytesFuncs['UTF-8']) {
    QR.stringToBytes = QR.stringToBytesFuncs['UTF-8'];
  }

  var QUIET = 4;
  var TAU = Math.PI * 2;

  var DOTS = [
    { id: 'square', label: 'Square' },
    { id: 'rounded', label: 'Rounded' },
    { id: 'dots', label: 'Soft' }
  ];

  var CORNERS = [
    { id: 'square', label: 'Square' },
    { id: 'rounded', label: 'Rounded' },
    { id: 'circle', label: 'Circle' }
  ];

  var PRESETS = [
    { id: 'teal', label: 'Teal', fg: '#0f766e', bg: '#ffffff' },
    { id: 'ink', label: 'Ink', fg: '#111827', bg: '#ffffff' },
    { id: 'blue', label: 'Classic blue', fg: '#1a73e8', bg: '#ffffff' },
    { id: 'navy', label: 'Navy', fg: '#0b2447', bg: '#ffffff' },
    { id: 'forest', label: 'Forest', fg: '#1b5e20', bg: '#ffffff' },
    { id: 'olive', label: 'Olive', fg: '#3f6212', bg: '#ffffff' },
    { id: 'plum', label: 'Plum', fg: '#6a1b9a', bg: '#ffffff' },
    { id: 'wine', label: 'Wine', fg: '#8e1b3a', bg: '#ffffff' },
    { id: 'slate', label: 'Slate', fg: '#334155', bg: '#ffffff' },
    { id: 'sand', label: 'Sand', fg: '#57534e', bg: '#fdf8ef' },
    { id: 'sunset', label: 'Sunset', fg: '#b3261e', bg: '#fff7ed' },
    { id: 'amber', label: 'Amber', fg: '#92400e', bg: '#fffbeb' },
    { id: 'night', label: 'Night', fg: '#ffffff', bg: '#111827' }
  ];

  function options(overrides) {
    return {
      fg: (overrides && overrides.fg) || '#1a73e8',
      bg: (overrides && overrides.bg) || '#ffffff',
      dot: (overrides && overrides.dot) || 'square',
      corner: (overrides && overrides.corner) || 'square',
      logo: (overrides && overrides.logo) || null,
      logoScale: (overrides && overrides.logoScale) || 0.19,
      dotRadius: (overrides && overrides.dotRadius != null) ? overrides.dotRadius : 0.34
    };
  }

  function encode(content, ecc) {
    var code = QR(0, ecc);
    code.addData(content);
    code.make();
    var size = code.getModuleCount();
    var matrix = [];
    for (var r = 0; r < size; r++) {
      var row = [];
      for (var c = 0; c < size; c++) { row.push(code.isDark(r, c)); }
      matrix.push(row);
    }
    return { size: size, matrix: matrix };
  }

  // The three 7x7 finder patterns are drawn separately so their style can
  // change without touching the data modules.
  function inFinder(r, c, n) {
    return (r < 7 && c < 7) || (r < 7 && c >= n - 7) || (r >= n - 7 && c < 7);
  }

  function prepare(content, overrides) {
    var o = options(overrides);
    var logo = o.logo && o.logo.image ? o.logo : null;
    var usedLogo = !!logo;
    var data;
    try {
      data = encode(content, logo ? 'H' : 'M');
    } catch (error) {
      if (!logo) { return null; }
      // Too long for High correction: keep the code and drop the logo.
      usedLogo = false;
      try {
        data = encode(content, 'M');
      } catch (error2) {
        return null;
      }
    }
    return {
      opts: o,
      size: data.size,
      matrix: data.matrix,
      logo: usedLogo ? logo : null,
      usedLogo: usedLogo
    };
  }

  /* ---------- canvas helpers ---------- */

  function roundRectPath(ctx, x, y, w, h, r) {
    r = Math.max(0, Math.min(r, w / 2, h / 2));
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function fillRoundRect(ctx, x, y, w, h, r, color) {
    ctx.fillStyle = color;
    ctx.beginPath();
    roundRectPath(ctx, x, y, w, h, r);
    ctx.fill();
  }

  function fillCircle(ctx, cx, cy, r, color) {
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, TAU);
    ctx.fill();
  }

  function drawFinder(ctx, x, y, s, style, fg, bg) {
    var full = 7 * s;
    if (style === 'circle') {
      fillCircle(ctx, x + full / 2, y + full / 2, full / 2, fg);
      fillCircle(ctx, x + full / 2, y + full / 2, s * 2.5, bg);
      fillCircle(ctx, x + full / 2, y + full / 2, s * 1.5, fg);
      return;
    }
    var radius = style === 'rounded' ? s * 2.1 : 0;
    fillRoundRect(ctx, x, y, full, full, radius, fg);
    fillRoundRect(ctx, x + s, y + s, 5 * s, 5 * s, radius * 0.6, bg);
    fillRoundRect(ctx, x + 2 * s, y + 2 * s, 3 * s, 3 * s, radius * 0.35, fg);
  }

  // Snaps the plate to whole modules so no half-covered modules (and, with the
  // round dot style, no crescent shapes) are left around the logo.
  function logoPlate(px, ratioScale, scale, off) {
    var modules = Math.max(3, Math.round((px * ratioScale) / scale));
    if (modules % 2 === 0) { modules += 1; }
    var outer = modules * scale;
    var left = Math.round((px / 2 - outer / 2 - off) / scale) * scale + off;
    return { left: left, outer: outer };
  }

  function drawLogo(ctx, px, logo, bg, ratioScale, scale, off) {
    var image = logo.image;
    var plate = logoPlate(px, ratioScale, scale, off);
    fillRoundRect(ctx, plate.left, plate.left, plate.outer, plate.outer, Math.round(plate.outer * 0.02), bg);

    var box = plate.outer * 0.72;
    var iw = image.naturalWidth || logo.width || 256;
    var ih = image.naturalHeight || logo.height || 256;
    var ratio = Math.min(box / iw, box / ih);
    var w = Math.max(1, Math.round(iw * ratio));
    var h = Math.max(1, Math.round(ih * ratio));
    ctx.drawImage(image, Math.round(plate.left + (plate.outer - w) / 2), Math.round(plate.left + (plate.outer - h) / 2), w, h);
  }

  /* ---------- canvas render ---------- */

  // Draws into `target` at px x px. Returns { ok, usedLogo }.
  function render(target, px, content, overrides) {
    var prep = prepare(content, overrides);
    if (!prep) { return { ok: false, usedLogo: false }; }

    var o = prep.opts;
    var n = prep.size;
    var total = n + QUIET * 2;
    target.width = px;
    target.height = px;
    var ctx = target.getContext('2d');

    ctx.fillStyle = o.bg;
    ctx.fillRect(0, 0, px, px);

    var scale = Math.max(1, Math.floor(px / total));
    // Whole pixels keep module edges crisp; a half-pixel offset blurs the
    // smallest modules and is enough to break a strict decoder on small codes.
    var off = Math.round((px - scale * total) / 2) + QUIET * scale;

    ctx.fillStyle = o.fg;
    ctx.beginPath();
    for (var r = 0; r < n; r++) {
      for (var c = 0; c < n; c++) {
        if (!prep.matrix[r][c] || inFinder(r, c, n)) { continue; }
        var x = off + c * scale;
        var y = off + r * scale;
        if (o.dot === 'dots') {
          roundRectPath(ctx, x, y, scale, scale, scale * o.dotRadius);
        } else if (o.dot === 'rounded') {
          roundRectPath(ctx, x, y, scale, scale, scale * 0.24);
        } else {
          ctx.rect(x, y, scale, scale);
        }
      }
    }
    ctx.fill();

    var corners = [[0, 0], [n - 7, 0], [0, n - 7]];
    for (var i = 0; i < corners.length; i++) {
      drawFinder(ctx, off + corners[i][0] * scale, off + corners[i][1] * scale, scale, o.corner, o.fg, o.bg);
    }

    if (prep.logo) { drawLogo(ctx, px, prep.logo, o.bg, o.logoScale, scale, off); }
    prep.usedLogo = prep.usedLogo;
    return { ok: true, usedLogo: prep.usedLogo };
  }

  /* ---------- SVG ---------- */

  function num(value) { return Math.round(value * 1000) / 1000; }

  function svgRect(x, y, w, h, r, fill) {
    var rounded = r > 0 ? ' rx="' + num(r) + '" ry="' + num(r) + '"' : '';
    return '<rect x="' + num(x) + '" y="' + num(y) + '" width="' + num(w) + '" height="' + num(h) + '"' + rounded + ' fill="' + fill + '"/>';
  }

  function svgFinder(x, y, s, style, fg, bg) {
    var full = 7 * s;
    if (style === 'circle') {
      var cx = x + full / 2;
      var cy = y + full / 2;
      return '<circle cx="' + num(cx) + '" cy="' + num(cy) + '" r="' + num(full / 2) + '" fill="' + fg + '"/>' +
        '<circle cx="' + num(cx) + '" cy="' + num(cy) + '" r="' + num(s * 2.5) + '" fill="' + bg + '"/>' +
        '<circle cx="' + num(cx) + '" cy="' + num(cy) + '" r="' + num(s * 1.5) + '" fill="' + fg + '"/>';
    }
    var radius = style === 'rounded' ? s * 2.1 : 0;
    return svgRect(x, y, full, full, radius, fg) +
      svgRect(x + s, y + s, 5 * s, 5 * s, radius * 0.6, bg) +
      svgRect(x + 2 * s, y + 2 * s, 3 * s, 3 * s, radius * 0.35, fg);
  }

  function escapeAttr(value) {
    return String(value).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  }

  // Vector export. `px` is the nominal width and viewBox size.
  function toSVG(px, content, overrides) {
    var prep = prepare(content, overrides);
    if (!prep) { return null; }

    var o = prep.opts;
    var n = prep.size;
    var total = n + QUIET * 2;
    var scale = px / total;
    var off = QUIET * scale;

    var parts = [];
    parts.push('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="' + px + '" height="' + px + '" viewBox="0 0 ' + px + ' ' + px + '">');
    parts.push('<rect width="' + px + '" height="' + px + '" fill="' + o.bg + '"/>');

    if (o.dot === 'dots') {
      parts.push('<g fill="' + o.fg + '">');
      for (var r0 = 0; r0 < n; r0++) {
        for (var c0 = 0; c0 < n; c0++) {
          if (!prep.matrix[r0][c0] || inFinder(r0, c0, n)) { continue; }
          parts.push(svgRect(off + c0 * scale, off + r0 * scale, scale, scale, scale * o.dotRadius, o.fg));
        }
      }
      parts.push('</g>');
    } else {
      parts.push('<g fill="' + o.fg + '">');
      var radius = o.dot === 'rounded' ? scale * 0.24 : 0;
      for (var r2 = 0; r2 < n; r2++) {
        for (var c2 = 0; c2 < n; c2++) {
          if (!prep.matrix[r2][c2] || inFinder(r2, c2, n)) { continue; }
          parts.push(svgRect(off + c2 * scale, off + r2 * scale, scale, scale, radius, o.fg));
        }
      }
      parts.push('</g>');
    }

    var corners = [[0, 0], [n - 7, 0], [0, n - 7]];
    for (var i = 0; i < corners.length; i++) {
      parts.push(svgFinder(off + corners[i][0] * scale, off + corners[i][1] * scale, scale, o.corner, o.fg, o.bg));
    }

    if (prep.logo && prep.logo.href) {
      var plate = logoPlate(px, o.logoScale, scale, off);
      var start = plate.left;
      var outer = plate.outer;
      parts.push(svgRect(start, start, outer, outer, outer * 0.02, o.bg));

      var box = outer * 0.72;
      var iw = prep.logo.width || 256;
      var ih = prep.logo.height || 256;
      var ratio = Math.min(box / iw, box / ih);
      var w = iw * ratio;
      var h = ih * ratio;
      parts.push('<image x="' + num(start + (outer - w) / 2) + '" y="' + num(start + (outer - h) / 2) + '" width="' + num(w) + '" height="' + num(h) +
        '" preserveAspectRatio="xMidYMid meet" href="' + escapeAttr(prep.logo.href) + '" xlink:href="' + escapeAttr(prep.logo.href) + '"/>');
    }

    parts.push('</svg>');
    return { svg: parts.join(''), usedLogo: prep.usedLogo };
  }

  /* ---------- PDF ---------- */

  function bytesFromDataUrl(url) {
    var base64 = url.split(',')[1];
    var binary = atob(base64);
    var bytes = new Uint8Array(binary.length);
    for (var i = 0; i < binary.length; i++) { bytes[i] = binary.charCodeAt(i); }
    return bytes;
  }

  // One A4 page with the code at 120 mm, so a desktop printer keeps the design
  // and the code stays big enough to scan.
  function toPDF(content, overrides) {
    var px = 1400;
    var canvas = document.createElement('canvas');
    var result = render(canvas, px, content, overrides);
    if (!result.ok) { return null; }

    var jpeg = bytesFromDataUrl(canvas.toDataURL('image/jpeg', 0.94));
    var encoder = new TextEncoder();
    var parts = [];
    var pos = 0;
    var offsets = {};

    function add(text) {
      var bytes = encoder.encode(text);
      parts.push(bytes);
      pos += bytes.length;
    }

    function addBytes(bytes) {
      parts.push(bytes);
      pos += bytes.length;
    }

    function beginObject(id) {
      offsets[id] = pos;
      add(id + ' 0 obj\n');
    }

    add('%PDF-1.4\n');

    beginObject(1);
    add('<< /Type /Catalog /Pages 2 0 R >>\nendobj\n');

    beginObject(2);
    add('<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n');

    beginObject(3);
    add('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.28 841.89] ' +
      '/Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>\nendobj\n');

    beginObject(4);
    add('<< /Type /XObject /Subtype /Image /Width ' + px + ' /Height ' + px +
      ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + jpeg.length + ' >>\nstream\n');
    addBytes(jpeg);
    add('\nendstream\nendobj\n');

    var box = 340.16; // 120 mm
    var pageW = 595.28;
    var pageH = 841.89;
    var stream = 'q ' + box + ' 0 0 ' + box + ' ' + ((pageW - box) / 2).toFixed(2) + ' ' +
      ((pageH - box) / 2).toFixed(2) + ' cm /Im0 Do Q';

    beginObject(5);
    add('<< /Length ' + stream.length + ' >>\nstream\n' + stream + '\nendstream\nendobj\n');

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

  /* ---------- misc ---------- */

  function contrastRatio(a, b) {
    function luminance(hex) {
      var match = /^#?([0-9a-f]{6})$/i.exec(hex);
      if (!match) { return 0; }
      var value = parseInt(match[1], 16);
      var channels = [(value >> 16) & 255, (value >> 8) & 255, value & 255].map(function (channel) {
        channel = channel / 255;
        return channel <= 0.03928 ? channel / 12.92 : Math.pow((channel + 0.055) / 1.055, 2.4);
      });
      return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
    }
    var first = luminance(a);
    var second = luminance(b);
    return (Math.max(first, second) + 0.05) / (Math.min(first, second) + 0.05);
  }

  function download(blob, filename) {
    var url = URL.createObjectURL(blob);
    var link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    setTimeout(function () { URL.revokeObjectURL(url); }, 3000);
  }

  global.QRCore = {
    render: render,
    toSVG: toSVG,
    toPDF: toPDF,
    download: download,
    contrastRatio: contrastRatio,
    DOTS: DOTS,
    CORNERS: CORNERS,
    PRESETS: PRESETS,
    QUIET: QUIET
  };
})(window);
