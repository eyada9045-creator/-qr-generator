/* Paste support for the QR reader.

   The reader already accepts a camera picture and a file from disk; this adds
   the third way most people actually get a screenshot to a page: Ctrl+V. The
   clipboard image is handed to the reader's own file input, so decoding,
   messages and result rendering all stay in js/app.js where they already live. */
(function () {
  'use strict';

  var input = document.getElementById('reader-file');
  if (!input) { return; }

  var TEXT = {
    en: '…or press Ctrl+V to paste a screenshot',
    ar: '…أو اضغط Ctrl+V للصق صورة من الحافظة'
  };
  var lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';

  // One extra line under the drop zone, so the shortcut is discoverable.
  var drop = document.getElementById('reader-drop');
  if (drop && !document.getElementById('reader-paste-hint')) {
    var hint = document.createElement('span');
    hint.id = 'reader-paste-hint';
    hint.className = 'reader-paste-hint';
    hint.textContent = TEXT[lang];
    drop.appendChild(hint);
  }

  function imageFrom(data) {
    if (!data) { return null; }
    var items = data.items || [];
    for (var i = 0; i < items.length; i++) {
      if (items[i].kind === 'file' && /^image\//.test(items[i].type)) {
        return items[i].getAsFile();
      }
    }
    var files = data.files || [];
    for (var j = 0; j < files.length; j++) {
      if (/^image\//.test(files[j].type)) { return files[j]; }
    }
    return null;
  }

  document.addEventListener('paste', function (event) {
    var file = imageFrom(event.clipboardData || window.clipboardData);
    if (!file) { return; }
    event.preventDefault();
    try {
      var transfer = new DataTransfer();
      transfer.items.add(file);
      input.files = transfer.files;
    } catch (error) {
      return;
    }
    input.dispatchEvent(new Event('change', { bubbles: true }));
  });
})();
