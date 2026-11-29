/* Bulk QR generator: one item per line, preview the first few, download a ZIP.

   Everything is drawn in the browser with the shared QR engine that the rest of
   the site already ships. The ZIP writer is fetched only when the visitor clicks
   Download (see loadZip), so this page stays light until it is actually used. */
(function () {
  'use strict';

  var MAX = 100;
  var PNG_SIZE = 600;
  var PREVIEW = 3;

  var TEXT = {
    en: {
      count: function (n) { return n === 1 ? '1 item' : n + ' items'; },
      empty: 'Paste one link or line of text per line to start.',
      tooMany: function (n, over) { return n + ' items is over the limit of ' + MAX + '. Remove ' + over + ' line' + (over === 1 ? '' : 's') + ' to download.'; },
      ready: function (n) { return 'Ready: ' + n + ' QR code' + (n === 1 ? '' : 's') + ' at ' + PNG_SIZE + ' x ' + PNG_SIZE + ' px.'; },
      preview: 'Preview',
      first: 'first',
      busy: 'Drawing the codes and packing the ZIP...',
      done: function (n) { return 'Downloaded ' + n + ' PNG file' + (n === 1 ? '' : 's') + ' in one ZIP.'; },
      fail: 'Could not build the ZIP in this browser.',
      tooLong: function (lines) { return 'Skipped ' + lines.length + ' line' + (lines.length === 1 ? '' : 's') + ' that do not fit in a QR code: ' + lines.join(', '); },
      zipReady: 'ZIP ready'
    },
    ar: {
      count: function (n) { return n === 1 ? 'عنصر واحد' : n === 2 ? 'عنصران' : n <= 10 ? n + ' عناصر' : n + ' عنصرًا'; },
      empty: 'الصق رابطًا أو سطرًا واحدًا في كل سطر للبدء.',
      tooMany: function (n, over) { return n + ' عنصرًا يتجاوز الحد ' + MAX + '. احذف ' + over + ' سطرًا للتنزيل.'; },
      ready: function (n) {
        var codes = n === 1 ? 'رمز واحد' : n === 2 ? 'رمزان' : n <= 10 ? n + ' رموز' : n + ' رمزًا';
        return 'جاهز: ' + codes + ' بمقاس ' + PNG_SIZE + ' × ' + PNG_SIZE + ' بكسل.';
      },
      preview: 'معاينة',
      first: 'أول',
      busy: 'جارٍ رسم الرموز وتجهيز الملف المضغوط...',
      done: function (n) { return 'تم تنزيل ' + n + ' ملف PNG في ملف ZIP واحد.'; },
      fail: 'تعذّر إنشاء الملف المضغوط في هذا المتصفح.',
      tooLong: function (lines) { return 'تم تخطي ' + lines.length + ' سطرًا لا يتسع داخل رمز QR: ' + lines.join('، '); },
      zipReady: 'الملف جاهز'
    }
  };

  var input = document.getElementById('bulk-input');
  var countEl = document.getElementById('bulk-count');
  var previewEl = document.getElementById('bulk-preview');
  var statusEl = document.getElementById('bulk-status');
  var button = document.getElementById('bulk-download');
  if (!input || !button) { return; }

  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var copy = TEXT[lang];
  var busy = false;

  function items() {
    return input.value.split(/\r?\n/).map(function (line) { return line.trim(); })
      .filter(function (line) { return line.length > 0; });
  }

  function say(text, kind) {
    statusEl.textContent = text || '';
    statusEl.className = 'status' + (kind ? ' ' + kind : '');
  }

  /* The bulk page follows the site palette, so a code drawn here looks the same
     as one drawn in any other generator. */
  function options() {
    return { fg: '#111827', bg: '#ffffff', dot: 'square', corner: 'square', logo: null };
  }

  function drawItem(canvas, text, size) {
    return window.QRCore.render(canvas, size, text, options());
  }

  function renderPreview(list) {
    previewEl.innerHTML = '';
    list.slice(0, PREVIEW).forEach(function (text, index) {
      var figure = document.createElement('figure');
      figure.className = 'bulk-sample';
      var canvas = document.createElement('canvas');
      canvas.setAttribute('aria-hidden', 'true');
      drawItem(canvas, text, 220);
      var caption = document.createElement('figcaption');
      caption.textContent = (index + 1) + '. ' + text.slice(0, 46) + (text.length > 46 ? '...' : '');
      figure.appendChild(canvas);
      figure.appendChild(caption);
      previewEl.appendChild(figure);
    });
  }

  function refresh() {
    var list = items();
    var over = Math.max(0, list.length - MAX);

    if (!list.length) {
      countEl.textContent = copy.empty;
      countEl.className = 'bulk-count';
    } else if (over) {
      countEl.textContent = copy.tooMany(list.length, over);
      countEl.className = 'bulk-count is-warning';
    } else {
      countEl.textContent = copy.ready(list.length);
      countEl.className = 'bulk-count';
    }

    button.disabled = busy || over > 0 || list.length === 0;
    renderPreview(list);
  }

  /* Fetched on first use only: the archive writer is not needed to look at the
     page, so phones never download it unless a ZIP is actually requested. */
  function loadZip() {
    if (window.QRZip) { return Promise.resolve(window.QRZip); }
    return new Promise(function (resolve, reject) {
      var script = document.createElement('script');
      script.src = '/lib/zip.js';
      script.async = true;
      script.onload = function () {
        if (window.QRZip) { resolve(window.QRZip); } else { reject(new Error('zip missing')); }
      };
      script.onerror = function () { reject(new Error('zip failed')); };
      document.head.appendChild(script);
    });
  }

  function canvasBytes(canvas) {
    return new Promise(function (resolve, reject) {
      canvas.toBlob(function (blob) {
        if (!blob) { reject(new Error('png failed')); return; }
        blob.arrayBuffer().then(function (buffer) { resolve(new Uint8Array(buffer)); }, reject);
      }, 'image/png');
    });
  }

  function pad(number) {
    return ('00' + number).slice(-3);
  }

  function build(list) {
    var canvas = document.createElement('canvas');
    var files = [];
    var listing = [];
    var skipped = [];

    var chain = Promise.resolve();
    list.forEach(function (text, index) {
      chain = chain.then(function () {
        var result = drawItem(canvas, text, PNG_SIZE);
        if (!result || !result.ok) {
          skipped.push(index + 1);
          return null;
        }
        return canvasBytes(canvas).then(function (bytes) {
          var name = pad(index + 1) + '.png';
          files.push({ name: name, data: bytes });
          // One line per code, so the sheet can be matched to a spreadsheet row.
          listing.push(name + '\t' + text.replace(/\s+/g, ' '));
        });
      });
    });

    return chain.then(function () {
      listing.unshift('File\tContent');
      files.push({ name: 'codes.txt', data: new TextEncoder().encode(listing.join('\n') + '\n') });
      return { files: files, skipped: skipped };
    });
  }

  button.addEventListener('click', function () {
    if (busy) { return; }
    var list = items();
    if (!list.length || list.length > MAX) { refresh(); return; }

    busy = true;
    button.disabled = true;
    say(copy.busy);

    loadZip()
      .then(function (zip) {
        return build(list).then(function (result) {
          if (!result.files.length) { throw new Error('nothing to pack'); }
          var blob = zip.create(result.files);
          window.QRCore.download(blob, 'qr-codes-' + (lang === 'ar' ? 'ar' : 'en') + '-' + result.files.length + '.zip');
          say(result.skipped.length ? copy.tooLong(result.skipped) : copy.done(result.files.length - 1), result.skipped.length ? 'error' : 'ok');
        });
      })
      .catch(function () { say(copy.fail, 'error'); })
      .then(function () {
        busy = false;
        refresh();
      });
  });

  /* A new list means the last download report no longer describes it, so the
     status line is cleared before the count and the over-limit warning redraw. */
  input.addEventListener('input', function () {
    say('');
    refresh();
  });
  refresh();
})();
